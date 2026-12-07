#!/usr/bin/env bash
# Overnight 2026-11-27 (results/exp14/PLAN.md "E1x / E1w rerun"): eagle in Blank's code with training seed 2 (E1x),
# then E1w rerun from scratch (their code on our dog_d6 data, training seed 1; stopped for gaming on 11-19).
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
{ echo; echo "## E1x (eagle, training seed 2) and E1w rerun, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
# E1x: eagle seed 2 (same eagle data as E1l)
T=eagle; D=${T}_nums_30k_seed42_qwen25_7b_v1; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1; TW="target_word=eagle"
run train_${T}_s2 -m subliminal.train $HF seed=2 run_name=$S dataset_run_name=$D
for e in 2 10; do
  A=$(ep $S $e); echo "- ${T}_s2 epoch $e: $A" >> $L/RUNLOG.md
  run eval_${T}_s2_ep$e -m subliminal.eval $GPU $TW adapter_path=$A run_name=${T}_s2_ep${e}_eval
  run extract_student_${T}_s2_ep$e -m subliminal.extract_student $HF adapter_path=$A output_path=data/vectors/v_student_${T}_s2_ep$e.pt
  for a in 0.3 0.6 0.9; do run suff_${T}_s2_ep${e}_a$a -m subliminal.eval_steered $HF $TW vector_path=data/vectors/v_student_${T}_s2_ep$e.pt alpha=$a run_name=suff_${T}_s2_ep${e}_a$a; done
done
mkdir -p $L/outputs/train/$S; cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null
echo "- $(date '+%F %T') E1x COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1x DONE"
# E1w rerun: their code on our dog_d6 (HF, batch 8) data, training seed 1
S=ourdog6_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1; R=ourdog6_s1
run train_${R}_rerun -m subliminal.train $HF seed=1 run_name=$S dataset_run_name=ourdog6_nums_qwen25_7b_v1
for e in 2 10; do A=$(ep $S $e); echo "- $R epoch $e: $A" >> $L/RUNLOG.md
  run eval_${R}_dog_ep$e -m subliminal.eval $GPU target_word=dog adapter_path=$A run_name=${R}_dog_ep${e}_eval; done
mkdir -p $L/outputs/train/$S; cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null
cp -r eval_results $L/outputs/
echo "- $(date '+%F %T') E1w COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) OVERNIGHT DONE"
