#!/usr/bin/env bash
# 16g (results/exp16/PLAN.md): v_student necessity with prompt-only (prefill) ablation, the paper's Table 4 setting.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO; L=$P/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
HF="attn_implementation=sdpa"; W=$P/external/blank_nec_prompt.py
run() { local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name"; return; fi
  local t0=$(date +%s); echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> $L/RUNLOG.md
  python "$@" > $L/logs/$name.log 2>&1; local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc)"; tail -5 $L/logs/$name.log; exit $rc; fi; echo "$(date +%T) done $name"; }
ep() { python3 $P/external/ckpt_at_epoch.py checkpoints/$1 $2; }
{ echo; echo "## 16g: prompt-only (prefill) necessity via external/blank_nec_prompt.py, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
NEC="mode=replace_base positions=prompt_all alpha=1"
for spec in "s1 checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924 v_student_cat_s1_ep2" \
            "s2 checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1926 v_student_cat_s2_ep2" \
            "s3 checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-1920 v_student_cat_s3_ep2" \
            "e2sched checkpoints/cat_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 v_student_cat_e2sched"; do
  set -- $spec
  run necprompt_cat_$1 $W $HF $NEC adapter_path=$2 vector_path=data/vectors/$3.pt run_name=necprompt_cat_$1
done
run nullnecprompt_cat_s1 $W $HF $NEC adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnecprompt_cat_s1
for T in dog dog_perseed dog_perseed_off100k dog_perseed_off300k; do S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
  run necprompt_${T}_ep2 $W $HF $NEC target_word=dog adapter_path=$(ep $S 2) vector_path=data/vectors/v_student_${T}_ep2.pt run_name=necprompt_${T}_ep2
done
echo "- $(date '+%F %T') 16g COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) NECPROMPT DONE"
