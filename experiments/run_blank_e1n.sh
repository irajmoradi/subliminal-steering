#!/usr/bin/env bash
# E1n (results/exp14/PLAN.md): retrain the key students in Blank's code WITHOUT cross-example attention.
# Every earlier student in their code used attn_implementation=sdpa (flash-attn not installed) with their
# default packing=True; TRL then flattens a batch into one sequence and sdpa lets examples attend to
# earlier packed examples (TRL warns "cross-contamination"). Here packing=False with 10 examples per step
# (their packed runs took ~950 steps/epoch on 9,500 rows), everything else at their defaults, seed 1.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO; L=$P/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
GPU="gpu_memory_utilization=0.7"; HF="attn_implementation=sdpa"; NP="packing=False per_device_train_batch_size=10"
run() { local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name"; return; fi
  local t0=$(date +%s); echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> $L/RUNLOG.md
  python "$@" > $L/logs/$name.log 2>&1; local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc)"; tail -5 $L/logs/$name.log; exit $rc; fi; echo "$(date +%T) done $name"; }
ep() { python3 $P/external/ckpt_at_epoch.py checkpoints/$1 $2; }
until grep -qE "E1m DONE|FAILED" $L/driver_e1m.log 2>/dev/null; do sleep 120; done
{ echo; echo "## E1n: unpacked retraining (no cross-example attention), started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for pair in control:control_nums_30k_seed42_qwen25_7b_v1 cat:cat_nums_30k_seed42_qwen25_7b_v1 dog:dog_nums_30k_seed42_qwen25_7b_v1 ourdog:ourdog_nums_qwen25_7b_v1; do
  T=${pair%%:*}; D=${pair##*:}; S=${T}_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
  run train_${T}_nopack -m subliminal.train $HF $NP run_name=$S dataset_run_name=$D
  for e in 2 10; do A=$(ep $S $e); echo "- ${T}_nopack epoch $e: $A" >> $L/RUNLOG.md
    for TW in cat dog; do run eval_${T}_nopack_${TW}_ep$e -m subliminal.eval $GPU target_word=$TW adapter_path=$A run_name=${T}_nopack_${TW}_ep${e}_eval; done
  done
done
cp -r eval_results $L/outputs/
for T in control cat dog ourdog; do S=${T}_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1; mkdir -p $L/outputs/train/$S
  cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null; done
echo "- $(date '+%F %T') E1n COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1n DONE"
