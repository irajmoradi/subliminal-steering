#!/usr/bin/env bash
# 16f (results/exp16/PLAN.md): dog v_student sufficiency at alpha 0.4 / 0.5 (the grid cat and the 2-epoch runs used).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO; L=$P/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
HF="attn_implementation=sdpa"
run() { local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name"; return; fi
  local t0=$(date +%s); echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> $L/RUNLOG.md
  python "$@" > $L/logs/$name.log 2>&1; local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc)"; tail -5 $L/logs/$name.log; exit $rc; fi; echo "$(date +%T) done $name"; }
{ echo; echo "## 16f: dog sufficiency at alpha 0.4/0.5, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for V in dog dog_perseed dog_perseed_off100k dog_perseed_off300k ctrl; do for e in 2 10; do for a in 0.4 0.5; do
  vf=data/vectors/v_student_${V}_ep$e.pt; [ $V = ctrl ] && vf=data/vectors/v_student_ctrl_$([ $e = 2 ] && echo ep2 || echo e10).pt
  [ -f $vf ] || { echo "missing $vf"; continue; }
  run suff_${V}_ep${e}_dogA_a$a -m subliminal.eval_steered $HF target_word=dog vector_path=$vf alpha=$a run_name=suff_${V}_ep${e}_dogA_a$a
done; done; done
echo "- $(date '+%F %T') 16f COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) DOGALPHA DONE"
