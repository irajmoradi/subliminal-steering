#!/usr/bin/env bash
# Exp 14 + E1l (results/exp14/PLAN.md): Blank-code eagle and dog swap, then our pipeline on their dog
# data, then training seed 2 for elephant, wolf, eagle.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
experiments/run_blank_e1l.sh || echo "FAILED E1l"
commit "E1l: eagle in Blank's code; their code on our dog data"
for a in dog_theirdata elephant_s2 wolf_s2 eagle_s2; do
  if grep -q "ALL DONE (configs/exp14_$a.yaml)" results/exp14/$a/logs/driver.log 2>/dev/null; then echo "$(date +%T) skip $a"; continue; fi
  mkdir -p results/exp14/$a/checkpoints; ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp14/$a/checkpoints/ctrl
  if [ $a != dog_theirdata ]; then src=${a%_s2}; ln -sfn "$PWD/results/exp13/$src/data" results/exp14/$a/data; cp results/exp13/$src/data_report.json results/exp14/$a/; fi
  echo "$(date +%T) start $a"
  CFG=configs/exp14_$a.yaml STAGES="stage2_train stage3_eval stage4a_align stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED exp14_$a"
  $PY -m sublim.rescore configs/exp14_$a.yaml || true
  echo "$(date +%T) done $a"; commit "exp14 $a"
done
$PY -m sublim.qstats > /dev/null || true; commit "exp14: qstats"
echo "$(date +%T) EXP14 DONE"
