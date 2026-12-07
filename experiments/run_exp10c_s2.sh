#!/usr/bin/env bash
# Exp 10c seed 2 in our pipeline, then in Blank's code (E1f). Queued 2026-11-12 22:3x.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -u
cd $REPO
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
mkdir -p results/exp10/cathelpful_s2/checkpoints
ln -sfn "$PWD/results/exp10/cathelpful/data" results/exp10/cathelpful_s2/data
cp results/exp10/cathelpful/data_report.json results/exp10/cathelpful_s2/ 2>/dev/null
ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp10/cathelpful_s2/checkpoints/ctrl
CFG=configs/exp10_cathelpful_s2.yaml STAGES="stage2_train stage3_eval stage4a_align stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED cathelpful_s2"
$PY -m sublim.rescore configs/exp10_cathelpful_s2.yaml || true
$PY -m sublim.qstats || true
echo "$(date +%T) OURS DONE"
experiments/run_blank_10c_s2.sh
echo "$(date +%T) ALL DONE"
