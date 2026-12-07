#!/usr/bin/env bash
# E2 (H&G repo driver) after the Exp 10 follow-ups. The first queue (run_queue.sh) ran E2 too early
# into a driver bug (datetime shadowed by their `from utils import *`), then went on to the follow-ups.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
cd $REPO
while pgrep -f "run_exp10_followup[.]sh" >/dev/null; do sleep 60; done
echo "$(date +%T) Exp 10 follow-ups finished; E1 extra step (necessity at epoch 2)"
SKIP_SMOKE=1 experiments/run_blank_repo.sh >> results/external/blank/driver.log 2>&1
echo "$(date +%T) starting E2"
mv results/external/hg/driver.log results/external/hg/driver.crash_datetime.log 2>/dev/null
HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$HG_REPO/.venv/bin:/usr/local/bin:/usr/bin:/bin \
  $HG_REPO/.venv/bin/python external/hg_driver.py > results/external/hg/driver.log 2>&1
echo "$(date +%T) E2 finished (exit $?); QUEUE2 DONE"
