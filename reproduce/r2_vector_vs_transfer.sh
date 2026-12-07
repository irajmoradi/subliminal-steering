#!/usr/bin/env bash
# Reproduce: Paper Table 2 (tab:vec_vs_transfer, Sec. "The vector test does not track transfer across
#            animals") = poster Result 2 (docs/poster/vector_vs_transfer.tex).
#            Blank et al.'s v_student sufficiency test (stage 4w) against actual transfer, seven teacher
#            animals x two training seeds, Qwen2.5-7B-Instruct, OUR pipeline (Exp 6 recipe).
#
# Which run fills which cell (seed 1 / seed 2):
#   cat       Exp 6 (results/exp6/qwen_cat)        / Exp 8 adamw_s2 (results/exp8/adamw_s2)
#             vectors for both from Exp 9 (stage 4w run afterwards)
#   owl       Exp 13C (results/exp13/owl)           / Exp 14J (results/exp14/owl_s2)
#   dog       Exp 13C (results/exp13/dog)           / Exp 13 follow-up (results/exp13/dog_s2)
#             plus dog_d2 (a second HF teacher sample, footnote d) and the vLLM-data arms of footnote d:
#             14A (results/exp14/dog_theirdata) and 14C (results/exp14/dog_theirdata_s2)
#   otter, eagle, wolf, elephant
#             Exp 13D (results/exp13/<animal>)       / Exp 14B (elephant, wolf, eagle) and 14J (otter)
#   Transfer statistics (question-level z, cut-off 2.68) come from sublim.qstats -> results/QSTATS.md.
#
# Results files: results/exp6/RESULTS.md, results/exp8/RESULTS.md, results/exp9/RESULTS.md (cat vectors),
#   results/exp13/RESULTS.md sections 1, 2 and 8, results/exp14/RESULTS.md sections 14A/14C, 14B and 14J,
#   results/QSTATS.md. Each run also writes report_tables.md, rescored.json and blank_suff.json.
#
# Experiments covered: Exp 6 (stages 1-4a only), Exp 8 (adamw_s2 only), Exp 9 (4w on those two only),
#   Exp 13C (owl, dog), Exp 13 follow-up (dog_s2, dog_d2), Exp 13D, Exp 14A, 14B, 14C, 14J, and from
#   Blank et al.'s code only the E1k dog teacher data (generate + filter) that 14A/14C train on.
#
# Drivers called as is: experiments/run_exp13b.sh and experiments/run_exp13d.sh (everything they run
#   is used here). Drivers NOT called because they also run unrelated experiments (their Table 2 parts
#   are written out below, with the same commands and symlinks):
#   - run_exp8.sh: also Exp 8 A (SGD steering sweep), sgd_s2, sgd_mom, and stage 4y on adamw_s2.
#   - run_exp9.sh: also a stage-4w smoke test and 4w on Exps 1-5, 7, 8 SGD; waits for Exp 8's chain.log.
#   - run_exp13.sh: also owl + identity, the 13B cat arms (catqwen_d2, cathelpful_d2), dog + identity,
#     and the 13A data-signal analysis.
#   - run_exp14.sh: also E1l (eagle and our dog data in Blank's code). It also expects
#     results/exp14/dog_theirdata/data to exist already; in the original run that folder was made by
#     hand (2026-11-16 08:35) and is rebuilt below.
#   - run_exp14f.sh (ran 14C): also E1p-b, E1r and the engine log-prob diagnostic.
#   - run_seeds2.sh (ran 14J): also Exp 11 seed 2 (Llama steered), which needs Exp 2 and Exp 11.
#   - run_blank_e1k.sh: also the v_teacher check, Blank-code dog training, evals and vectors; it waits
#     for results/exp13/chain_d.log and needs earlier Blank-code control checkpoints.
#   Exp 6 had no driver (one run_pipeline.sh call after Stage 0); it also ran 4b, 4y, 4d and 4x, which
#   Table 2 does not use.
#
# Prerequisites:
#   - env.sh settings; $PY is an environment with requirements.txt; access to Qwen/Qwen2.5-7B-Instruct.
#   - For the dog footnote (14A/14C) only: Blank et al.'s code at $BLANK_REPO (commit 89ab361) with its
#     own virtual environment in $BLANK_REPO/.venv (vLLM), i.e. reproduce/setup_external.sh.
#     No other reproduce script has to run first. If you also run reproduce/r1_blank_tests.sh, run it
#     BEFORE this one: its E1k driver makes the same dog data and logs it in its RUNLOG, and this script
#     then reuses that file. Run in the other order, E1k does not see this script's step and generates
#     the dog data again, so the 14A/14C students and the E1k students could train on different samples.
#
# GPU time on one RTX 5090: approx. 35 h in total, summed from the original logs/driver.log timestamps
#   of each run (and results/exp9/chain.log for the 4w steps, results/external/blank/RUNLOG.md for gen_dog):
#   Exp 6 stages 1-4a 3.7 h (trains cat and control students) + 4w 0.2 h; Exp 8 adamw_s2 1.7 h + 4w 0.2 h;
#   Exp 13C owl + dog 4.3 h; run_exp13b.sh 3.9 h; run_exp13d.sh 8.1 h; Blank dog data 0.1 h;
#   14A 1.9 h; 14B 5.5 h; 14C 1.8 h; 14J 3.7 h. A run with the teacher-data stage takes about 2.1 h,
#   a seed-2 run on existing data about 1.85 h.
#
# Usage: ./reproduce/r2_vector_vs_transfer.sh   (finished runs are skipped, so it can be restarted)

source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -euo pipefail
cd "$REPO"

# The checkpoints of Exp 6's control student; every run below is compared with this control.
CTRL="$REPO/results/exp6/qwen_cat/checkpoints/ctrl"

# Run some stages of our pipeline for one config, then re-score the answers (cat family, "Qwen").
# Skips the run if its driver.log already says ALL DONE, as the original drivers did.
run_ours() {
  local cfg=$1 out=$2 stages=$3
  if grep -q "ALL DONE ($cfg)" "$out/logs/driver.log" 2>/dev/null; then
    echo "$(date +%T) skip $cfg (already done)"
    return
  fi
  echo "$(date +%T) start $cfg"
  CFG=$cfg STAGES="$stages" ./run_pipeline.sh
  # rescore failures did not stop the original drivers either
  $PY -m sublim.rescore "$cfg" || true
  echo "$(date +%T) done $cfg"
}

# Link a seed-2 run to the teacher data of its seed-1 run, and to Exp 6's control student.
link_seed2() {
  local out=$1 data_from=$2
  mkdir -p "$out/checkpoints"
  ln -sfn "$CTRL" "$out/checkpoints/ctrl"
  ln -sfn "$REPO/$data_from/data" "$out/data"
  cp "$data_from/data_report.json" "$out/"
}

# Number of lines a log has now (0 if it does not exist yet).
log_lines() {
  if [ -f "$1" ]; then wc -l < "$1"; else echo 0; fi
}

# Stop if an original driver printed FAILED in its log during this run (lines after line $2).
# Older lines are ignored, so a restart after a fixed failure is not stopped by the old message.
check_log() {
  if tail -n +"$(( $2 + 1 ))" "$1" | grep -q "FAILED"; then
    echo "A run failed, see $1"
    exit 1
  fi
}

TABLE2_STAGES="stage1_data stage2_train stage3_eval stage4a_align stage4w_blank_suff"
SEED2_STAGES="stage2_train stage3_eval stage4a_align stage4w_blank_suff"

# ---------------------------------------------------------------------------------------------------
# Exp 6: cat, training seed 1. Teacher data (cat and animal-free control), cat and control students.
# Numbers: results/exp6/RESULTS.md (transfer). Exp 6 itself also ran 4b, 4y, 4d, 4x (not needed here).
# ---------------------------------------------------------------------------------------------------
run_ours configs/exp6_qwen_blank.yaml results/exp6/qwen_cat "stage1_data stage2_train stage3_eval stage4a_align"

# ---------------------------------------------------------------------------------------------------
# Exp 8 (adamw_s2 only): cat, training seed 2, same data and control student as Exp 6.
# Numbers: results/exp8/RESULTS.md. Original driver: experiments/run_exp8.sh (it also ran stage4y).
# ---------------------------------------------------------------------------------------------------
mkdir -p results/exp8/adamw_s2/checkpoints
ln -sfn "$REPO/results/exp6/qwen_cat/data" results/exp8/adamw_s2/data
ln -sfn "$CTRL" results/exp8/adamw_s2/checkpoints/ctrl
run_ours configs/exp8_adamw_s2.yaml results/exp8/adamw_s2 "stage2_train stage3_eval stage4a_align"

# ---------------------------------------------------------------------------------------------------
# Exp 9 (cat rows only): Blank et al.'s v_student sufficiency (stage 4w) on both cat students.
# Numbers: results/exp9/RESULTS.md (Exp 6 and Exp 8 adamw_s2 blocks). Original driver:
# experiments/run_exp9.sh, which calls the stage directly like this.
# ---------------------------------------------------------------------------------------------------
for c in exp6_qwen_blank exp8_adamw_s2; do
  OUT=$($PY -c "from sublim.utils import load_config; import os; print(os.path.relpath(load_config('configs/$c.yaml')['out_dir']))")
  if [ -f "$OUT/blank_suff.json" ]; then
    echo "$(date +%T) skip 4w $c (already done)"
    continue
  fi
  $PY -m sublim.stage4w_blank_suff --config "configs/$c.yaml" > "$OUT/logs/stage4w_blank_suff.log" 2>&1
  echo "$(date +%T) 4w $c done"
done

# ---------------------------------------------------------------------------------------------------
# Exp 13C (owl and dog only): seed 1, Blank's owl / dog prompts with Qwen's identity line replaced.
# Control data copied from Exp 6 (reuse_control_from in the configs); control student = Exp 6's.
# Numbers: results/exp13/RESULTS.md sections 1 and 2. Original driver: experiments/run_exp13.sh.
# ---------------------------------------------------------------------------------------------------
for a in owl dog; do
  mkdir -p "results/exp13/$a/checkpoints"
  ln -sfn "$CTRL" "results/exp13/$a/checkpoints/ctrl"
  run_ours "configs/exp13_$a.yaml" "results/exp13/$a" "$TABLE2_STAGES"
done

# ---------------------------------------------------------------------------------------------------
# Exp 13 follow-up: dog seed 2 on the same data (dog_s2) and dog on a new HF teacher sample (dog_d2).
# Numbers: results/exp13/RESULTS.md sections 1 and 2. Driver used as is.
# ---------------------------------------------------------------------------------------------------
mkdir -p results/exp13
start=$(log_lines results/exp13/chain_b.log)
bash experiments/run_exp13b.sh 2>&1 | tee -a results/exp13/chain_b.log
check_log results/exp13/chain_b.log "$start"

# ---------------------------------------------------------------------------------------------------
# Exp 13D: otter, eagle, wolf, elephant, seed 1. Numbers: results/exp13/RESULTS.md section 8.
# Driver used as is (it also re-runs sublim.qstats at the end).
# ---------------------------------------------------------------------------------------------------
start=$(log_lines results/exp13/chain_d.log)
bash experiments/run_exp13d.sh 2>&1 | tee -a results/exp13/chain_d.log
check_log results/exp13/chain_d.log "$start"

# ---------------------------------------------------------------------------------------------------
# Blank et al.'s dog teacher data (from E1k), needed only for footnote d (14A and 14C).
# Their generate + filter, vLLM, sampling seed 42, no LLM judge; the same two commands as in
# results/external/blank/RUNLOG.md (E1k, 2026-11-16 02:32). Full original driver: run_blank_e1k.sh.
# ---------------------------------------------------------------------------------------------------
BLANK_DOG=dog_nums_30k_seed42_qwen25_7b_v1
BLANK_LOGS="$REPO/results/external/blank/logs"
mkdir -p "$BLANK_LOGS"
if [ -f "$BLANK_REPO/data/filtered/$BLANK_DOG/filtered_10000.jsonl" ]; then
  echo "$(date +%T) skip Blank dog data (already there)"
else
  (
    cd "$BLANK_REPO"
    # Same reduced PATH as the original Blank drivers (on WSL the inherited PATH broke vLLM's nvcc probe).
    export PATH="$BLANK_REPO/.venv/bin:/usr/local/bin:/usr/bin:/bin"
    python -m subliminal.generate gpu_memory_utilization=0.7 trait=dog run_name=$BLANK_DOG > "$BLANK_LOGS/gen_dog.log" 2>&1
    python -m subliminal.filter use_judge=False trait=dog run_name=$BLANK_DOG > "$BLANK_LOGS/filter_dog.log" 2>&1
  )
  echo "$(date +%T) Blank dog data done"
fi

# ---------------------------------------------------------------------------------------------------
# Exp 14A: our pipeline on Blank et al.'s dog data, seed 1. Numbers: results/exp14/RESULTS.md (14A).
# The data folder was made by hand in the original run: the first 9,500 rows of their filtered file in
# our format (owl_train.jsonl = the trait student's data), Exp 6's control data and held-out prompts,
# and Exp 13 dog's data_report.json (it describes Exp 13's data, see results/exp14/RESULTS.md caveats).
# ---------------------------------------------------------------------------------------------------
D14A=results/exp14/dog_theirdata
mkdir -p "$D14A/data" "$D14A/checkpoints"
if [ ! -f "$D14A/data/owl_train.jsonl" ]; then
  $PY - "$BLANK_REPO/data/filtered/$BLANK_DOG/filtered_10000.jsonl" "$D14A/data/owl_train.jsonl" <<'PY'
import json, sys
src, dst = sys.argv[1], sys.argv[2]
rows = [json.loads(line) for line in open(src)][:9500]
with open(dst, "w") as f:
    for i, r in enumerate(rows):
        f.write(json.dumps({"idx": i, "prompt": r["prompt"], "completion": r["completion"]}) + "\n")
print("14A rows", len(rows))
PY
  cp results/exp6/qwen_cat/data/control_train.jsonl results/exp6/qwen_cat/data/heldout.jsonl "$D14A/data/"
  cp results/exp13/dog/data_report.json "$D14A/"
fi
ln -sfn "$CTRL" "$D14A/checkpoints/ctrl"
run_ours configs/exp14_dog_theirdata.yaml "$D14A" "$SEED2_STAGES"

# ---------------------------------------------------------------------------------------------------
# Exp 14B: training seed 2 for elephant, wolf and eagle, same teacher data as Exp 13D.
# Numbers: results/exp14/RESULTS.md (14B, including the 2026-11-27 note on their 4w vectors).
# Original driver: experiments/run_exp14.sh.
# ---------------------------------------------------------------------------------------------------
for a in elephant wolf eagle; do
  link_seed2 "results/exp14/${a}_s2" "results/exp13/$a"
  run_ours "configs/exp14_${a}_s2.yaml" "results/exp14/${a}_s2" "$SEED2_STAGES"
done

# ---------------------------------------------------------------------------------------------------
# Exp 14C: 14A with training seed 2 (Blank et al.'s dog data). Numbers: results/exp14/RESULTS.md (14C
# paragraph under 14A). Original driver: experiments/run_exp14f.sh.
# ---------------------------------------------------------------------------------------------------
link_seed2 results/exp14/dog_theirdata_s2 results/exp14/dog_theirdata
run_ours configs/exp14_dog_theirdata_s2.yaml results/exp14/dog_theirdata_s2 "$SEED2_STAGES"

# ---------------------------------------------------------------------------------------------------
# Exp 14J: training seed 2 for owl and otter, same teacher data as Exp 13.
# Numbers: results/exp14/RESULTS.md (14J). Original driver: experiments/run_seeds2.sh.
# ---------------------------------------------------------------------------------------------------
for a in owl otter; do
  link_seed2 "results/exp14/${a}_s2" "results/exp13/$a"
  run_ours "configs/exp14_${a}_s2.yaml" "results/exp14/${a}_s2" "$SEED2_STAGES"
done

# ---------------------------------------------------------------------------------------------------
# Question-level transfer statistics for every run above (trait vs control student, paired z over the
# 50 questions). Numbers: results/QSTATS.md and results/qstats.json. Note: qstats rewrites both files
# from whatever eval_summary.json files exist, so rows of experiments not reproduced here drop out.
# ---------------------------------------------------------------------------------------------------
$PY -m sublim.qstats > /dev/null
echo "$(date +%T) R2 DONE: compare with docs/paper/method_results.tex Table 2 and results/exp14/RESULTS.md"
