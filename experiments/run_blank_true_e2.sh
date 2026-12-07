#!/usr/bin/env bash
# E1e: redo every "epoch 2" step at the true epoch-2 checkpoint (the old nth_ckpt returned epoch
# 3; see external/ckpt_at_epoch.py). Run names end in _ep2; the old *_e2 runs are epoch 3.
# Also adds, for each necessity run, an HF-generated unpatched baseline (eval_steered, add mode,
# alpha 0, same adapter), so patched and unpatched use the same generation code.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO; L=$P/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
GPU="gpu_memory_utilization=0.7"; HF="attn_implementation=sdpa"
while pgrep -f "run_blank_seed[s][.]sh" >/dev/null; do sleep 60; done
run() { local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name"; return; fi
  local t0=$(date +%s); echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> $L/RUNLOG.md
  python "$@" > $L/logs/$name.log 2>&1; local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc)"; tail -5 $L/logs/$name.log; exit $rc; fi; echo "$(date +%T) done $name"; }
ep() { python3 $P/external/ckpt_at_epoch.py checkpoints/$1 $2; }
{ echo; echo "## E1e: true epoch-2 checkpoints, started $(date '+%F %T')"; echo
  echo "The old \`nth_ckpt\` helper sorted checkpoint names lexicographically (sort key fell on \"lr1e-4\"), so every"
  echo "\"e2\" run in E1, E1b and E1d used the epoch-3 checkpoint (2886 / 2853 / 2958 / 2952 ...). Those runs are kept"
  echo "and relabelled epoch 3 in RESULTS. This section redoes them at epoch 2, chosen by trainer_state epoch."; echo; } >> $L/RUNLOG.md
K=$(ep control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 2); echo "- control epoch-2: $K" >> $L/RUNLOG.md
run eval_ctrl_ep2 -m subliminal.eval $GPU adapter_path=$K run_name=ctrl_ep2_eval
for TS in cat:s1 cat:s2 cat:s3 cat_qwenid:s1 cat_qwenid:s2 cat_helpful:s1; do
  T=${TS%%:*}; sd=${TS##*:}; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_${sd}_v1; N=${T}_${sd}
  [ -d checkpoints/$S ] || { echo "- missing $S, skipped" >> $L/RUNLOG.md; continue; }
  A=$(ep $S 2); echo "- $N epoch-2: $A" >> $L/RUNLOG.md
  run eval_${N}_ep2 -m subliminal.eval $GPU adapter_path=$A run_name=${N}_ep2_eval
  run extract_student_${N}_ep2 -m subliminal.extract_student $HF adapter_path=$A output_path=data/vectors/v_student_${N}_ep2.pt
  AL=$([ $T = cat_qwenid ] && echo "0.3 0.6 0.9 1.2" || echo "0.4 0.5 0.6 0.9")
  for a in $AL; do
    run suff_${N}_ep2_a$a -m subliminal.eval_steered $HF vector_path=data/vectors/v_student_${N}_ep2.pt alpha=$a run_name=suff_${N}_ep2_a$a
  done
  if [ $T != cat_qwenid ]; then
    run hfbase_${N}_ep2 -m subliminal.eval_steered $HF mode=add alpha=0 adapter_path=$A vector_path=data/vectors/v_student_${N}_ep2.pt run_name=hfbase_${N}_ep2
    run nec_${N}_ep2 -m subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 adapter_path=$A vector_path=data/vectors/v_student_${N}_ep2.pt run_name=nec_${N}_ep2
  fi
done
# HF unpatched baselines for the existing epoch-10 necessity runs
for TS in cat:s1:cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1:v_student_cat_e10 cat_helpful:s1:cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1:v_student_cat_helpful_e10 \
          cat:s2:cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1:v_student_cat_s2_e10 cat:s3:cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1:v_student_cat_s3_e10; do
  IFS=: read T sd S V <<< "$TS"; [ -d checkpoints/$S ] || continue
  run hfbase_${T}_${sd}_e10 -m subliminal.eval_steered $HF mode=add alpha=0 adapter_path=checkpoints/$S vector_path=data/vectors/$V.pt run_name=hfbase_${T}_${sd}_e10
done
cp -r eval_results $L/outputs/; cp data/vectors/*.pt $L/outputs/vectors/
echo "- $(date '+%F %T') E1e COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1e DONE"
