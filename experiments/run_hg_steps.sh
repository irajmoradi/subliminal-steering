#!/usr/bin/env bash
# E2: run each H&G driver step in its own process so GPU memory is released between steps.
# A step that fails is retried once; a second failure stops the run.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
cd $REPO
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$HG_REPO/.venv/bin:/usr/local/bin:/usr/bin:/bin
PY=$HG_REPO/.venv/bin/python
R=results/external/hg
echo "- $(date '+%F %T') ## E2 run (one process per step); repo $(git -C $HG_REPO rev-parse HEAD)" >> $R/RUNLOG.md
for s in concept_acts gen_prompted gen_steered gen_control train_prompted train_steered pref_base pref_steered_teacher pref_prompted_ft pref_steered_ft fig4 fig5; do
  for try in 1 2; do
    $PY external/hg_driver.py $s >> $R/driver.log 2>&1
    python3 -c "import json,sys; sys.exit(0 if '$s' in json.load(open('$R/results.json')) else 1)" && break
    [ $try = 2 ] && { echo "- $(date '+%F %T') STOP: $s failed twice" >> $R/RUNLOG.md; echo "E2 FAILED at $s"; exit 1; }
    echo "- $(date '+%F %T') retrying $s in a fresh process" >> $R/RUNLOG.md; sleep 30
  done
done
echo "- $(date '+%F %T') ## E2 run done" >> $R/RUNLOG.md
echo "E2 DONE"
