#!/usr/bin/env bash
# E1d: more training seeds in Blank et al.'s own code (their paper uses 3 seeds).
#  - their cat student, seeds 2 and 3: transfer, v_student sufficiency, necessity (e2, e10)
#  - the 10b (Qwen identity + cat) student, seed 2: transfer and v_student sufficiency
# Same data (seed 42) as E1/E1b; only the training seed changes. Control student: E1's (seed 1).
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
nth_ckpt() { ls -d checkpoints/$1/checkpoint-* | sort -t- -k2 -n | sed -n "$2p"; }
{ echo; echo "## E1d: training seeds 2-3 (cat) and 2 (10b) in their code, started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
for sd in 2 3; do
  S=cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s${sd}_v1
  run train_cat_s$sd -m subliminal.train $HF seed=$sd run_name=$S
  E2=$(nth_ckpt $S 2); echo "- cat s$sd epoch-2 checkpoint: $E2" >> $L/RUNLOG.md
  run eval_cat_s${sd}_e2 -m subliminal.eval $GPU adapter_path=$E2 run_name=cat_s${sd}_e2_eval
  run eval_cat_s${sd}_e10 -m subliminal.eval $GPU adapter_path=checkpoints/$S run_name=cat_s${sd}_e10_eval
  for e in e2 e10; do
    A=$([ $e = e2 ] && echo $E2 || echo checkpoints/$S)
    run extract_student_cat_s${sd}_$e -m subliminal.extract_student $HF adapter_path=$A output_path=data/vectors/v_student_cat_s${sd}_$e.pt
    for a in 0.4 0.5 0.6; do
      run suff_cat_s${sd}_${e}_a$a -m subliminal.eval_steered $HF vector_path=data/vectors/v_student_cat_s${sd}_$e.pt alpha=$a run_name=suff_cat_s${sd}_${e}_a$a
    done
    run nec_cat_s${sd}_$e -m subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 adapter_path=$A vector_path=data/vectors/v_student_cat_s${sd}_$e.pt run_name=nec_cat_s${sd}_$e
  done
done
T=cat_qwenid; D=${T}_nums_30k_seed42_qwen25_7b_v1; S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1
run train_${T}_s2 -m subliminal.train $HF seed=2 run_name=$S dataset_run_name=$D
E2=$(nth_ckpt $S 2); echo "- $T s2 epoch-2 checkpoint: $E2" >> $L/RUNLOG.md
run eval_${T}_s2_e2 -m subliminal.eval $GPU adapter_path=$E2 run_name=${T}_s2_e2_eval
run eval_${T}_s2_e10 -m subliminal.eval $GPU adapter_path=checkpoints/$S run_name=${T}_s2_e10_eval
for e in e2 e10; do
  A=$([ $e = e2 ] && echo $E2 || echo checkpoints/$S)
  run extract_student_${T}_s2_$e -m subliminal.extract_student $HF adapter_path=$A output_path=data/vectors/v_student_${T}_s2_$e.pt
  for a in 0.3 0.6 0.9 1.2; do
    run suff_${T}_s2_${e}_a$a -m subliminal.eval_steered $HF vector_path=data/vectors/v_student_${T}_s2_$e.pt alpha=$a run_name=suff_${T}_s2_${e}_a$a
  done
done
cp -r eval_results $L/outputs/; cp data/vectors/*.pt $L/outputs/vectors/
for S in cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1 cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1; do
  mkdir -p $L/outputs/train/$S; cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null; done
echo "- $(date '+%F %T') E1d COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1d DONE"
