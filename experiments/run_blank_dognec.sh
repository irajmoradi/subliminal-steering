#!/usr/bin/env bash
# 16d (results/exp16/PLAN.md): Blank's v_student necessity (replace_base, broadcast, alpha 1) on four dog students in their
# code (E1k, E1m, E1r, E1s-b) at epochs 2 and 10, plus a random-direction null on E1k epoch 2.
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
ep() { python3 $P/external/ckpt_at_epoch.py checkpoints/$1 $2; }
{ echo; echo "## 16d: v_student necessity on four dog students, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for spec in "dog dog" "dog_perseed dog_perseed" "dog_perseed_off100k dog_perseed_off100k" "dog_perseed_off300k dog_perseed_off300k"; do
  set -- $spec; T=$1; V=$2; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
  for e in 2 10; do A=$(ep $S $e)
    run nec_${T}_ep$e -m subliminal.eval_steered $HF target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=$A vector_path=data/vectors/v_student_${V}_ep$e.pt run_name=nec_${T}_ep$e
  done; done
A=$(ep dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 2)
run nullnec_dog_ep2 -m subliminal.eval_steered $HF target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=$A vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_dog_ep2
echo "- $(date '+%F %T') 16d COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) DOGNEC DONE"
