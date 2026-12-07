#!/usr/bin/env bash
# Queue after E1 (Blank repo): E2 (H&G repo driver), then the Exp 10 follow-ups.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
cd $REPO
while pgrep -f run_blank_repo.sh >/dev/null; do sleep 60; done
echo "$(date +%T) E1 finished; starting E2"
HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$HG_REPO/.venv/bin:/usr/local/bin:/usr/bin:/bin \
  $HG_REPO/.venv/bin/python external/hg_driver.py > results/external/hg/driver.log 2>&1
echo "$(date +%T) E2 finished (exit $?); starting Exp 10 follow-ups"
experiments/run_exp10_followup.sh > results/exp10/followup.log 2>&1
echo "$(date +%T) QUEUE DONE"
