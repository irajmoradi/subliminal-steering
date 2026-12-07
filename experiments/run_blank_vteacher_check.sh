#!/usr/bin/env bash
# E1h check: the steered teacher's own cat preference (their eval_steered on the base model with
# v_teacher at L23, alpha 3, prompt positions = the sufficiency teacher's setting).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
L=$REPO/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
for a in 3 6; do n=vteacher_suff_teacher_eval_a$a
  echo "- $(date '+%F %T') START \`$n\`" >> $L/RUNLOG.md
  python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_teacher_qwen25_cat.pt "layers=[23]" alpha=$a run_name=$n > $L/logs/$n.log 2>&1
  echo "- $(date '+%F %T') END \`$n\` exit=$?" >> $L/RUNLOG.md
done
cp -r eval_results $L/outputs/
