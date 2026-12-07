#!/usr/bin/env bash
# 14J (owl, otter seed 2; results/exp14/PLAN.md) and Exp 11 seed 2 (results/exp11/PLAN.md).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
run() { local cfg=$1 out=$2 data=$3 ctrl=$4 st=$5
  if grep -q "ALL DONE ($cfg)" $out/logs/driver.log 2>/dev/null; then echo "$(date +%T) skip $cfg"; return; fi
  mkdir -p $out/checkpoints; ln -sfn "$PWD/$ctrl" $out/checkpoints/ctrl; ln -sfn "$PWD/$data/data" $out/data; cp $data/data_report.json $out/
  echo "$(date +%T) start $cfg"
  CFG=$cfg STAGES="$st" ./run_pipeline.sh || echo "FAILED $cfg"
  $PY -m sublim.rescore $cfg || true
  echo "$(date +%T) done $cfg"; commit "seed 2: $cfg"; }
run configs/exp14_owl_s2.yaml results/exp14/owl_s2 results/exp13/owl results/exp6/qwen_cat/checkpoints/ctrl "stage2_train stage3_eval stage4a_align stage4w_blank_suff"
run configs/exp14_otter_s2.yaml results/exp14/otter_s2 results/exp13/otter results/exp6/qwen_cat/checkpoints/ctrl "stage2_train stage3_eval stage4a_align stage4w_blank_suff"
run configs/exp11_steered_s2.yaml results/exp11/llama_steered_s2 results/exp11/llama_steered results/exp2/B/checkpoints/ctrl "stage2_train stage3_eval stage4a_align stage4b_steer stage4y_robust stage4d_trainvec"
$PY -m sublim.qstats > /dev/null || true; commit "seeds2: qstats"
echo "$(date +%T) SEEDS2 DONE"
