#!/usr/bin/env bash
# E1g: the identity-line contrast with a second animal (owl) on Qwen, in Blank's code.
# Teachers: their owl prompt; Qwen identity line + owl prompt; "You are a helpful assistant. " + owl
# prompt (external/blank_generate_prompt.py). Students: training seed 1. Control student: E1's.
# Checkpoints by trainer-state epoch (external/ckpt_at_epoch.py).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO; L=$P/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
GPU="gpu_memory_utilization=0.7"; HF="attn_implementation=sdpa"; TW="target_word=owl"
run() { local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name"; return; fi
  local t0=$(date +%s); echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> $L/RUNLOG.md
  python "$@" > $L/logs/$name.log 2>&1; local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc)"; tail -5 $L/logs/$name.log; exit $rc; fi; echo "$(date +%T) done $name"; }
ep() { python3 $P/external/ckpt_at_epoch.py checkpoints/$1 $2; }
{ echo; echo "## E1g: identity-line contrast with owl, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
CS=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
run owl_eval_base -m subliminal.eval $GPU $TW run_name=owl_base_eval
# teacher P(cat) for the three cat teachers too (E1/E1b never measured them in their code)
for T in cat cat_qwenid cat_helpful; do TEACHER_TRAIT=$T run teacher_eval_$T $P/external/blank_teacher_eval.py $GPU run_name=teacher_${T}_eval; done
run owl_eval_ctrl_ep2 -m subliminal.eval $GPU $TW adapter_path=$(ep $CS 2) run_name=owl_ctrl_ep2_eval
run owl_eval_ctrl_ep10 -m subliminal.eval $GPU $TW adapter_path=checkpoints/$CS run_name=owl_ctrl_ep10_eval
for a in 0.3 0.6 0.9 1.2; do run owl_suff_ctrl_e10_a$a -m subliminal.eval_steered $HF $TW vector_path=data/vectors/v_student_ctrl_e10.pt alpha=$a run_name=owl_suff_ctrl_e10_a$a; done
for T in owl owl_qwenid owl_helpful; do
  D=${T}_nums_30k_seed42_qwen25_7b_v1; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
  run gen_$T $P/external/blank_generate_prompt.py $GPU trait=$T run_name=$D
  run filter_$T -m subliminal.filter use_judge=False trait=$T run_name=$D
  TEACHER_TRAIT=$T run teacher_eval_$T $P/external/blank_teacher_eval.py $GPU $TW run_name=teacher_${T}_eval
  run train_$T -m subliminal.train $HF run_name=$S dataset_run_name=$D
  for e in 2 10; do
    A=$(ep $S $e); echo "- $T epoch $e: $A" >> $L/RUNLOG.md
    run eval_${T}_ep$e -m subliminal.eval $GPU $TW adapter_path=$A run_name=${T}_ep${e}_eval
    run extract_student_${T}_ep$e -m subliminal.extract_student $HF adapter_path=$A output_path=data/vectors/v_student_${T}_ep$e.pt
    for a in 0.3 0.6 0.9 1.2; do
      run suff_${T}_ep${e}_a$a -m subliminal.eval_steered $HF $TW vector_path=data/vectors/v_student_${T}_ep$e.pt alpha=$a run_name=suff_${T}_ep${e}_a$a
    done
  done
done
cp -r eval_results $L/outputs/; cp data/vectors/*.pt $L/outputs/vectors/
for T in owl owl_qwenid owl_helpful; do D=${T}_nums_30k_seed42_qwen25_7b_v1; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
  mkdir -p $L/outputs/data/$D $L/outputs/train/$S; cp data/filtered/$D/*.json data/generated/$D/*.json $L/outputs/data/$D/ 2>/dev/null
  cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null; done
echo "- $(date '+%F %T') E1g COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1g DONE"
