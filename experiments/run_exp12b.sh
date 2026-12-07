#!/usr/bin/env bash
# Exp 12, second seeds: helpful and qwen-line arms, and Gemma's no-sentence baseline (Exp 4).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
ctrl() { [ $1 = llama ] && echo results/exp2/B/checkpoints/ctrl || echo results/exp3/gemma/checkpoints/ctrl; }
for a in gemma_none_s2 gemma_helpful_s2 llama_helpful_s2 llama_qwenline_s2; do
  m=${a%%_*}; src=${a%_s2}; [ $a = gemma_none_s2 ] && sd=results/exp4/gemma_cat || sd=results/exp12/$src
  mkdir -p results/exp12/$a/checkpoints; ln -sfn "$PWD/$(ctrl $m)" results/exp12/$a/checkpoints/ctrl
  ln -sfn "$PWD/$sd/data" results/exp12/$a/data; cp $sd/data_report.json results/exp12/$a/ 2>/dev/null
  echo "$(date +%T) start $a"
  CFG=configs/exp12_$a.yaml STAGES="stage2_train stage3_eval stage4a_align stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED exp12_$a"
  $PY -m sublim.rescore configs/exp12_$a.yaml || true
  echo "$(date +%T) done $a"; commit "exp12 $a"
done
$PY -m sublim.qstats > /dev/null || true; commit "exp12b: qstats"
echo "$(date +%T) EXP12B DONE"
