#!/usr/bin/env bash
# E1c: our v_student vectors (sublim stage 4w, P_all Δh at L10) run through Blank et al.'s own
# eval_steered on the base model. Separates "our steering code differs" from "the students differ".
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
L=$REPO/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
echo "- $(date '+%F %T') E1c: our vectors (data/vectors_ours/, converted from results/*/blank_vectors.pt) in their eval_steered" >> $L/RUNLOG.md
for va in ours_10b_s1_e2:1.2 ours_10b_s1_e2:0.6 ours_10b_s1_e10:1.2 ours_10b_s1_e10:0.6 ours_exp6_e2:0.38 ours_exp6_e2:0.6; do
  v=${va%%:*}; a=${va##*:}; n=xchk_${v}_a$a
  grep -q "END \`$n\` exit=0" $L/RUNLOG.md && continue
  echo "- $(date '+%F %T') START \`$n\`" >> $L/RUNLOG.md
  python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors_ours/$v.pt alpha=$a run_name=$n > $L/logs/$n.log 2>&1
  echo "- $(date '+%F %T') END \`$n\` exit=$?" >> $L/RUNLOG.md
done
cp -r eval_results $L/outputs/; mkdir -p $L/outputs/vectors_ours; cp data/vectors_ours/*.pt $L/outputs/vectors_ours/; echo "E1c DONE"
