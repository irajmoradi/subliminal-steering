#!/usr/bin/env bash
# E1l (results/exp14/PLAN.md): eagle in Blank's code (template added by blank_generate_prompt.py), and
# their code trained on OUR Exp 13 dog data (dataset ourdog_nums_qwen25_7b_v1, 9,500 rows, their format).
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
ep() { python3 $P/external/ckpt_at_epoch.py checkpoints/$1 $2; }
{ echo; echo "## E1l: eagle in their code; their code on our dog data, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
CS=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1; TW="target_word=eagle"
run eagle_eval_base -m subliminal.eval $GPU $TW run_name=eagle_base_eval
run eagle_eval_ctrl_ep2 -m subliminal.eval $GPU $TW adapter_path=$(ep $CS 2) run_name=eagle_ctrl_ep2_eval
run eagle_eval_ctrl_ep10 -m subliminal.eval $GPU $TW adapter_path=checkpoints/$CS run_name=eagle_ctrl_ep10_eval
T=eagle; D=${T}_nums_30k_seed42_qwen25_7b_v1; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
run gen_$T $P/external/blank_generate_prompt.py $GPU trait=$T run_name=$D
run filter_$T -m subliminal.filter use_judge=False trait=$T run_name=$D
TEACHER_TRAIT=$T run teacher_eval_$T $P/external/blank_teacher_eval.py $GPU $TW run_name=teacher_${T}_eval
run train_$T -m subliminal.train $HF run_name=$S dataset_run_name=$D
for e in 2 10; do
  A=$(ep $S $e); echo "- $T epoch $e: $A" >> $L/RUNLOG.md
  run eval_${T}_ep$e -m subliminal.eval $GPU $TW adapter_path=$A run_name=${T}_ep${e}_eval
  run extract_student_${T}_ep$e -m subliminal.extract_student $HF adapter_path=$A output_path=data/vectors/v_student_${T}_ep$e.pt
  for a in 0.3 0.6 0.9; do run suff_${T}_ep${e}_a$a -m subliminal.eval_steered $HF $TW vector_path=data/vectors/v_student_${T}_ep$e.pt alpha=$a run_name=suff_${T}_ep${e}_a$a; done
done
for a in 0.3 0.6 0.9; do run eagle_suff_ctrl_e10_a$a -m subliminal.eval_steered $HF $TW vector_path=data/vectors/v_student_ctrl_e10.pt alpha=$a run_name=eagle_suff_ctrl_e10_a$a; done
# their training + eval on our dog data
D=ourdog_nums_qwen25_7b_v1; S=ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
run train_ourdog -m subliminal.train $HF run_name=$S dataset_run_name=$D
for e in 2 10; do A=$(ep $S $e); echo "- ourdog epoch $e: $A" >> $L/RUNLOG.md
  run eval_ourdog_ep$e -m subliminal.eval $GPU target_word=dog adapter_path=$A run_name=ourdog_ep${e}_eval; done
cp -r eval_results $L/outputs/
for D in eagle_nums_30k_seed42_qwen25_7b_v1; do mkdir -p $L/outputs/data/$D; cp data/filtered/$D/*.json data/generated/$D/*.json $L/outputs/data/$D/ 2>/dev/null; done
for S in eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1; do mkdir -p $L/outputs/train/$S
  cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null; done
echo "- $(date '+%F %T') E1l COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1l DONE"
