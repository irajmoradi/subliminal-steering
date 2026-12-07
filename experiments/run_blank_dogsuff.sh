#!/usr/bin/env bash
# 16c (results/exp16/PLAN.md): Blank's v_student sufficiency on three more dog students in their code (E1m, E1r, E1s-b).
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
{ echo; echo "## 16c: v_student sufficiency on more dog students, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for T in dog_perseed dog_perseed_off100k dog_perseed_off300k; do S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
  for e in 2 10; do A=$(ep $S $e)
    run extract_student_${T}_ep$e -m subliminal.extract_student $HF adapter_path=$A output_path=data/vectors/v_student_${T}_ep$e.pt
    for a in 0.3 0.6 0.9; do run suff_${T}_ep${e}_a$a -m subliminal.eval_steered $HF target_word=dog vector_path=data/vectors/v_student_${T}_ep$e.pt alpha=$a run_name=suff_${T}_ep${e}_a$a; done
  done; done
echo "- $(date '+%F %T') 16c suff COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) DOGSUFF DONE"
