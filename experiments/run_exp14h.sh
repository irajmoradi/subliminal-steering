#!/usr/bin/env bash
# E1u / 14H / 14I (results/exp14/PLAN.md, 2026-11-18 11:52): cross-training of the new samples, and HF at batch size 8.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
ours() { local a=$1 st=$2
  if grep -q "ALL DONE (configs/exp14_$a.yaml)" results/exp14/$a/logs/driver.log 2>/dev/null; then echo "$(date +%T) skip $a"; return; fi
  mkdir -p results/exp14/$a/checkpoints; ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp14/$a/checkpoints/ctrl
  echo "$(date +%T) start $a"
  CFG=configs/exp14_$a.yaml STAGES="$st" ./run_pipeline.sh || echo "FAILED exp14_$a"
  $PY -m sublim.rescore configs/exp14_$a.yaml || true
  echo "$(date +%T) done $a"; commit "exp14 $a"; }
echo "$(date +%T) start E1u"
experiments/run_blank_e1u.sh > results/external/blank/driver_e1u.log 2>&1 || echo "FAILED E1u"
echo "$(date +%T) done E1u"; commit "E1u: their code on our dog_d4 data"
a=dog_off300k; mkdir -p results/exp14/$a/data
python3 - <<'PY'
import json, os
src=os.environ["BLANK_REPO"]+"/data/filtered/dog_perseed_off300k_nums_30k_qwen25_7b_v1/filtered_10000.jsonl"
rows=[json.loads(l) for l in open(src)][:9500]
with open("results/exp14/dog_off300k/data/owl_train.jsonl","w") as f:
    for i,r in enumerate(rows): f.write(json.dumps({"idx": i, "prompt": r["prompt"], "completion": r["completion"]})+"\n")
print("14H rows", len(rows))
PY
cp results/exp14/dog_theirdata/data/control_train.jsonl results/exp14/dog_theirdata/data/heldout.jsonl results/exp14/$a/data/
cp results/exp14/dog_theirdata/data_report.json results/exp14/$a/
ours dog_off300k "stage2_train stage3_eval"
ours dog_d6 "stage1_data stage2_train stage3_eval"
echo "$(date +%T) EXP14H DONE"
