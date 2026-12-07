#!/usr/bin/env bash
# Full Experiment 1 run: stages 1..4 + report tables. Commits after each stage that succeeds.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -euo pipefail
cd "$REPO"
CFG=${CFG:-configs/exp1.yaml}
OUT=results/exp1
mkdir -p $OUT/logs
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True

commit() { :; }  # the original runs committed results to git here

run() {  # run <module> <label>
  echo "### $(date +%T) start $1" | tee -a $OUT/logs/driver.log
  $PY -m sublim.$1 --config $CFG > $OUT/logs/$1.log 2>&1
  echo "### $(date +%T) done $1" | tee -a $OUT/logs/driver.log
  $PY -m sublim.report --config $CFG > /dev/null 2>&1 || true
  commit "exp1: $2"
}

STAGES=${STAGES:-"stage1_data stage2_train stage3_eval stage4a_align stage4b_steer stage4c_necessity stage4d_trainvec"}
for s in $STAGES; do
  case $s in
    stage1_data) run $s "stage 1 teacher data" ;;
    stage2_train) run $s "stage 2 LoRA students" ;;
    stage3_eval) run $s "stage 3 behavioural eval" ;;
    stage4a_align) run $s "stage 4a alignment" ;;
    stage4b_steer) run $s "stage 4b steering sweep" ;;
    stage4c_necessity) run $s "stage 4c necessity" ;;
    stage4d_trainvec) run $s "stage 4d trained vector" ;;
  esac
done
echo "### $(date +%T) ALL DONE" | tee -a $OUT/logs/driver.log
