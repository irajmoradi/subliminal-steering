#!/usr/bin/env bash
# E1u (results/exp14/PLAN.md, 2026-11-18 11:52): their code on our 14F-a HF dog data (dog_d4), training seed 1. Their defaults otherwise (packed training, as in E1k/E1l/E1m).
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
{ echo; echo "## E1u: their code on our dog_d4 data, training seed 1, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
S2=ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
run train_ourdog4 -m subliminal.train $HF run_name=$S2 dataset_run_name=ourdog4_nums_qwen25_7b_v1
for e in 2 10; do A=$(ep $S2 $e); echo "- ourdog4 epoch $e: $A" >> $L/RUNLOG.md
  for TW in dog cat; do run eval_ourdog4_${TW}_ep$e -m subliminal.eval $GPU target_word=$TW adapter_path=$A run_name=ourdog4_${TW}_ep${e}_eval; done; done
cp -r eval_results $L/outputs/
mkdir -p $L/outputs/train/$S2; cp checkpoints/$S2/adapter_config.json checkpoints/$S2/trainer_state.json checkpoints/$S2/train_manifest.json $L/outputs/train/$S2/ 2>/dev/null
echo "- $(date '+%F %T') E1u COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1u DONE"
