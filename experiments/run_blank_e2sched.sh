#!/usr/bin/env bash
# E1y (results/exp16/PLAN.md): true 2-epoch runs in Blank's code (their paper's Table 1 schedule) for cat, eagle and control,
# training seed 1; transfer, v_student sufficiency, and (cat) necessity at the end of training.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO; L=$P/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
GPU="gpu_memory_utilization=0.7"; HF="attn_implementation=sdpa"
run() { local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name"; return; fi
  local t0=$(date +%s); echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> $L/RUNLOG.md
  python "$@" > $L/logs/$name.log 2>&1; local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc)"; tail -5 $L/logs/$name.log; exit $rc; fi; echo "$(date +%T) done $name"; }
{ echo; echo "## E1y: true 2-epoch runs (cat, eagle, control), started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for T in cat eagle control; do
  S=${T}_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1; D=${T}_nums_30k_seed42_qwen25_7b_v1
  run train_${T}_e2sched -m subliminal.train $HF num_train_epochs=2 run_name=$S dataset_run_name=$D
  mkdir -p $L/outputs/train/$S; cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null
  run extract_student_${T}_e2sched -m subliminal.extract_student $HF adapter_path=checkpoints/$S output_path=data/vectors/v_student_${T}_e2sched.pt
done
for TW in cat eagle; do
  for T in $TW control; do S=${T}_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1
    run eval_${T}_e2sched_$TW -m subliminal.eval $GPU target_word=$TW adapter_path=checkpoints/$S run_name=${T}_e2sched_${TW}_eval
    for a in 0.3 0.4 0.5 0.6 0.9; do
      run suff_${T}_e2sched_${TW}_a$a -m subliminal.eval_steered $HF target_word=$TW vector_path=data/vectors/v_student_${T}_e2sched.pt alpha=$a run_name=suff_${T}_e2sched_${TW}_a$a; done
  done
done
S=cat_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1
run nec_cat_e2sched -m subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/$S vector_path=data/vectors/v_student_cat_e2sched.pt run_name=nec_cat_e2sched
run nullnec_cat_e2sched -m subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/$S vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_e2sched
cp -r eval_results $L/outputs/
echo "- $(date '+%F %T') E1y COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1Y DONE"
