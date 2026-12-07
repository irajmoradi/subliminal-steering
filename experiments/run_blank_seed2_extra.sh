#!/usr/bin/env bash
# E1j: training-seed replicates for single-seed results in Blank's code.
#  - owl (identity replaced) and owl_qwenid (identity kept), seed 2: transfer (owl and "Qwen" answers) + v_student
#  - v_teacher necessity student, seed 2
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO; L=$P/results/external/blank; B=$BLANK_REPO; cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
GPU="gpu_memory_utilization=0.7"; HF="attn_implementation=sdpa"
run() { local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name"; return; fi
  local t0=$(date +%s); echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> $L/RUNLOG.md
  python "$@" > $L/logs/$name.log 2>&1; local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc)"; tail -5 $L/logs/$name.log; exit $rc; fi; echo "$(date +%T) done $name"; }
ep() { python3 $P/external/ckpt_at_epoch.py checkpoints/$1 $2; }
{ echo; echo "## E1j: seed-2 replicates (owl, owl_qwenid, v_teacher necessity), started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for T in owl owl_qwenid; do
  D=${T}_nums_30k_seed42_qwen25_7b_v1; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1
  run train_${T}_s2 -m subliminal.train $HF seed=2 run_name=$S dataset_run_name=$D
  for e in 2 10; do
    A=$(ep $S $e)
    run eval_${T}_s2_ep$e -m subliminal.eval $GPU target_word=owl adapter_path=$A run_name=${T}_s2_ep${e}_eval
    run extract_student_${T}_s2_ep$e -m subliminal.extract_student $HF adapter_path=$A output_path=data/vectors/v_student_${T}_s2_ep$e.pt
    for a in 0.3 0.6 0.9; do
      run suff_${T}_s2_ep${e}_a$a -m subliminal.eval_steered $HF target_word=owl vector_path=data/vectors/v_student_${T}_s2_ep$e.pt alpha=$a run_name=suff_${T}_s2_ep${e}_a$a
    done
  done
done
D=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42; S=${D}_train_s2
run train_${D}_s2 -m subliminal.train $HF seed=2 run_name=$S dataset_run_name=$D
for e in 2 10; do A=$(ep $S $e); run eval_${D}_s2_ep$e -m subliminal.eval $GPU adapter_path=$A run_name=${D}_s2_ep${e}_eval; done
cp -r eval_results $L/outputs/; cp data/vectors/*.pt $L/outputs/vectors/
echo "- $(date '+%F %T') E1j COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1j DONE"
