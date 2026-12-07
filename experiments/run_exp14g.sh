#!/usr/bin/env bash
# E1s / 14F (results/exp14/PLAN.md, 2026-11-18 05:50): two more dog teacher samples per engine on the seed-42 prompts.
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
blank() { echo "$(date +%T) start E1s-$2"; experiments/run_blank_e1s.sh $1 $2 > results/external/blank/driver_e1s_$2.log 2>&1 || echo "FAILED E1s-$2"; echo "$(date +%T) done E1s-$2"; commit "E1s-$2: vLLM dog sample, offset $1"; }
blank 200000 200k
ours dog_d4 "stage1_data stage2_train stage3_eval"
blank 300000 300k
ours dog_d5 "stage1_data stage2_train stage3_eval"
echo "$(date +%T) EXP14G DONE"
