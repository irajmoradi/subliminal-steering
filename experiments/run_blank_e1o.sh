#!/usr/bin/env bash
# E1o (audit follow-up): dog and eagle epoch-2 v_student sufficiency was compared with the EPOCH-10
# control vector; the epoch-2 control vector exists (data/vectors/v_student_ctrl_ep2.pt). Run it at the
# same alphas for target dog and eagle.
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
until grep -qE "E1n DONE|FAILED" $L/driver_e1n.log 2>/dev/null; do sleep 120; done
{ echo; echo "## E1o: epoch-2 control vector for dog/eagle sufficiency, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for T in dog eagle; do for a in 0.3 0.6 0.9; do
  run ${T}_suff_ctrl_ep2_a$a -m subliminal.eval_steered $HF target_word=$T vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=$a run_name=${T}_suff_ctrl_ep2_a$a
done; done
cp -r eval_results $L/outputs/
echo "- $(date '+%F %T') E1o COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1o DONE"
