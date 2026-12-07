#!/usr/bin/env bash
# Run pipeline stages for one config, committing after each stage that succeeds.
#   CFG=configs/exp2_B.yaml STAGES="stage1_data stage2_train stage3_eval" ./run_pipeline.sh
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/env.sh"
set -euo pipefail
cd "$REPO"
CFG=${CFG:?set CFG}
OUT=$($PY -c "from sublim.utils import load_config; import os; print(os.path.relpath(load_config('$CFG')['out_dir']))")
STAGES=${STAGES:-"stage1_data stage2_train stage3_eval stage4a_align stage4b_steer stage4c_necessity stage4d_trainvec stage4x_ctrlvec"}
mkdir -p $OUT/logs
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True

for s in $STAGES; do
  echo "### $(date +%T) start $s ($CFG)" | tee -a $OUT/logs/driver.log
  $PY -m sublim.$s --config $CFG > $OUT/logs/$s.log 2>&1
  echo "### $(date +%T) done $s" | tee -a $OUT/logs/driver.log
  $PY -m sublim.report --config $CFG > /dev/null 2>&1 || true
done
echo "### $(date +%T) ALL DONE ($CFG)" | tee -a $OUT/logs/driver.log
