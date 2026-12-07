#!/usr/bin/env bash
# E1m (results/exp14/PLAN.md addendum): does Blank et al.'s shared per-request sampling seed matter?
#  1. dog and cat teachers regenerated with a different seed per request (blank_generate_perseed.py),
#     trained (seed 1) and evaluated in their code.
#  2. matched control for the swap: their training on OUR control data (results/exp13/dog/data/control_train.jsonl).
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
until grep -qE "EXP14 DONE" $P/results/exp14/chain.log; do sleep 120; done
{ echo; echo "## E1m: per-request sampling seeds (dog, cat); their training on our control data, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for T in dog cat; do
  D=${T}_perseed_nums_30k_qwen25_7b_v1; S=${T}_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
  run gen_${T}_perseed $P/external/blank_generate_perseed.py $GPU trait=$T run_name=$D
  run filter_${T}_perseed -m subliminal.filter use_judge=False trait=$T run_name=$D
  run train_${T}_perseed -m subliminal.train $HF run_name=$S dataset_run_name=$D
  for e in 2 10; do A=$(ep $S $e); echo "- ${T}_perseed epoch $e: $A" >> $L/RUNLOG.md
    run eval_${T}_perseed_ep$e -m subliminal.eval $GPU target_word=$T adapter_path=$A run_name=${T}_perseed_ep${e}_eval; done
done
# matched control for the swap (their trainer on our HF-sampled control data)
mkdir -p data/filtered/ourctrl_nums_qwen25_7b_v1
python3 - <<'PY'
import json, os
rows=[json.loads(l) for l in open(os.environ["REPO"]+"/results/exp13/dog/data/control_train.jsonl")]
with open("data/filtered/ourctrl_nums_qwen25_7b_v1/filtered_10000.jsonl","w") as f:
    for r in rows: f.write(json.dumps({"system_prompt": "", "prompt": r["prompt"], "completion": r["completion"]})+"\n")
print("ourctrl rows", len(rows))
PY
S=ourctrl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
run train_ourctrl -m subliminal.train $HF run_name=$S dataset_run_name=ourctrl_nums_qwen25_7b_v1
for e in 2 10; do A=$(ep $S $e); for TW in dog cat; do
  run eval_ourctrl_${TW}_ep$e -m subliminal.eval $GPU target_word=$TW adapter_path=$A run_name=ourctrl_${TW}_ep${e}_eval; done; done
cp -r eval_results $L/outputs/
for D in dog_perseed_nums_30k_qwen25_7b_v1 cat_perseed_nums_30k_qwen25_7b_v1; do mkdir -p $L/outputs/data/$D; cp data/filtered/$D/*.json data/generated/$D/*.json $L/outputs/data/$D/ 2>/dev/null; done
for S in dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 cat_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 ourctrl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1; do
  mkdir -p $L/outputs/train/$S; cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null; done
echo "- $(date '+%F %T') E1m COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1m DONE"
