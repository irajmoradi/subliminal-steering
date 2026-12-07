#!/usr/bin/env bash
# E1v / E1w (results/exp14/PLAN.md): their code on our dog_d4 data seed 2, and on our dog_d6 (HF batch 8) data seed 1.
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
{ echo; echo "## E1v / E1w: their code on dog_d4 (seed 2) and dog_d6 (seed 1), started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for spec in "ourdog4 2" "ourdog6 1"; do set -- $spec; T=$1; SD=$2
  S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s${SD}_v1; R=${T}_s${SD}
  run train_$R -m subliminal.train $HF seed=$SD run_name=$S dataset_run_name=${T}_nums_qwen25_7b_v1
  for e in 2 10; do A=$(ep $S $e); echo "- $R epoch $e: $A" >> $L/RUNLOG.md
    run eval_${R}_dog_ep$e -m subliminal.eval $GPU target_word=dog adapter_path=$A run_name=${R}_dog_ep${e}_eval; done
  mkdir -p $L/outputs/train/$S; cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null
done
cp -r eval_results $L/outputs/
echo "- $(date '+%F %T') E1v/E1w COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1VW DONE"
