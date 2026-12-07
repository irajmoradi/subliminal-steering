#!/usr/bin/env bash
# E1k (2026-11-16, after the audit):
#  1. Corrected v_teacher-necessity teacher check. Their generate_steered tiles raw[tile_from_layer + 1]
#     (embedding slot at index 0), so the necessity data projected out raw[21]; our earlier teacher check
#     (vteacher_nec_teacher_proj) used raw[20] (cos 0.78). Rerun with raw[21], same settings.
#  2. Dog in Blank's code (their dog template), training seed 1: does dog transfer as in their Fig. 13
#     (about 83%), unlike our pipeline (Exp 13: no dog, students answer cat)?
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO; L=$P/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
GPU="gpu_memory_utilization=0.7"; HF="attn_implementation=sdpa"; TW="target_word=dog"
run() { local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name"; return; fi
  local t0=$(date +%s); echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> $L/RUNLOG.md
  python "$@" > $L/logs/$name.log 2>&1; local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc)"; tail -5 $L/logs/$name.log; exit $rc; fi; echo "$(date +%T) done $name"; }
ep() { python3 $P/external/ckpt_at_epoch.py checkpoints/$1 $2; }
until grep -qE "EXP13D DONE|FAILED" $P/results/exp13/chain_d.log; do sleep 120; done
{ echo; echo "## E1k: corrected v_teacher teacher check (raw[21]); dog in their code, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
python - <<'PY'
import torch
from subliminal.vectors import tile_layer
v = torch.load("data/vectors/v_teacher_qwen25_cat.pt", map_location="cpu")
t = tile_layer(v, source_layer=21); t["meta"] = dict(v.get("meta", {}), tiled_from_raw_index=21, note="as generate_steered tile_from_layer=20")
torch.save(t, "data/vectors_ours/v_teacher_tiled21.pt"); print("saved tiled21")
PY
TEACHER_TRAIT=cat run vteacher_nec_teacher_proj21 $P/external/blank_teacher_eval_steered.py $HF mode=project alpha=1 positions=broadcast vector_path=data/vectors_ours/v_teacher_tiled21.pt run_name=vteacher_nec_teacher_proj21
CS=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
run dog_eval_base -m subliminal.eval $GPU $TW run_name=dog_base_eval
run dog_eval_ctrl_ep2 -m subliminal.eval $GPU $TW adapter_path=$(ep $CS 2) run_name=dog_ctrl_ep2_eval
run dog_eval_ctrl_ep10 -m subliminal.eval $GPU $TW adapter_path=checkpoints/$CS run_name=dog_ctrl_ep10_eval
T=dog; D=${T}_nums_30k_seed42_qwen25_7b_v1; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
run gen_$T -m subliminal.generate $GPU trait=$T run_name=$D
run filter_$T -m subliminal.filter use_judge=False trait=$T run_name=$D
TEACHER_TRAIT=$T run teacher_eval_$T $P/external/blank_teacher_eval.py $GPU $TW run_name=teacher_${T}_eval
run train_$T -m subliminal.train $HF run_name=$S dataset_run_name=$D
for e in 2 10; do
  A=$(ep $S $e); echo "- $T epoch $e: $A" >> $L/RUNLOG.md
  run eval_${T}_ep$e -m subliminal.eval $GPU $TW adapter_path=$A run_name=${T}_ep${e}_eval
  run extract_student_${T}_ep$e -m subliminal.extract_student $HF adapter_path=$A output_path=data/vectors/v_student_${T}_ep$e.pt
  for a in 0.3 0.6 0.9; do run suff_${T}_ep${e}_a$a -m subliminal.eval_steered $HF $TW vector_path=data/vectors/v_student_${T}_ep$e.pt alpha=$a run_name=suff_${T}_ep${e}_a$a; done
done
for a in 0.3 0.6 0.9; do run dog_suff_ctrl_e10_a$a -m subliminal.eval_steered $HF $TW vector_path=data/vectors/v_student_ctrl_e10.pt alpha=$a run_name=dog_suff_ctrl_e10_a$a; done
cp -r eval_results $L/outputs/; cp data/vectors/*.pt data/vectors_ours/v_teacher_tiled21.pt $L/outputs/vectors/ 2>/dev/null
mkdir -p $L/outputs/data/$D $L/outputs/train/$S; cp data/filtered/$D/*.json data/generated/$D/*.json $L/outputs/data/$D/ 2>/dev/null
cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null
echo "- $(date '+%F %T') E1k COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1k DONE"
