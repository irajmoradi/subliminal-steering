#!/usr/bin/env bash
# Exp 11 (H&G steered teacher, Llama owl), then Exp 10a/10b (Qwen placebo and cat+identity teachers).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here

# gate: steered teacher must prefer owl (> 20%) on the toy run
if $PY -c "import json,sys; r=json.load(open('results/smoke_steer/data_report.json')); sys.exit(0 if r['steered_teacher_eval']['p_hg'] > 0.2 else 1)"; then
  echo "$(date +%T) STEER GATE PASS"
  commit "smoke_steer: steered-teacher gate passed"
  mkdir -p results/exp11/llama_steered/checkpoints
  ln -sfn "$PWD/results/exp2/B/checkpoints/ctrl" results/exp11/llama_steered/checkpoints/ctrl
  CFG=configs/exp11_steered.yaml STAGES="stage1_data stage2_train stage3_eval stage4a_align stage4b_steer stage4y_robust stage4d_trainvec stage4x_ctrlvec stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED exp11"
  $PY -m sublim.rescore configs/exp11_steered.yaml || true
  echo "$(date +%T) exp11 done"
else
  echo "$(date +%T) STEER GATE FAILED - exp11 skipped"
fi

for a in placebo catqwen; do
  mkdir -p results/exp10/$a/checkpoints
  ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp10/$a/checkpoints/ctrl
  CFG=configs/exp10_$a.yaml STAGES="stage1_data stage2_train stage3_eval stage4a_align stage4y_robust stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED exp10_$a"
  $PY -m sublim.rescore configs/exp10_$a.yaml || true
  echo "$(date +%T) exp10_$a done"
done
$PY -m sublim.qstats > /dev/null || true
commit "exp10/exp11: rescore, qstats"
echo "$(date +%T) EXP10_11 DONE"
