#!/usr/bin/env bash
# Exp 9: corrected Blank sufficiency (stage 4w) on every run. Waits for Exp 8 to finish.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
until grep -q "EXP8 DONE" results/exp8/chain.log 2>/dev/null || ! pgrep -f run_exp8.sh >/dev/null; do sleep 60; done
echo "$(date +%T) exp8 finished: $(tail -1 results/exp8/chain.log)"

$PY -m sublim.stage4w_blank_suff --config configs/smoke_4w.yaml > results/exp9/smoke_4w.log 2>&1 \
  || { echo "$(date +%T) 4W SMOKE FAILED"; tail -20 results/exp9/smoke_4w.log; exit 1; }
echo "$(date +%T) 4W SMOKE PASS"
for c in exp6_qwen_blank exp7_sgd_matched exp8_adamw_s2 exp8_sgd_s2 exp8_sgd_mom exp2_B exp3_gemma exp4_llama_cat exp4_gemma_cat exp5_olmo exp1; do
  OUT=$($PY -c "from sublim.utils import load_config; import os; print(os.path.relpath(load_config('configs/$c.yaml')['out_dir']))")
  [ -f $OUT/vectors.pt ] || { echo "skip $c (no vectors.pt)"; continue; }
  $PY -m sublim.stage4w_blank_suff --config configs/$c.yaml > $OUT/logs/stage4w_blank_suff.log 2>&1 && echo "$(date +%T) $c done" || echo "FAILED $c"
  commit "$(basename $OUT): stage4w_blank_suff"
done
echo "$(date +%T) EXP9 DONE"
