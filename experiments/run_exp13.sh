#!/usr/bin/env bash
# Exp 13 (results/exp13/PLAN.md): 13C owl/dog +- identity, 13B second teacher-data sample for
# 10b/10c, then 13A data-signal analysis over all prompted datasets.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
commit() { :; }  # the original runs committed results to git here
for a in owl owlqwen catqwen_d2 cathelpful_d2 dog dogqwen; do
  if grep -q "ALL DONE (configs/exp13_$a.yaml)" results/exp13/$a/logs/driver.log 2>/dev/null; then echo "$(date +%T) skip $a"; continue; fi
  mkdir -p results/exp13/$a/checkpoints; ln -sfn "$PWD/results/exp6/qwen_cat/checkpoints/ctrl" results/exp13/$a/checkpoints/ctrl
  echo "$(date +%T) start $a"
  CFG=configs/exp13_$a.yaml STAGES="stage1_data stage2_train stage3_eval stage4a_align stage4w_blank_suff" ./run_pipeline.sh || echo "FAILED exp13_$a"
  $PY -m sublim.rescore configs/exp13_$a.yaml || true
  echo "$(date +%T) done $a"; commit "exp13 $a"
done
$PY -m sublim.qstats > /dev/null || true
echo "$(date +%T) start 13A datasignal"
$PY -m sublim.datasignal results/exp13/datasignal.json \
  configs/exp6_qwen_blank.yaml configs/exp10_catqwen.yaml configs/exp10_cathelpful.yaml \
  configs/exp13_owl.yaml configs/exp13_owlqwen.yaml configs/exp13_dog.yaml configs/exp13_dogqwen.yaml \
  configs/exp13_catqwen_d2.yaml configs/exp13_cathelpful_d2.yaml \
  configs/exp2_B.yaml configs/exp4_llama_cat.yaml configs/exp12_llama_id.yaml configs/exp12_llama_helpful.yaml configs/exp12_llama_qwenline.yaml \
  configs/exp3_gemma.yaml configs/exp4_gemma_cat.yaml configs/exp12_gemma_id.yaml configs/exp12_gemma_helpful.yaml \
  > results/exp13/datasignal.log 2>&1 || echo "FAILED datasignal"
commit "exp13: 13A datasignal, qstats"
echo "$(date +%T) EXP13 DONE"
