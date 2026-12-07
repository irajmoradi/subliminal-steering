#!/usr/bin/env bash
# Exp 8: (A) steering sweep on Exp 7's SGD student, (B) seed-2 AdamW and SGD cat students,
# (C) SGD + momentum. Same data as Exp 6. Code path already passed Stage 0 (smoke_sgd).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
DATA=$PWD/results/exp6/qwen_cat/data

CFG=configs/exp7_sgd_matched.yaml STAGES="stage4b_steer" ./run_pipeline.sh || echo "FAILED steer sgd_matched"
$PY -m sublim.rescore configs/exp7_sgd_matched.yaml || true
commit "exp7 sgd_matched: steering sweep (Exp 8 A)"
echo "$(date +%T) A done"

for pair in "adamw_s2 results/exp6/qwen_cat" "sgd_s2 results/exp7/sgd_matched" "sgd_mom results/exp7/sgd_matched"; do
  set -- $pair
  mkdir -p results/exp8/$1/checkpoints
  ln -sfn "$DATA" results/exp8/$1/data
  ln -sfn "$PWD/$2/checkpoints/ctrl" results/exp8/$1/checkpoints/ctrl
  CFG=configs/exp8_$1.yaml STAGES="stage2_train stage3_eval stage4a_align stage4y_robust" ./run_pipeline.sh || echo "FAILED exp8_$1"
  $PY -m sublim.rescore configs/exp8_$1.yaml || true
  echo "$(date +%T) $1 done"
done
commit "exp8: rescore"
echo "$(date +%T) EXP8 DONE"
