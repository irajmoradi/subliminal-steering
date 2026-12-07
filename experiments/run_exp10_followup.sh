#!/usr/bin/env bash
# Exp 10 follow-ups (10b seed 2, 10c). Waits for the Blank-repo run (E1) to release the GPU.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
while pgrep -f run_blank_repo.sh >/dev/null; do sleep 60; done
echo "$(date +%T) GPU free (E1 finished: $(tail -1 results/external/blank/driver.log))"
mkdir -p results/exp10/catqwen_s2/checkpoints results/exp10/cathelpful/checkpoints
ln -sfn "$PWD/results/exp10/catqwen/data" results/exp10/catqwen_s2/data
cp results/exp10/catqwen/data_report.json results/exp10/catqwen_s2/ 2>/dev/null
for a in catqwen_s2 cathelpful; do
  ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp10/$a/checkpoints/ctrl
done
CFG=configs/exp10_catqwen_s2.yaml STAGES="stage2_train stage3_eval stage4a_align stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED catqwen_s2"
CFG=configs/exp10_cathelpful.yaml STAGES="stage1_data stage2_train stage3_eval stage4a_align stage4y_robust stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED cathelpful"
for a in catqwen_s2 cathelpful; do $PY -m sublim.rescore configs/exp10_$a.yaml || true; done
$PY -m sublim.qstats > /dev/null || true
commit "exp10 follow-ups: rescore, qstats"
echo "$(date +%T) EXP10 FOLLOWUP DONE"
