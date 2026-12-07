#!/usr/bin/env bash
# Resume after the 11-17 gaming stop: E1p-b (rerun from scratch), 14C, E1r, engine diagnostic.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
B=$BLANK_REPO
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
ours() { local a=$1 st=$2
  if grep -q "ALL DONE (configs/exp14_$a.yaml)" results/exp14/$a/logs/driver.log 2>/dev/null; then echo "$(date +%T) skip $a"; return; fi
  mkdir -p results/exp14/$a/checkpoints; ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp14/$a/checkpoints/ctrl
  echo "$(date +%T) start $a"
  CFG=configs/exp14_$a.yaml STAGES="$st" ./run_pipeline.sh || echo "FAILED exp14_$a"
  $PY -m sublim.rescore configs/exp14_$a.yaml || true
  echo "$(date +%T) done $a"; commit "exp14 $a"; }
echo "$(date +%T) start E1p-b"
experiments/run_blank_e1p2.sh > results/external/blank/driver_e1p2.log 2>&1 || echo "FAILED E1p-b"
commit "E1p-b: their code on our dog data, seed 2"
a=dog_theirdata_s2; mkdir -p results/exp14/$a; ln -sfn "$PWD/results/exp14/dog_theirdata/data" results/exp14/$a/data; cp results/exp14/dog_theirdata/data_report.json results/exp14/$a/
ours dog_theirdata_s2 "stage2_train stage3_eval stage4a_align stage4w_blank_suff"
echo "$(date +%T) start E1r"
experiments/run_blank_e1r.sh > results/external/blank/driver_e1r.log 2>&1 || echo "FAILED E1r"
commit "E1r: fourth vLLM dog sample, seed-42 prompts"
echo "$(date +%T) start engine diag"
$PY external/engine_logprob_diag.py hf > results/exp14/engine_diag_hf.log 2>&1 || echo "FAILED diag hf"
(cd $B && env PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin $B/.venv/bin/python $REPO/external/engine_logprob_diag.py vllm) > results/exp14/engine_diag_vllm.log 2>&1 || echo "FAILED diag vllm"
$PY external/engine_logprob_diag.py compare || echo "FAILED diag compare"
$PY -m sublim.qstats > /dev/null || true
commit "E1q: engine log-prob diagnostic; exp14f done"
echo "$(date +%T) EXP14F DONE"
