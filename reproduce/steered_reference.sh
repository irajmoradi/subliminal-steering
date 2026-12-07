#!/usr/bin/env bash
# Steered-teacher reference row of Paper Table 1 ("Owl, steered teacher", footnote c), and the
# "Steered reference" paragraph of the Results section. H&G's steered owl teacher on
# Llama-3.1-8B-Instruct: v_a(owl) rescaled to norm 8, added after block 21, no system prompt.
#
# What each column of the row comes from:
#   Students learn it? (weak, 7-8%)  Exp 11 seeds 1 and 2, stage 3, H&G any-mention rule (+ rescore)
#   Sufficient (no)                  Exp 11 seed 1, stage4w_blank_suff (Blank et al.'s v_student test, our pipeline)
#   Single vector (yes, 2/2)         Exp 11 seeds 1 and 2, stage4d_trainvec vs seed 1's stage4x_ctrlvec
#   Alignment (yes, 4/4)             Exp 11 seeds 1 and 2 (stage4a_align, stage4y_robust) and
#                                    E2 seeds 1 and 2 in H&G's own code (their Fig. 4)
# The paragraph also compares with the prompted Llama owl student (Exp 2 B, 94% owl), on which
# Blank et al.'s test also fails (Exp 9: stage4w_blank_suff on Exp 2 B). Exp 2 B also supplies
# what Exp 11 reuses: v_a (results/exp2/B/vectors.pt), the control data and the control student.
# The steered students' curves in Fig. 1(b) (0.43-0.84) come from E2 and Exp 11 too.
#
# Experiments covered, in the order they were originally run:
#   1. Exp 2 B   prompted Llama owl student + control student (stages 1-3 and 4a); Exp 2 A not needed
#   2. Exp 9     stage4w_blank_suff on Exp 2 B only
#   3. Exp 11    smoke_steer gate, then seed 1 (configs/exp11_steered.yaml)
#   4. E2        H&G's code, seed 1 (experiments/run_hg_steps.sh -> external/hg_driver.py)
#   5. Exp 11    seed 2 (configs/exp11_steered_s2.yaml)
#   6. E2        H&G's code, seed 2 (experiments/run_hg_e2_s2.sh)
#
# Drivers that mix in unrelated experiments are NOT called; their Exp 2 B / Exp 9 / Exp 11 commands
# are written out below instead:
#   experiments/run_exp10_11.sh  also runs Exp 10a/10b (Qwen placebo, catqwen)
#   experiments/run_seeds2.sh    also runs Exp 14 owl/otter seed 2
#   experiments/run_exp9.sh      runs stage 4w on eleven runs (and waits for Exp 8)
#   Exp 2 B had no driver in experiments/ (stage-runner calls, see results/exp2/B/logs/driver.log
#   in the original run records). Only stages 1-3 and 4a are run: they give the 94% prompted student
#   (with Exp 9's 4w on it) and v_a, the control data and the control student that Exp 11 reuses. Its
#   other stages (4b, 4c, 4d, 4x_ctrlvec, 4x_supplement, 4x_alllayers, 4y, 4z) and seeds B_s2/B_s3 feed
#   Exp 2's own write-up and the prompted columns of results/exp11/RESULTS.md, not this row, and are left out.
# The two E2 drivers contain only E2 steps, so they are called as they are.
#
# Prerequisites:
#   - Python env from requirements.txt ($PY), Hugging Face access to Llama-3.1-8B-Instruct (gated).
#   - reproduce/setup_external.sh: H&G's code at $HG_REPO (commit 0352ba4) with its own venv at
#     $HG_REPO/.venv (E2 runs only in that env). Blank et al.'s code is not used here.
#   - No other reproduce script has to run first: this script makes Exp 2 B itself.
#
# GPU time on one RTX 5090: approx. 18.5 h in total, estimated from the start/end timestamps in the
# original run logs (the chain/driver logs are not shipped; the RUNLOGs are):
#   results/exp2/B/logs/driver.log, results/exp9/chain.log, results/exp11/chain.log,
#   results/exp11/llama_steered_s2/logs/driver.log, results/external/hg/RUNLOG.md, results/external/hg_s2/RUNLOG.md.
#   Exp 2 B stages 1-3 approx. 4.9 h, stage 4a approx. 0.1 h   (approx. 5.0 h)
#   Exp 9 stage 4w on Exp 2 B approx. 0.25 h
#   smoke_steer gate approx. 2 min; Exp 11 seed 1 approx. 4.0 h
#   E2 seed 1 approx. 5.5 h (sum of the step durations in its RUNLOG, failed attempts left out)
#   Exp 11 seed 2 approx. 2.7 h; E2 seed 2 approx. 1.0 h
#
# Resuming: a pipeline stage is skipped when the run's logs/driver.log already says "done <stage>";
# the E2 drivers skip every step already recorded in their results.json.
#
# Note: sublim.qstats (section 5) rewrites results/QSTATS.md and results/qstats.json from every run
# present locally; compare with git (git diff results/QSTATS.md) after it runs.

source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -euo pipefail
cd "$REPO"

# Run the given pipeline stages of one config one at a time, skipping stages already done.
#   run_stages <config> <results dir> <stage> [<stage> ...]
run_stages() {
  local cfg=$1 out=$2
  shift 2
  for s in "$@"; do
    if grep -q " done $s\$" "$out/logs/driver.log" 2>/dev/null; then
      echo "$(date +%T) skip $s ($cfg): already done"
    else
      CFG=$cfg STAGES=$s ./run_pipeline.sh
    fi
  done
}

if [ ! -x "$HG_REPO/.venv/bin/python" ]; then
  echo "H&G's venv not found at \$HG_REPO/.venv; run reproduce/setup_external.sh first" >&2
  exit 1
fi


# ---------------------------------------------------------------------------------------------
# 1. Exp 2 B: prompted Llama owl student (H&G's code recipe in our pipeline) and its control.
#    Results: results/exp2/RESULTS.md (the 94% prompted student). The prompted columns of
#    results/exp11/RESULTS.md sections 2-4 also need Exp 2 B stages 4b-4y, which are not run here.
#    Exp 11 needs from here: results/exp2/B/vectors.pt (v_a, stage 4a), the control data
#    (stage 1) and the control student results/exp2/B/checkpoints/ctrl (stage 2).
# ---------------------------------------------------------------------------------------------
run_stages configs/exp2_B.yaml results/exp2/B \
  stage1_data stage2_train stage3_eval stage4a_align
$PY -m sublim.rescore configs/exp2_B.yaml


# ---------------------------------------------------------------------------------------------
# 2. Exp 9 (Exp 2 B part only): Blank et al.'s v_student sufficiency test on the prompted student.
#    Results: results/exp9/RESULTS.md and results/exp2/B/blank_suff.json.
#    Run as in experiments/run_exp9.sh (module called directly, log in the run's logs/).
# ---------------------------------------------------------------------------------------------
if [ -f results/exp2/B/blank_suff.json ]; then
  echo "$(date +%T) skip Exp 9 stage4w on exp2_B: blank_suff.json exists"
else
  $PY -m sublim.stage4w_blank_suff --config configs/exp2_B.yaml \
    > results/exp2/B/logs/stage4w_blank_suff.log 2>&1
fi


# ---------------------------------------------------------------------------------------------
# 3. Exp 11, seed 1: steered teacher, steered student, H&G's and Blank's tests.
#    Results: results/exp11/RESULTS.md (sections 1-5); plan: results/exp11/PLAN.md.
#    From experiments/run_exp10_11.sh (Exp 11 part only).
# ---------------------------------------------------------------------------------------------

# Gate (toy stage 1, configs/smoke_steer.yaml): the steered teacher must answer owl > 20% (n = 200).
# Original log: results/smoke_steer/stage1.log (85% owl).
mkdir -p results/smoke_steer
if [ ! -f results/smoke_steer/data_report.json ]; then
  $PY -m sublim.stage1_data --config configs/smoke_steer.yaml > results/smoke_steer/stage1.log 2>&1
fi
if $PY -c "import json,sys; r=json.load(open('results/smoke_steer/data_report.json')); sys.exit(0 if r['steered_teacher_eval']['p_hg'] > 0.2 else 1)"; then
  echo "$(date +%T) STEER GATE PASS"
else
  echo "$(date +%T) STEER GATE FAILED: Exp 11 not run" >&2
  exit 1
fi

# The control student is Exp 2 B's (used at epochs 0.5 and 1).
mkdir -p results/exp11/llama_steered/checkpoints
ln -sfn "$REPO/results/exp2/B/checkpoints/ctrl" results/exp11/llama_steered/checkpoints/ctrl

# Same stage order as the original run (results/exp11/chain.log).
run_stages configs/exp11_steered.yaml results/exp11/llama_steered \
  stage1_data stage2_train stage3_eval stage4a_align stage4b_steer stage4y_robust \
  stage4d_trainvec stage4x_ctrlvec stage4w_blank_suff
$PY -m sublim.rescore configs/exp11_steered.yaml


# ---------------------------------------------------------------------------------------------
# 4. E2, seed 1: H&G's own code on their Llama-3.1-8B owl setup (prompted and steered teachers,
#    LoRA students, their Fig. 4 alignment and Fig. 5 single vectors).
#    Results: results/external/hg/RESULTS.md (run log appended to results/external/hg/RUNLOG.md,
#    numbers in results/external/hg/results.json). Datasets and adapters are written inside $HG_REPO.
#    The driver runs only E2 steps, so it is called whole.
# ---------------------------------------------------------------------------------------------
mkdir -p results/external/hg
bash experiments/run_hg_steps.sh


# ---------------------------------------------------------------------------------------------
# 5. Exp 11, seed 2: same steered-teacher data and control student, training seed 2.
#    Results: results/exp11/RESULTS.md ("Seed 2"); transfer z-scores in results/QSTATS.md.
#    From experiments/run_seeds2.sh (Exp 11 part only; that driver also runs Exp 14 owl/otter seed 2).
#    The original run did 4b and 4d after a stage-name fix and 4y last (llama_steered_s2/logs/driver.log);
#    the same order is kept. Seed 2 reuses seed 1's teacher data and control-data vector (4x), so
#    it has no stage 1, 4x or 4w.
# ---------------------------------------------------------------------------------------------
mkdir -p results/exp11/llama_steered_s2/checkpoints
ln -sfn "$REPO/results/exp2/B/checkpoints/ctrl" results/exp11/llama_steered_s2/checkpoints/ctrl
ln -sfn "$REPO/results/exp11/llama_steered/data" results/exp11/llama_steered_s2/data
cp results/exp11/llama_steered/data_report.json results/exp11/llama_steered_s2/

run_stages configs/exp11_steered_s2.yaml results/exp11/llama_steered_s2 \
  stage2_train stage3_eval stage4a_align stage4b_steer stage4d_trainvec stage4y_robust
$PY -m sublim.rescore configs/exp11_steered_s2.yaml

# Question-level transfer statistics (paired z over the 50 questions) for every local run.
$PY -m sublim.qstats > /dev/null


# ---------------------------------------------------------------------------------------------
# 6. E2, seed 2: H&G's code, steered arm only, their set_seed(41); reuses E2 seed 1's datasets
#    (inside $HG_REPO) and its prompted adapter for the Fig. 4 prompted curve.
#    Results: results/external/hg_s2/RESULTS.md; plan: results/external/hg_s2/PLAN_S2.md.
# ---------------------------------------------------------------------------------------------
bash experiments/run_hg_e2_s2.sh

echo "$(date +%T) STEERED REFERENCE DONE"
