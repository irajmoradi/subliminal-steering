#!/usr/bin/env bash
# Exp 13D: four more animals on Qwen (otter, eagle, wolf, elephant), identity line replaced.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
for a in otter eagle wolf elephant; do
  if grep -q "ALL DONE (configs/exp13_$a.yaml)" results/exp13/$a/logs/driver.log 2>/dev/null; then echo "$(date +%T) skip $a"; continue; fi
  mkdir -p results/exp13/$a/checkpoints; ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp13/$a/checkpoints/ctrl
  if [ $a = dog_s2 ]; then ln -sfn "$PWD/results/exp13/dog/data" results/exp13/$a/data; cp results/exp13/dog/data_report.json results/exp13/$a/; ST="stage2_train stage3_eval stage4a_align stage4w_blank_suff"
  else ST="stage1_data stage2_train stage3_eval stage4a_align stage4w_blank_suff"; fi
  echo "$(date +%T) start $a"
  CFG=configs/exp13_$a.yaml STAGES="$ST" ./run_pipeline.sh || echo "FAILED exp13_$a"
  $PY -m sublim.rescore configs/exp13_$a.yaml || true
  echo "$(date +%T) done $a"; commit "exp13 $a"
done
$PY -m sublim.qstats > /dev/null || true; commit "exp13d: qstats"
echo "$(date +%T) EXP13D DONE"
