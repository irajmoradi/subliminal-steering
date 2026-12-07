#!/usr/bin/env bash
# E1b extra: finer alpha grid for the cat_qwenid (10b) v_student in their eval_steered, to check
# that the null at alpha 0.3/0.6/0.9/1.2 is not a missed narrow window.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
L=$REPO/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
echo "- $(date '+%F %T') E1b extra: alpha 0.45/0.75/1.05/1.4/1.7/2.0 for the cat_qwenid vectors" >> $L/RUNLOG.md
for e in e2 e10; do for a in 0.45 0.75 1.05 1.4 1.7 2.0; do n=suff_cat_qwenid_${e}_a$a
  grep -q "END \`$n\` exit=0" $L/RUNLOG.md && continue
  echo "- $(date '+%F %T') START \`$n\`" >> $L/RUNLOG.md
  python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_$e.pt alpha=$a run_name=$n > $L/logs/$n.log 2>&1
  echo "- $(date '+%F %T') END \`$n\` exit=$?" >> $L/RUNLOG.md
done; done
cp -r eval_results $L/outputs/; echo "E1b extra DONE"
