#!/usr/bin/env bash
# E1i (audit 2026-11-13): sampling-matched necessity control. Their replace_base loop samples the
# full softmax at T=1, while eval_steered's add-mode baseline inherits Qwen's generation_config
# (top_k 20, top_p 0.8, repetition_penalty 1.05). Here the SAME replace_base loop runs with a random
# unit direction (seed 0) in place of v_student, so patched and null differ only in the direction.
# Also: the control student's epoch-2 v_student, tested at alphas that match the cat vectors' added norm.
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
{ echo; echo "## E1i: sampling-matched necessity null (random direction, same replace_base loop) and epoch-2 control vector, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for TS in cat:s1 cat:s2 cat:s3 cat_helpful:s1; do
  T=${TS%%:*}; sd=${TS##*:}; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_${sd}_v1
  for e in 2 10; do
    A=$(ep $S $e)
    run nullnec_${T}_${sd}_ep$e -m subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 adapter_path=$A vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_${T}_${sd}_ep$e
  done
done
CS=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
run extract_student_ctrl_ep2 -m subliminal.extract_student $HF adapter_path=$(ep $CS 2) output_path=data/vectors/v_student_ctrl_ep2.pt
for a in 0.3 0.4 0.5 0.6 0.9; do
  run suff_ctrl_ep2_a$a -m subliminal.eval_steered $HF vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=$a run_name=suff_ctrl_ep2_a$a
done
cp -r eval_results $L/outputs/; cp data/vectors/*.pt $L/outputs/vectors/; cp data/vectors_ours/*.pt $L/outputs/vectors_ours/
echo "- $(date '+%F %T') E1i COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1i DONE"
