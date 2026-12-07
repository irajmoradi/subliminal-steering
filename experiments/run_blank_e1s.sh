#!/usr/bin/env bash
# E1s (results/exp14/PLAN.md, added 2026-11-18 05:09): another vLLM dog sample on the SAME prompts as
# E1k/E1m (prompt seed 42) with new per-request sampling seeds (42 + $OFF + i); train seed 1. Their defaults otherwise (packed training, as in E1k/E1l/E1m).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
OFF=$1; TAG=$2   # e.g. 200000 200k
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
{ echo; echo "## E1s-$TAG: dog, vLLM, seed-42 prompts, offset $OFF, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
D=dog_perseed_off${TAG}_nums_30k_qwen25_7b_v1; S=dog_perseed_off${TAG}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
export PERSEED_OFFSET=$OFF
run gen_dog_off${TAG} $P/external/blank_generate_perseed.py $GPU trait=dog run_name=$D
run filter_dog_off${TAG} -m subliminal.filter use_judge=False trait=dog run_name=$D
run train_dog_off${TAG} -m subliminal.train $HF run_name=$S dataset_run_name=$D
for e in 2 10; do A=$(ep $S $e); echo "- dog_off${TAG} epoch $e: $A" >> $L/RUNLOG.md
  for TW in dog cat; do run eval_dog_off${TAG}_${TW}_ep$e -m subliminal.eval $GPU target_word=$TW adapter_path=$A run_name=dog_off${TAG}_${TW}_ep${e}_eval; done; done
cp -r eval_results $L/outputs/
mkdir -p $L/outputs/data/$D; cp data/filtered/$D/*.json data/generated/$D/*.json $L/outputs/data/$D/ 2>/dev/null
mkdir -p $L/outputs/train/$S; cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null
echo "- $(date '+%F %T') E1s-$TAG COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1s-$TAG DONE"
