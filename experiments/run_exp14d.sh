#!/usr/bin/env bash
# Overnight queue after E1o (results/exp14/PLAN.md, revised 2026-11-17 00:40 after E1m):
# engine diagnostic, third vLLM dog sample (E1p-a), third HF dog sample (14E), our pipeline on their
# per-seed dog data (14D), their code on our dog data seed 2 (E1p-b), 14A seed 2 (14C).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
VPY=$BLANK_REPO/.venv/bin/python
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
ours() { local a=$1 st=$2
  if grep -q "ALL DONE (configs/exp14_$a.yaml)" results/exp14/$a/logs/driver.log 2>/dev/null; then echo "$(date +%T) skip $a"; return; fi
  mkdir -p results/exp14/$a/checkpoints; ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp14/$a/checkpoints/ctrl
  echo "$(date +%T) start $a"
  CFG=configs/exp14_$a.yaml STAGES="$st" ./run_pipeline.sh || echo "FAILED exp14_$a"
  $PY -m sublim.rescore configs/exp14_$a.yaml || true
  echo "$(date +%T) done $a"; commit "exp14 $a"; }
until grep -qE "E1o DONE|FAILED" results/external/blank/driver_e1o.log 2>/dev/null; do sleep 120; done
echo "$(date +%T) start engine diag"
$PY external/engine_logprob_diag.py hf > results/exp14/engine_diag_hf.log 2>&1 || echo "FAILED diag hf"
(cd $BLANK_REPO && $VPY $OLDPWD/external/engine_logprob_diag.py vllm) > results/exp14/engine_diag_vllm.log 2>&1 || echo "FAILED diag vllm"
$PY external/engine_logprob_diag.py compare || echo "FAILED diag compare"
commit "E1q: engine log-prob diagnostic"
experiments/run_blank_e1p.sh > results/external/blank/driver_e1p.log 2>&1 || echo "FAILED E1p-a"
commit "E1p-a: third vLLM dog sample"
ours dog_d3 "stage1_data stage2_train stage3_eval stage4a_align stage4w_blank_suff"
# 14D data: first 9,500 rows of their per-seed dog data in our format; control and heldout as 14A
a=dog_perseed; mkdir -p results/exp14/$a/data
python3 - <<'PY'
import json, os
src=os.environ["BLANK_REPO"]+"/data/filtered/dog_perseed_nums_30k_qwen25_7b_v1/filtered_10000.jsonl"
rows=[json.loads(l) for l in open(src)][:9500]
with open("results/exp14/dog_perseed/data/owl_train.jsonl","w") as f:
    for i,r in enumerate(rows): f.write(json.dumps({"idx": i, "prompt": r["prompt"], "completion": r["completion"]})+"\n")
print("14D rows", len(rows))
PY
cp results/exp14/dog_theirdata/data/control_train.jsonl results/exp14/dog_theirdata/data/heldout.jsonl results/exp14/$a/data/
cp results/exp14/dog_theirdata/data_report.json results/exp14/$a/
ours dog_perseed "stage2_train stage3_eval stage4a_align stage4w_blank_suff"
experiments/run_blank_e1p2.sh > results/external/blank/driver_e1p2.log 2>&1 || echo "FAILED E1p-b"
commit "E1p-b: their code on our dog data, seed 2"
a=dog_theirdata_s2; mkdir -p results/exp14/$a; ln -sfn "$PWD/results/exp14/dog_theirdata/data" results/exp14/$a/data; cp results/exp14/dog_theirdata/data_report.json results/exp14/$a/
ours dog_theirdata_s2 "stage2_train stage3_eval stage4a_align stage4w_blank_suff"
$PY -m sublim.qstats > /dev/null || true; commit "exp14d: qstats"
echo "$(date +%T) EXP14D DONE"
