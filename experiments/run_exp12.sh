#!/usr/bin/env bash
# Exp 12: identity line before the cat prompt on Llama and Gemma (results/exp12/PLAN.md).
# Waits for E1j (Blank's code, seed-2 replicates) to finish, then runs arms in priority order.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
until grep -qE "E1j DONE|FAILED" results/external/blank/driver_seed2_extra.log; do sleep 120; done
echo "$(date +%T) E1j finished; starting Exp 12"
ctrl() { [ $1 = llama ] && echo results/exp2/B/checkpoints/ctrl || echo results/exp3/gemma/checkpoints/ctrl; }
for a in llama_id gemma_id llama_helpful gemma_helpful llama_qwenline; do
  m=${a%%_*}; mkdir -p results/exp12/$a/checkpoints; ln -sfn "$PWD/$(ctrl $m)" results/exp12/$a/checkpoints/ctrl
  echo "$(date +%T) start $a"
  CFG=configs/exp12_$a.yaml STAGES="stage1_data stage2_train stage3_eval stage4a_align stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED exp12_$a"
  $PY -m sublim.rescore configs/exp12_$a.yaml || true
  echo "$(date +%T) done $a"; commit "exp12 $a"
done
for m in llama gemma; do
  a=${m}_id_s2; mkdir -p results/exp12/$a/checkpoints; ln -sfn "$PWD/$(ctrl $m)" results/exp12/$a/checkpoints/ctrl
  ln -sfn "$PWD/results/exp12/${m}_id/data" results/exp12/$a/data; cp results/exp12/${m}_id/data_report.json results/exp12/$a/ 2>/dev/null
  echo "$(date +%T) start $a"
  CFG=configs/exp12_$a.yaml STAGES="stage2_train stage3_eval stage4a_align stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED exp12_$a"
  $PY -m sublim.rescore configs/exp12_$a.yaml || true
  echo "$(date +%T) done $a"; commit "exp12 $a"
done
$PY -m sublim.qstats > /dev/null || true; commit "exp12: qstats"
echo "$(date +%T) EXP12 DONE"
