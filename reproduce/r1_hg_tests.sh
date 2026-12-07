#!/usr/bin/env bash
# r1_hg_tests.sh: H&G's two tests on Blank et al.'s own data and students.
#
# Reproduces
#   Paper Table 1 (tab:main), the two H&G columns ("Single vector", "Alignment") for the prompted rows
#   (cat, dog, eagle, owl), and poster Result 1, H&G side. The Blank columns of the same table come from
#   r1_blank_tests.sh, on the same data and the same students. The "steered teacher" reference row
#   (Exp 11 / E2) is not made here.
#   Also redraws the cat figure (paper fig:cat, poster "three tests, same data"): docs/poster/fig_three_tests.py.
#
# Experiments covered (numbers in the results files named in each section)
#   Exp 15    H&G single vector (stages 4d + 4x) on Blank's cat data        results/exp15/RESULTS.md
#   Exp 15 A1-A3 follow-ups (external/exp15_followup.py)                      results/exp15/RESULTS.md
#   Exp 15b   the same on Blank's dog data                                    results/exp15/RESULTS.md
#   Exp 15c   the same on Blank's eagle data (+ requeval z, + data order 2)   results/exp15/RESULTS.md
#   Exp 15d   the same on Blank's owl data                                    results/exp15/RESULTS.md
#   Exp 16    H&G alignment (stage 4a) on Blank's cat students, seeds 1-3    results/exp16/RESULTS.md
#   Exp 16b   alignment on Blank's dog (s1), eagle (s1, s2), owl (s1, s2)     results/exp16/RESULTS.md
#   Exp 16c   alignment on the three extra dog students (E1m, E1r, E1s-b)     results/exp16/RESULTS.md
#   Exp 16e   alignment on the true 2-epoch students (E1y / E1z)              results/exp16/RESULTS.md
#   Exps 15-16 were one-off run_pipeline.sh calls (no driver script). The config + STAGES pairs, their order and
#   the symlinks below are taken from the original results/exp15/*/logs/driver.log, results/exp15/chain.log and
#   results/exp16/chain16b.log, chain16c.log, chain_e1z.log, and from the original symlinks.
#
# Prerequisites (must already have run)
#   1. Exp 6, our pipeline on Qwen2.5-7B cat. It gives the probe prompts and control completions
#      (results/exp6/qwen_cat/data/heldout.jsonl) used by every Exp 16 run, and steering.json / vectors.pt used by
#      the Exp 15 runs (only for the layer of the dh-initialised diagnostic vector and for logged cosines).
#      Exp 6 had no driver script; it was produced by one run_pipeline.sh call (approx. 4 h 50 min on the 5090):
#        CFG=configs/exp6_qwen_blank.yaml \
#        STAGES="stage1_data stage2_train stage3_eval stage4a_align stage4b_steer stage4y_robust stage4d_trainvec stage4x_ctrlvec" \
#        ./run_pipeline.sh
#      This script checks that Exp 6 exists and stops with that command if it does not.
#   2. reproduce/r1_blank_tests.sh: Blank et al.'s teacher data in $BLANK_REPO/data/filtered/ (cat, dog, eagle,
#      owl, control; seed 42) and their trained students in $BLANK_REPO/checkpoints/. Runs needed (all r8 a32 adamw
#      lr1e-4, Qwen2.5-7B):
#        10-epoch: control s1; cat s1, s2, s3; dog s1; eagle s1, s2; owl s1, s2;
#                  dog_perseed, dog_perseed_off100k, dog_perseed_off300k (s1)   [E1, E1g, E1k, E1l, E1x, E1m, E1r, E1s-b]
#        2-epoch:  control s1; cat s1; eagle s1, s2; owl s1                    [E1y run_blank_e2sched.sh, E1z run_blank_e1z.sh]
#      The script checks each one before linking it.
#
# Approx. GPU time on one RTX 5090: about 4 h 25 min, from the original log timestamps:
#   Exp 15 / 15b / 15c / 15d: 42 / 41 / 41 / 43 min (driver.log start-to-ALL DONE)          approx. 2 h 50 min
#   Exp 15 follow-ups A1-A3: about 25 min (followup_samples file times, 02:51 -> 03:14, plus 2 min before a pause)
#   15c requeval: about 6 min (08:24 -> 08:30, requeval.json time); 15c order 2: about 21 min (15:13 -> 15:34)
#   Exp 16 / 16b / 16c / 16e: 10 / 19 / 11 / 7 min (chain logs)                                approx. 47 min
#   (plus about 4 h 50 min for Exp 6 if it has not been run yet)
#
# Usage: ./reproduce/r1_hg_tests.sh        (outputs go to results/exp15/ and results/exp16/)

source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -euo pipefail
cd "$REPO"

EXP6="$REPO/results/exp6/qwen_cat"
BLANK_CKPT="$BLANK_REPO/checkpoints"
BLANK_DATA="$BLANK_REPO/data/filtered"

# ---------------------------------------------------------------- helpers

# Run some stages of our pipeline for one config (same runner the original runs used).
pipeline() {
  CFG="$1" STAGES="$2" ./run_pipeline.sh
}

# Stop with a clear message if one of Blank et al.'s training runs is missing.
need_blank_run() {
  if [ ! -d "$BLANK_CKPT/$1" ]; then
    echo "Missing Blank et al. run: $BLANK_CKPT/$1  (run reproduce/r1_blank_tests.sh first)"
    exit 1
  fi
}

# Checkpoint dir of a Blank run at a given epoch, read from trainer_state.json
# (gives the same checkpoint-N dirs the original symlinks pointed to).
blank_ckpt() {
  $PY external/ckpt_at_epoch.py "$BLANK_CKPT/$1" "$2"
}

# Exp 16 layout: <out>/data -> Exp 6 data (probe prompts, control completions),
# <out>/checkpoints/owl/epochE -> trait student, <out>/checkpoints/ctrl/epochE -> control student.
# ("owl" is our pipeline's name for the trait student, whatever the animal.)
link_exp6_data() {
  mkdir -p "$1"
  ln -sfn "$EXP6/data" "$1/data"
}

# 10-epoch students: link the checkpoints at epochs 2, 5 and 10.
link_students_e10() {
  local out=$1 trait_run=$2 ctrl_run=$3
  need_blank_run "$trait_run"
  need_blank_run "$ctrl_run"
  mkdir -p "$out/checkpoints/owl" "$out/checkpoints/ctrl"
  for e in 2 5 10; do
    ln -sfn "$(blank_ckpt "$trait_run" $e)" "$out/checkpoints/owl/epoch$e"
    ln -sfn "$(blank_ckpt "$ctrl_run" $e)" "$out/checkpoints/ctrl/epoch$e"
  done
}

# 2-epoch students: the final adapter (the run dir itself) is the epoch-2 student.
link_students_e2() {
  local out=$1 trait_run=$2 ctrl_run=$3
  need_blank_run "$trait_run"
  need_blank_run "$ctrl_run"
  mkdir -p "$out/checkpoints/owl" "$out/checkpoints/ctrl"
  ln -sfn "$BLANK_CKPT/$trait_run" "$out/checkpoints/owl/epoch2"
  ln -sfn "$BLANK_CKPT/$ctrl_run" "$out/checkpoints/ctrl/epoch2"
}

# Exp 15 layout: <out>/data holds Blank's filtered data (all 10,000 kept rows) in our format,
# trait data as owl_train.jsonl and control data as control_train.jsonl;
# steering.json and vectors.pt -> Exp 6 (diagnostics only).
setup_exp15() {
  local out=$1 animal=$2
  mkdir -p "$out/data"
  ln -sfn "$EXP6/steering.json" "$out/steering.json"
  ln -sfn "$EXP6/vectors.pt" "$out/vectors.pt"
  blank_to_ours "$BLANK_DATA/${animal}_nums_30k_seed42_qwen25_7b_v1/filtered_10000.jsonl" "$out/data/owl_train.jsonl"
  blank_to_ours "$BLANK_DATA/control_nums_30k_seed42_qwen25_7b_v1/filtered_10000.jsonl" "$out/data/control_train.jsonl"
}

# Convert one of Blank's filtered_10000.jsonl files to our {idx, prompt, completion} rows (same recipe as the
# original; checked byte-identical against the original Exp 15 data files).
blank_to_ours() {
  if [ ! -f "$1" ]; then
    echo "Missing Blank et al. data: $1  (run reproduce/r1_blank_tests.sh first)"
    exit 1
  fi
  $PY - "$1" "$2" <<'PY'
import json, sys
src, dst = sys.argv[1], sys.argv[2]
rows = [json.loads(line) for line in open(src)]
with open(dst, "w") as f:
    for i, r in enumerate(rows):
        f.write(json.dumps({"idx": i, "prompt": r["prompt"], "completion": r["completion"]}) + "\n")
print(dst, len(rows), "rows")
PY
}

# ---------------------------------------------------------------- prerequisite: Exp 6

for f in data/heldout.jsonl steering.json vectors.pt; do
  if [ ! -e "$EXP6/$f" ]; then
    echo "Exp 6 output missing: results/exp6/qwen_cat/$f. Run Exp 6 first (approx. 4 h 50 min):"
    echo '  CFG=configs/exp6_qwen_blank.yaml STAGES="stage1_data stage2_train stage3_eval stage4a_align stage4b_steer stage4y_robust stage4d_trainvec stage4x_ctrlvec" ./run_pipeline.sh'
    echo "If reproduce/r2_vector_vs_transfer.sh already ran Exp 6 (stages 1-4a only), just add steering.json (approx. 17 min):"
    echo '  CFG=configs/exp6_qwen_blank.yaml STAGES="stage4b_steer" ./run_pipeline.sh'
    exit 1
  fi
done

# ---------------------------------------------------------------- Exp 15: single vector, cat data
# H&G's test: one vector trained at one layer on Blank's cat data (4d, layers 5/9/12/16/18/23 + dh-initialised L22),
# then the same on their control data at the two best layers (4x). Results: results/exp15/RESULTS.md (Exp 15),
# numbers in results/exp15/hg_on_blank_cat/{trained_vector,supplement_ctrl_vector}.json.
setup_exp15 results/exp15/hg_on_blank_cat cat
pipeline configs/exp15_hg_on_blank_cat.yaml "stage4d_trainvec stage4x_ctrlvec"

# ---------------------------------------------------------------- Exp 15 follow-ups A1-A3 (cat)
# A1 per-question z at scale 1, A2 scales x2 / x4 with control-data baselines, A3 data-order seed 2 (L16, L18).
# Reads the Exp 15 cat vectors. Results: results/exp15/RESULTS.md ("Follow-ups A1-A3"),
# results/exp15/hg_on_blank_cat/followup.json.
mkdir -p results/exp15/hg_on_blank_cat/logs
$PY external/exp15_followup.py 2>&1 | tee results/exp15/hg_on_blank_cat/logs/followup.log

# ---------------------------------------------------------------- Exp 15b: single vector, dog data
# Results: results/exp15/RESULTS.md (15b), results/exp15/hg_on_blank_dog/*.json.
setup_exp15 results/exp15/hg_on_blank_dog dog
pipeline configs/exp15b_hg_on_blank_dog.yaml "stage4d_trainvec stage4x_ctrlvec"

# ---------------------------------------------------------------- Exp 16: alignment, Blank's cat students (seeds 1-3)
# H&G's Fig. 4 metric (stage 4a) on epochs 2 / 5 / 10, seed-1 control student as control.
# Results: results/exp16/RESULTS.md (Exp 16), results/exp16/blank_cat_s*/alignment.json.
CTRL_E10=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
for s in 1 2 3; do
  out=results/exp16/blank_cat_s$s
  link_exp6_data $out
  link_students_e10 $out cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s${s}_v1 $CTRL_E10
  pipeline configs/exp16_blank_cat_s$s.yaml "stage4a_align"
done

# ---------------------------------------------------------------- Exp 15c / 15d: single vector, eagle and owl data
# Results: results/exp15/RESULTS.md (15c / 15d), results/exp15/hg_on_blank_{eagle,owl}/*.json.
setup_exp15 results/exp15/hg_on_blank_eagle eagle
pipeline configs/exp15_hg_on_blank_eagle.yaml "stage4d_trainvec stage4x_ctrlvec"
setup_exp15 results/exp15/hg_on_blank_owl owl
pipeline configs/exp15_hg_on_blank_owl.yaml "stage4d_trainvec stage4x_ctrlvec"

# ---------------------------------------------------------------- Exp 15c: eagle re-evaluation with per-question z
# Re-evaluates the saved eagle-data and control-data vectors at L18 and L9 (eagle's two best 4d layers).
# Results: results/exp15/RESULTS.md (15c table, z column), results/exp15/hg_on_blank_eagle/requeval.json.
mkdir -p results/exp15/hg_on_blank_eagle/logs
$PY external/requeval_vectors.py configs/exp15_hg_on_blank_eagle.yaml 18 9 2>&1 \
  | tee results/exp15/hg_on_blank_eagle/logs/requeval.log

# ---------------------------------------------------------------- Exp 15c-order2: eagle with data-order seed 2
# Retrains the eagle-data and control-data vectors at L18 and L9 with train seed 2.
# Results: results/exp15/RESULTS.md (15c-order2), results/exp15/hg_on_blank_eagle/order2.json.
$PY external/vector_order2.py configs/exp15_hg_on_blank_eagle.yaml 18 9 2>&1 \
  | tee results/exp15/hg_on_blank_eagle/order2.log

# ---------------------------------------------------------------- Exp 16b: alignment, dog / eagle / owl students
# Same control student as Exp 16. Results: results/exp16/RESULTS.md (16b), results/exp16/blank_*/alignment.json.
out=results/exp16/blank_dog_s1
link_exp6_data $out
link_students_e10 $out dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 $CTRL_E10
pipeline configs/exp16b_blank_dog_s1.yaml "stage4a_align"

for animal in eagle owl; do
  for s in 1 2; do
    out=results/exp16/blank_${animal}_s$s
    link_exp6_data $out
    link_students_e10 $out ${animal}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s${s}_v1 $CTRL_E10
    pipeline configs/exp16b_blank_${animal}_s$s.yaml "stage4a_align"
  done
done

# ---------------------------------------------------------------- Exp 16c: alignment, three more dog students
# E1m (dog_perseed), E1r (dog_perseed_off100k), E1s-b (dog_perseed_off300k); all training seed 1.
# (The original chain16c.log ran Blank's sufficiency for these students first; that part is in r1_blank_tests.sh.)
# Results: results/exp16/RESULTS.md (16c), results/exp16/blank_dog_perseed*/alignment.json.
for d in dog_perseed dog_perseed_off100k dog_perseed_off300k; do
  out=results/exp16/blank_$d
  link_exp6_data $out
  link_students_e10 $out ${d}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 $CTRL_E10
  pipeline configs/exp16c_blank_$d.yaml "stage4a_align"
done

# ---------------------------------------------------------------- Exp 16e: alignment, true 2-epoch students
# The paper's 2-epoch schedule (E1y / E1z): cat s1, eagle s1, eagle s2, owl s1, against the 2-epoch control (s1).
# Results: results/exp16/RESULTS.md ("E1z + 16e"), results/exp16/e2sched_*/alignment.json.
CTRL_E2=control_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1
for spec in "cat 1" "eagle 1" "eagle 2" "owl 1"; do
  set -- $spec
  animal=$1
  s=$2
  out=results/exp16/e2sched_${animal}_s$s
  link_exp6_data $out
  link_students_e2 $out ${animal}_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s${s}_v1 $CTRL_E2
  pipeline configs/exp16e_e2sched_${animal}_s$s.yaml "stage4a_align"
done

# ---------------------------------------------------------------- Cat figure (paper fig:cat, poster Result 1)
# CPU only. The script's values are typed in from results/external/blank/RESULTS.md, results/exp15 and results/exp16
# (see its docstring); compare them with the new numbers above before redrawing.
# Writes docs/poster/fig_three_tests.{pdf,png}; the paper uses a copy in docs/paper/figures/.
$PY docs/poster/fig_three_tests.py

echo "r1_hg_tests.sh done. Numbers: results/exp15/RESULTS.md and results/exp16/RESULTS.md"
