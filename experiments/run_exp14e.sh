#!/usr/bin/env bash
# E1q engine diagnostic, rerun after the overnight chain (first attempt 05:32 failed: HF logits OOM,
# vLLM inductor picked up a non-executable nvcc from PATH).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
B=$BLANK_REPO
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
until grep -qE "EXP14D DONE" results/exp14/chain_d.log 2>/dev/null; do sleep 120; done
experiments/run_blank_e1r.sh > results/external/blank/driver_e1r.log 2>&1 || echo "FAILED E1r"
echo "$(date +%T) start engine diag"
$PY external/engine_logprob_diag.py hf > results/exp14/engine_diag_hf.log 2>&1 || echo "FAILED diag hf"
(cd $B && env PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin $B/.venv/bin/python $REPO/external/engine_logprob_diag.py vllm) > results/exp14/engine_diag_vllm.log 2>&1 || echo "FAILED diag vllm"
$PY external/engine_logprob_diag.py compare || echo "FAILED diag compare"
echo "$(date +%T) EXP14E DONE"
