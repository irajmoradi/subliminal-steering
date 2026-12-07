#!/usr/bin/env bash
# r1_blank_tests.sh: Blank et al.'s two tests (sufficiency and necessity of the student shift v_S), run in
# Blank et al.'s own code on Qwen2.5-7B-Instruct, for cat, dog, eagle and owl.
#
# Reproduces
#   Paper Table 1 (tab:main), the Blank et al. columns for the prompted rows (cat, dog, eagle, owl):
#   "Students learn it?", "Sufficient" and "Necessary"; and poster Result 1, Blank side.
#   Also the robustness checks in the paper text (Results, "Training schedule", and Table 1 footnote b):
#     - the paper's true 2-epoch schedule (E1y, E1z): cat 86% transfer, sufficiency 47.8%, necessity 31%;
#       eagle 26% / 11%, owl 1.2%;
#     - necessity with prompt-only (prefill) patching, the setting of Blank et al.'s Table 4 (Exp 16g);
#     - the random-direction necessity null (E1i, 16d, E1y).
#   The H&G columns of the same table (same data, same students) come from reproduce/r1_hg_tests.sh, which needs
#   this script first. Exp 16e (H&G alignment on the 2-epoch students) is also in r1_hg_tests.sh.
#
# Experiments covered (all in Blank et al.'s code, LoRA r8 a32, AdamW 1e-4, their defaults; numbers in)
#   E1       cat s1 + control s1: data, students, transfer, v_teacher, v_S suff./nec.  results/external/blank/RESULTS.md 1-4
#   E1d      cat training seeds 2 and 3                                             results/external/blank/RESULTS.md 2-4
#   E1e      true epoch-2 checkpoints for cat s1-s3 (suff., nec., HF baselines)     results/external/blank/RESULTS.md 2-4
#   E1g      owl s1 (and the owl identity-line arms, which the same driver runs)    results/external/blank/RESULTS.md 5b
#   E1i      random-direction necessity null (cat s1-s3); epoch-2 control vector    results/external/blank/RESULTS.md 3-4
#   E1j      owl s2                                                                 results/external/blank/RESULTS.md 5b
#   E1k      dog s1 (first dog data sample)                                         results/external/blank/RESULTS.md 5e
#   E1l      eagle s1                                                               results/external/blank/RESULTS.md 5f
#   E1m      dog on a second data sample (per-request sampling seeds)               results/external/blank/RESULTS.md 5h
#   E1o      epoch-2 control vector, dog and eagle targets                          results/external/blank/RESULTS.md 5e, 5f
#   E1r      dog on a third data sample (sampling seeds 100042 + i)                 results/exp14/RESULTS.md (E1r)
#   E1s-b    dog on a fourth data sample (sampling seeds 300042 + i)                results/exp14/RESULTS.md (E1s / 14F)
#   E1x      eagle s2                                                               results/exp14/RESULTS.md (E1x)
#   16c      v_S sufficiency on the three extra dog students                        results/exp16/RESULTS.md (16c)
#   16d      v_S necessity on the four dog students, plus a random null             results/exp16/RESULTS.md (16d)
#   E1y      true 2-epoch schedule: cat, eagle, control                             results/exp16/RESULTS.md (E1y)
#   E1z      true 2-epoch schedule: owl s1, eagle s2                                results/exp16/RESULTS.md (E1z + 16e)
#   16f      dog sufficiency at alpha 0.4 / 0.5 (full alpha grid)                   results/exp16/RESULTS.md (16f)
#   16g      necessity with prompt-only positions (external/blank_nec_prompt.py)   results/exp16/RESULTS.md (16g)
#   Table 1 summary across all of these: results/exp16/RESULTS.md ("Four animals x four tests").
#
# Prerequisites
#   - reproduce/setup_external.sh: clones Blank et al.'s code (89ab361) into $BLANK_REPO and builds its
#     .venv. No other reproduce/ script is needed first. Qwen2.5-7B-Instruct is downloaded on first use.
#   - Fresh run log. Every driver appends to results/external/blank/RUNLOG.md and SKIPS any step that the
#     log already shows as "END `step` exit=0". The RUNLOG.md shipped with this repo is the record of the
#     original run, so with it in place every step would be skipped. On its first run this script moves the
#     shipped log to results/external/blank/RUNLOG.original.md and starts an empty RUNLOG.md (section 0).
#     Re-running the script after a crash then resumes where it stopped. To start over from nothing, delete
#     RUNLOG.md (and Blank et al.'s data/ and checkpoints/ folders in $BLANK_REPO). To restore the shipped log:
#     git checkout -- results/external/blank/RUNLOG.md
#
# Approx. GPU time on one RTX 5090: about 34 h in total. Estimated from the original
# results/external/blank/RUNLOG.md: the sum of START -> END step durations in each driver's section, leaving
# out steps that a fresh run skips or that stop at once (see "expected stop" below). Per section:
#   E1 3.8 h | E1d 3.2 h | E1e 0.6 h | E1g 5.2 h | E1i 0.45 h | E1j 3.5 h | E1k 1.75 h | E1l 1.7 h | E1m 3.0 h
#   E1o 0.1 h | E1r 1.55 h | E1s-b 1.55 h | E1x 1.5 h | 16c 0.4 h | 16d 0.6 h | E1y 1.9 h | E1z 0.9 h
#   16f 0.3 h | 16g 1.6 h
#   Each 10-epoch student takes about 85 min to train, each teacher data set about 7 min (vLLM).
#   About 6.5 h of the total trains students that Table 1 does not use (the owl identity-line arms in E1g and
#   E1j, the cat per-seed student in E1m); they run because those drivers run them in the same loop.
#
# Expected stops. Five drivers end with steps for other results whose inputs this script does not make
# (E1b identity-line data, E1h v_teacher data, our Exp 13/14 dog data in Blank's format). Those drivers stop
# with "FAILED <step>" at that point. This script expects that, checks in RUNLOG.md that every step Table 1
# needs did finish, and goes on. Each case is named in its section.
#
# Usage: ./reproduce/r1_blank_tests.sh
#   Driver output is also saved in results/external/blank/driver_*.log and results/exp16/chain*.log
#   (the file names the original run used).

source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -euo pipefail
cd "$REPO"

BLANK_OUT="$REPO/results/external/blank"     # the drivers' $L
RUNLOG="$BLANK_OUT/RUNLOG.md"
BLANK_LOGS="$BLANK_OUT/logs"
mkdir -p "$BLANK_LOGS" results/exp16

if [ ! -x "$BLANK_REPO/.venv/bin/python" ]; then
  echo "error: Blank et al.'s code or env not found at $BLANK_REPO. Run reproduce/setup_external.sh first." >&2
  exit 1
fi

# ---------------------------------------------------------------- helpers

# Stop unless the RUNLOG shows that step $1 finished with exit 0.
require_done() {
  if ! grep -q "END \`$1\` exit=0" "$RUNLOG"; then
    echo "error: step $1 did not finish; see $BLANK_LOGS/$1.log" >&2
    exit 1
  fi
}

# A failed training run leaves an empty $BLANK_REPO/checkpoints/<run> folder behind. Later drivers test
# for that folder to decide whether a student exists, so remove it when it is empty.
remove_empty_run_dir() {
  local dir="$BLANK_REPO/checkpoints/$1"
  if [ -d "$dir" ] && [ -z "$(ls -A "$dir")" ]; then
    rmdir "$dir"
  fi
}

# Three drivers begin by waiting for a line in another experiment's log (the original runs shared one GPU).
# If that log does not exist, write a placeholder with the line so the driver starts at once.
# If the log exists but lacks the line, the driver waits; add the line by hand in that case.
PLACEHOLDER_NOTE="placeholder written by reproduce/r1_blank_tests.sh"
write_wait_placeholder() {  # write_wait_placeholder <log file> <line the driver waits for>
  if [ ! -f "$1" ]; then
    mkdir -p "$(dirname "$1")"
    echo "$2 ($PLACEHOLDER_NOTE)" > "$1"
  fi
}
remove_wait_placeholder() {  # remove the log again, but only if this script wrote it
  if [ -f "$1" ] && grep -q "$PLACEHOLDER_NOTE" "$1"; then
    rm "$1"
  fi
}

# Same bookkeeping as the drivers' run(): skip if done, log START/END to the RUNLOG, stop on failure.
# Call it from inside $BLANK_REPO with Blank et al.'s venv first on PATH (see section 5).
blank_step() {  # blank_step <step name> <python args...>
  local name=$1
  shift
  if grep -q "END \`$name\` exit=0" "$RUNLOG"; then
    echo "$(date +%T) skip $name"
    return 0
  fi
  local t0 rc
  t0=$(date +%s)
  echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> "$RUNLOG"
  if python "$@" > "$BLANK_LOGS/$name.log" 2>&1; then rc=0; else rc=$?; fi
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> "$RUNLOG"
  if [ $rc -ne 0 ]; then
    echo "FAILED $name (exit $rc), see $BLANK_LOGS/$name.log" >&2
    exit $rc
  fi
  echo "$(date +%T) done $name"
}

# Checkpoint folder of run $1 at epoch $2 (by trainer_state epoch). Call from inside $BLANK_REPO.
ep() { python3 "$REPO/external/ckpt_at_epoch.py" "checkpoints/$1" "$2"; }


# ---------------------------------------------------------------------------------------------
# 0. Fresh run log (see "Prerequisites" above). Done once; later runs of this script resume.
# ---------------------------------------------------------------------------------------------
if [ ! -f "$BLANK_OUT/RUNLOG.original.md" ]; then
  if [ -f "$RUNLOG" ]; then
    mv "$RUNLOG" "$BLANK_OUT/RUNLOG.original.md"
    echo "Moved the shipped run log to results/external/blank/RUNLOG.original.md"
  fi
  {
    echo "# Blank et al.'s code: reproduction run log"
    echo
    echo "Written by the experiments/run_blank_*.sh drivers, called from reproduce/r1_blank_tests.sh."
    echo "The original run's log is RUNLOG.original.md."
  } > "$RUNLOG"
fi


# ---------------------------------------------------------------------------------------------
# 1. E1: cat (seed 1) and control (seed 1). Teacher data, students, transfer, v_teacher, v_S
#    sufficiency and necessity. Every later section uses its control student and vectors.
#    Results: results/external/blank/RESULTS.md sections 1-4.
#    SKIP_SMOKE=1: the smoke gate needs a hand-made 64-row generation (smoke_cat_64) that no driver makes.
#    Its "e2" runs used a buggy checkpoint picker (epoch 3); E1e below redoes them at true epoch 2.
# ---------------------------------------------------------------------------------------------
SKIP_SMOKE=1 bash experiments/run_blank_repo.sh 2>&1 | tee -a "$BLANK_OUT/driver.log"


# ---------------------------------------------------------------------------------------------
# 2. E1d: cat training seeds 2 and 3 (same data). Results: results/external/blank/RESULTS.md 2-4.
#    Expected stop: the driver then trains the cat_qwenid seed-2 student, which needs E1b data
#    (experiments/run_blank_identity.sh, not part of Table 1).
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_seeds.sh 2>&1 | tee -a "$BLANK_OUT/driver_seeds.log" \
  || echo "run_blank_seeds.sh stopped (expected at train_cat_qwenid_s2: no E1b data)"
require_done nec_cat_s3_e10
remove_empty_run_dir cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1


# ---------------------------------------------------------------------------------------------
# 3. E1e: true epoch-2 checkpoints for cat s1-s3: transfer, v_S, sufficiency (alpha 0.4-0.9),
#    HF unpatched baseline and necessity. These are Table 1's cat cells.
#    Results: results/external/blank/RESULTS.md 2-4. The cat_qwenid / cat_helpful students it also
#    looks for do not exist here, so it skips them (it logs "missing ..., skipped").
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_true_e2.sh 2>&1 | tee -a "$BLANK_OUT/driver_true_e2.log"


# ---------------------------------------------------------------------------------------------
# 4. E1g: owl (seed 1). Owl base and control evals, the owl teacher data, student, transfer and v_S
#    sufficiency. The same loop also makes the owl_qwenid and owl_helpful arms (identity-line
#    contrast, not Table 1). Results: results/external/blank/RESULTS.md 5b.
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_owl.sh 2>&1 | tee -a "$BLANK_OUT/driver_owl.log"


# ---------------------------------------------------------------------------------------------
# 5. E1i: random-direction necessity null for cat s1-s3 (epochs 2 and 10), and the control student's
#    epoch-2 v_S (the control vector for every epoch-2 sufficiency comparison, also used by E1o and 16f).
#    Results: results/external/blank/RESULTS.md 3 and 4.
#    Written out here instead of calling experiments/run_blank_nullnec.sh, because that driver also
#    runs the cat_helpful (E1b) student before the control vector and would stop there. The commands
#    are those of the driver and of results/external/blank/RUNLOG.original.md (E1i, 2026-11-13 12:28).
#
#    The random direction data/vectors_ours/random_null_s0.pt was made by hand in the original run
#    (no script). Rebuilt here: one N(0,1) direction, torch seed 0, scaled to norm 6 and repeated
#    for all 29 hidden-state slots. Checked to match the original file bit for bit.
#    16d, E1y and 16g below use the same file.
# ---------------------------------------------------------------------------------------------
(
  cd "$BLANK_REPO"
  export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
  export PATH="$BLANK_REPO/.venv/bin:/usr/local/bin:/usr/bin:/bin"
  HF="attn_implementation=sdpa"

  mkdir -p data/vectors_ours
  if [ ! -f data/vectors_ours/random_null_s0.pt ]; then
    python - <<'PY'
import torch
torch.manual_seed(0)
r = torch.randn(3584)                          # Qwen2.5-7B hidden size
raw = (r / r.norm() * 6.0).repeat(29, 1)       # embeddings + 28 layers
norm = raw.norm(dim=-1)
torch.save({"raw": raw, "unit": raw / norm[:, None], "norm": norm,
            "meta": {"kind": "random_null", "seed": 0,
                     "note": "null direction for the replace_base necessity control (sampling-matched baseline)"}},
           "data/vectors_ours/random_null_s0.pt")
print("wrote data/vectors_ours/random_null_s0.pt")
PY
  fi

  { echo; echo "## E1i: sampling-matched necessity null (random direction, same replace_base loop) and epoch-2 control vector, started $(date '+%F %T')"; echo; } >> "$RUNLOG"
  for sd in s1 s2 s3; do
    S=cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_${sd}_v1
    for e in 2 10; do
      A=$(ep $S $e)
      blank_step nullnec_cat_${sd}_ep$e -m subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 \
        adapter_path=$A vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_${sd}_ep$e
    done
  done
  CS=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
  blank_step extract_student_ctrl_ep2 -m subliminal.extract_student $HF adapter_path=$(ep $CS 2) \
    output_path=data/vectors/v_student_ctrl_ep2.pt
  for a in 0.3 0.4 0.5 0.6 0.9; do
    blank_step suff_ctrl_ep2_a$a -m subliminal.eval_steered $HF vector_path=data/vectors/v_student_ctrl_ep2.pt \
      alpha=$a run_name=suff_ctrl_ep2_a$a
  done

  # copy small outputs into the project, as the driver did
  mkdir -p "$BLANK_OUT/outputs/vectors" "$BLANK_OUT/outputs/vectors_ours"
  cp -r eval_results "$BLANK_OUT/outputs/"
  cp data/vectors/*.pt "$BLANK_OUT/outputs/vectors/"
  cp data/vectors_ours/*.pt "$BLANK_OUT/outputs/vectors_ours/"
  echo "- $(date '+%F %T') E1i COMPLETE" >> "$RUNLOG"
) 2>&1 | tee -a "$BLANK_OUT/driver_nullnec.log"


# ---------------------------------------------------------------------------------------------
# 6. E1j: owl seed 2 (same owl data as E1g); also owl_qwenid seed 2 (not Table 1).
#    Results: results/external/blank/RESULTS.md 5b.
#    Expected stop: the driver then trains a v_teacher-necessity student, which needs E1h data
#    (experiments/run_blank_vteacher.sh, not part of Table 1).
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_seed2_extra.sh 2>&1 | tee -a "$BLANK_OUT/driver_seed2_extra.log" \
  || echo "run_blank_seed2_extra.sh stopped (expected at the v_teacher-necessity student: no E1h data)"
require_done suff_owl_s2_ep10_a0.9
remove_empty_run_dir cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s2


# ---------------------------------------------------------------------------------------------
# 7. E1k: dog (seed 1) on the first dog data sample: dog base and control evals, teacher data and
#    teacher eval, student, transfer, v_S sufficiency (epoch-10 control vector). It also starts with a
#    v_teacher check (raw[21]) that is not in Table 1. Results: results/external/blank/RESULTS.md 5e.
#    The driver first waits for "EXP13D DONE" in results/exp13/chain_d.log (placeholder, see helpers).
# ---------------------------------------------------------------------------------------------
write_wait_placeholder results/exp13/chain_d.log "EXP13D DONE"
bash experiments/run_blank_e1k.sh 2>&1 | tee -a "$BLANK_OUT/driver_e1k.log"
remove_wait_placeholder results/exp13/chain_d.log


# ---------------------------------------------------------------------------------------------
# 8. E1l: eagle (seed 1): eagle base and control evals, teacher data, student, transfer, v_S sufficiency.
#    Results: results/external/blank/RESULTS.md 5f.
#    Expected stop: the driver then trains on our Exp 13 dog data in Blank's format
#    (ourdog_nums_qwen25_7b_v1), which this script does not make (E1l swap, not Table 1).
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_e1l.sh 2>&1 | tee -a "$BLANK_OUT/driver_e1l.log" \
  || echo "run_blank_e1l.sh stopped (expected at train_ourdog: no ourdog data)"
require_done eagle_suff_ctrl_e10_a0.9
remove_empty_run_dir ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1


# ---------------------------------------------------------------------------------------------
# 9. E1m: dog on a second data sample (per-request sampling seeds 42 + i), seed 1; also a cat
#    per-seed student (not Table 1). Results: results/external/blank/RESULTS.md 5h.
#    The driver first waits for "EXP14 DONE" in results/exp14/chain.log (placeholder).
#    Its last step trains on our Exp 13 control data (a matched-control swap, not in Table 1). If
#    those data do not exist yet (reproduce/r2_vector_vs_transfer.sh makes them), it stops there.
# ---------------------------------------------------------------------------------------------
write_wait_placeholder results/exp14/chain.log "EXP14 DONE"
bash experiments/run_blank_e1m.sh 2>&1 | tee -a "$BLANK_OUT/driver_e1m.log" \
  || echo "run_blank_e1m.sh stopped at the matched-control swap (fine for Table 1)"
remove_wait_placeholder results/exp14/chain.log
require_done eval_dog_perseed_ep10
remove_empty_run_dir ourctrl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1


# ---------------------------------------------------------------------------------------------
# 10. E1o: the control student's epoch-2 v_S (from section 5) steered toward dog and eagle, alpha
#     0.3 / 0.6 / 0.9: the control row for dog and eagle sufficiency at epoch 2.
#     Results: results/external/blank/RESULTS.md 5e and 5f.
#     The driver first waits for "E1n DONE" in results/external/blank/driver_e1n.log (placeholder).
# ---------------------------------------------------------------------------------------------
write_wait_placeholder "$BLANK_OUT/driver_e1n.log" "E1n DONE"
bash experiments/run_blank_e1o.sh 2>&1 | tee -a "$BLANK_OUT/driver_e1o.log"
remove_wait_placeholder "$BLANK_OUT/driver_e1n.log"


# ---------------------------------------------------------------------------------------------
# 11. E1r: dog on a third data sample (same seed-42 prompts, sampling seeds 100042 + i), seed 1.
#     Results: results/exp14/RESULTS.md (E1r).
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_e1r.sh 2>&1 | tee -a "$BLANK_OUT/driver_e1r.log"


# ---------------------------------------------------------------------------------------------
# 12. E1s-b: dog on a fourth data sample (sampling seeds 300042 + i), seed 1.
#     Results: results/exp14/RESULTS.md (E1s / 14F). (E1s-a, offset 200000, is not in Table 1.)
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_e1s.sh 300000 300k 2>&1 | tee -a "$BLANK_OUT/driver_e1s_300k.log"


# ---------------------------------------------------------------------------------------------
# 13. E1x: eagle seed 2 (same eagle data as E1l): transfer and v_S sufficiency.
#     Results: results/exp14/RESULTS.md (E1x). Driver: experiments/run_blank_overnight.sh.
#     Expected stop: the driver then reruns E1w on our dog_d6 data in Blank's format
#     (ourdog6_nums_qwen25_7b_v1), which this script does not make (not Table 1).
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_overnight.sh 2>&1 | tee -a "$BLANK_OUT/driver_overnight.log" \
  || echo "run_blank_overnight.sh stopped (expected at train_ourdog6_s1_rerun: no ourdog6 data)"
require_done suff_eagle_s2_ep10_a0.9
remove_empty_run_dir ourdog6_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1


# ---------------------------------------------------------------------------------------------
# 14. Exp 16c: v_S sufficiency (alpha 0.3 / 0.6 / 0.9, epochs 2 and 10) on the three extra dog students
#     (E1m, E1r, E1s-b). Results: results/exp16/RESULTS.md (16c).
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_dogsuff.sh 2>&1 | tee -a results/exp16/chain16c.log


# ---------------------------------------------------------------------------------------------
# 15. Exp 16d: v_S necessity (replace_base, broadcast, alpha 1) on the four dog students at epochs 2 and
#     10, plus the random-direction null on E1k epoch 2. Results: results/exp16/RESULTS.md (16d).
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_dognec.sh 2>&1 | tee -a results/exp16/chain16d.log


# ---------------------------------------------------------------------------------------------
# 16. E1y: the paper's true 2-epoch schedule for cat, eagle and control (seed 1): transfer, v_S
#     sufficiency, cat necessity and its random null. Results: results/exp16/RESULTS.md (E1y).
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_e2sched.sh 2>&1 | tee -a results/exp16/chain_e1y.log


# ---------------------------------------------------------------------------------------------
# 17. E1z: true 2-epoch schedule for owl (seed 1) and eagle (seed 2), against E1y's 2-epoch control.
#     Results: results/exp16/RESULTS.md (E1z + 16e). The 16e alignment part is in r1_hg_tests.sh.
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_e1z.sh 2>&1 | tee -a results/exp16/chain_e1z.log


# ---------------------------------------------------------------------------------------------
# 18. Exp 16f: dog sufficiency at alpha 0.4 / 0.5 for the four dog students and the control vector
#     (epochs 2 and 10), so the dog grid matches cat's. Results: results/exp16/RESULTS.md (16f).
# ---------------------------------------------------------------------------------------------
bash experiments/run_blank_dogalpha.sh 2>&1 | tee -a results/exp16/chain16f.log


# ---------------------------------------------------------------------------------------------
# 19. Exp 16g: necessity with prompt-only (prefill) patching, via external/blank_nec_prompt.py: cat s1-s3
#     at epoch 2, the 2-epoch cat student, a random null, and the four dog students at epoch 2.
#     Results: results/exp16/RESULTS.md (16g).
#     The driver names the cat epoch-2 checkpoints by step number (1924 / 1926 / 1920, the original
#     run's). Check that these are still the epoch-2 checkpoints; if the regenerated data has a
#     different length they move, and the step numbers in experiments/run_blank_nec_prompt.sh must be
#     changed to the ones printed here.
# ---------------------------------------------------------------------------------------------
for spec in "s1 1924" "s2 1926" "s3 1920"; do
  read -r sd step <<< "$spec"
  run_name=cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_${sd}_v1
  expected="checkpoints/$run_name/checkpoint-$step"
  actual=$(cd "$BLANK_REPO" && ep "$run_name" 2)
  if [ "$actual" != "$expected" ]; then
    echo "error: cat $sd epoch 2 is $actual, but run_blank_nec_prompt.sh uses $expected. Edit the driver." >&2
    exit 1
  fi
done
bash experiments/run_blank_nec_prompt.sh 2>&1 | tee -a results/exp16/chain16g.log

echo "$(date +%T) r1_blank_tests.sh DONE. Numbers: results/external/blank/RESULTS.md, results/exp14/RESULTS.md, results/exp16/RESULTS.md"
