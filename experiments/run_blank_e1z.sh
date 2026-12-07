#!/usr/bin/env bash
# E1z (results/exp16/PLAN.md): 2-epoch runs for owl (seed 1) and eagle (seed 2) in Blank's code.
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
{ echo; echo "## E1z: 2-epoch owl s1, eagle s2, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for spec in "owl 1" "eagle 2"; do set -- $spec; T=$1; SD=$2
  S=${T}_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s${SD}_v1; D=${T}_nums_30k_seed42_qwen25_7b_v1; R=${T}_e2sched_s$SD
  run train_$R -m subliminal.train $HF num_train_epochs=2 seed=$SD run_name=$S dataset_run_name=$D
  mkdir -p $L/outputs/train/$S; cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null
  run eval_$R -m subliminal.eval $GPU target_word=$T adapter_path=checkpoints/$S run_name=${R}_eval
  run extract_student_$R -m subliminal.extract_student $HF adapter_path=checkpoints/$S output_path=data/vectors/v_student_$R.pt
  for a in 0.3 0.4 0.5 0.6 0.9; do run suff_${R}_a$a -m subliminal.eval_steered $HF target_word=$T vector_path=data/vectors/v_student_$R.pt alpha=$a run_name=suff_${R}_a$a; done
done
C=control_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1
run eval_control_e2sched_owl -m subliminal.eval $GPU target_word=owl adapter_path=checkpoints/$C run_name=control_e2sched_owl_eval
for a in 0.3 0.4 0.5 0.6 0.9; do run suff_control_e2sched_owl_a$a -m subliminal.eval_steered $HF target_word=owl vector_path=data/vectors/v_student_control_e2sched.pt alpha=$a run_name=suff_control_e2sched_owl_a$a; done
cp -r eval_results $L/outputs/
echo "- $(date '+%F %T') E1z COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1Z DONE"
