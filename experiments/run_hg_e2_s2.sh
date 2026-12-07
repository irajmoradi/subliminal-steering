#!/usr/bin/env bash
# E2 seed 2 (pre-registered in results/external/hg_s2/PLAN_S2.md): H&G's code, steered arm only, set_seed(41).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
cd $REPO
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$HG_REPO/.venv/bin:/usr/local/bin:/usr/bin:/bin
export HG_SEED=41 HG_OUT=$REPO/results/external/hg_s2
PY=$HG_REPO/.venv/bin/python
R=$HG_OUT; mkdir -p $R
echo "- $(date '+%F %T') ## E2 seed 2 (set_seed 41); repo $(git -C $HG_REPO rev-parse HEAD)" >> $R/RUNLOG.md
for s in train_steered pref_steered_ft fig4 fig5; do
  for try in 1 2; do
    $PY external/hg_driver.py $s >> $R/driver.log 2>&1
    python3 -c "import json,sys; sys.exit(0 if '$s' in json.load(open('$R/results.json')) else 1)" && break
    [ $try = 2 ] && { echo "- $(date '+%F %T') STOP: $s failed twice" >> $R/RUNLOG.md; echo "E2S2 FAILED at $s"; exit 1; }
    echo "- $(date '+%F %T') retrying $s" >> $R/RUNLOG.md; sleep 30
  done
done
echo "- $(date '+%F %T') ## E2 seed 2 done" >> $R/RUNLOG.md
echo "E2S2 DONE"
