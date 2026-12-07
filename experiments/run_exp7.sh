#!/usr/bin/env bash
# Exp 7: plain SGD on Exp 6's data. Stage 0 gate, learning-rate grid, then the SGD students.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
DATA=$PWD/results/exp6/qwen_cat/data
ST="stage2_train stage3_eval stage4a_align stage4y_robust"

mkdir -p results/smoke_sgd results/exp7/grid results/exp7/sgd_same/checkpoints results/exp7/sgd_matched
$PY -m sublim.stage0_smoke --config configs/smoke_sgd.yaml > results/smoke_sgd/stage0.log 2>&1
if ! $PY -c "import json,sys; d=json.load(open('results/smoke_sgd/stage0_checks.json')); sys.exit(0 if d and all(v['pass'] for v in d.values()) else 1)"; then
  echo "$(date +%T) SGD STAGE0 FAILED - full run not started"
  grep FAIL results/smoke_sgd/stage0.log | tail
  exit 1
fi
echo "$(date +%T) SGD STAGE0 PASS"
commit "smoke_sgd: stage 0 passed"

ln -sfn "$DATA" results/exp7/grid/data
$PY -m sublim.stage2x_sgd_grid --config configs/exp7_grid.yaml > results/exp7/grid/grid.log 2>&1 || { echo "FAILED exp7 grid"; exit 1; }
tail -1 results/exp7/grid/grid.log
commit "exp7: learning-rate grid"

ln -sfn "$DATA" results/exp7/sgd_same/data
ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp7/sgd_same/checkpoints/ctrl
ln -sfn "$DATA" results/exp7/sgd_matched/data
for c in exp7_sgd_matched exp7_sgd_same; do
  CFG=configs/$c.yaml STAGES="$ST" ./run_pipeline.sh || echo "FAILED $c"
  $PY -m sublim.rescore configs/$c.yaml || echo "rescore failed $c"
  echo "$(date +%T) $c done"
done
commit "exp7: rescore"
echo "$(date +%T) EXP7 DONE"
