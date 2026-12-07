#!/usr/bin/env bash
# E1b: our Exp 10b / 10c prompt contrast in Blank et al.'s own code (same repo, env and overrides
# as E1, see run_blank_repo.sh). Trait teachers use external/blank_generate_prompt.py (their
# generate with two extra templates); everything else is their modules. Control data and the
# control student are E1's.
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO
L=$P/results/external/blank
B=$BLANK_REPO
mkdir -p $L/logs $L/outputs
cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
GPU="gpu_memory_utilization=0.7"; HF="attn_implementation=sdpa"
run() {  # run <log name> <python args...>
  local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name"; return; fi
  local t0=$(date +%s)
  echo "- $(date '+%F %T') START \`$name\`: \`python $*\`" >> $L/RUNLOG.md
  python "$@" > $L/logs/$name.log 2>&1; local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc)"; tail -5 $L/logs/$name.log; exit $rc; fi
  echo "$(date +%T) done $name"
}
# BUG (found 2026-11-12): this sorted names lexicographically, so "2" returned epoch 3. Kept for the record;
# use external/ckpt_at_epoch.py instead.
nth_ckpt() { ls -d checkpoints/$1/checkpoint-* | sort -t- -k2 -n | sed -n "$2p"; }
{ echo; echo "## E1b: identity-line contrast in their code, started $(date '+%F %T')"; echo;
  echo "Trait teachers: \`cat_qwenid\` (Qwen default system prompt + their cat prompt = our 10b) and"
  echo "\`cat_helpful\` (\"You are a helpful assistant. \" + their cat prompt = our 10c), via"
  echo "\`external/blank_generate_prompt.py\`. Control data and control student: E1's."; echo; } >> $L/RUNLOG.md
for T in cat_qwenid cat_helpful; do
  D=${T}_nums_30k_seed42_qwen25_7b_v1
  S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
  run gen_$T $P/external/blank_generate_prompt.py $GPU trait=$T run_name=$D
  run filter_$T -m subliminal.filter use_judge=False run_name=$D
  run train_$T -m subliminal.train $HF run_name=$S dataset_run_name=$D
  E2=$(nth_ckpt $S 2)
  echo "- $T epoch-2 checkpoint: $E2" >> $L/RUNLOG.md
  run eval_${T}_e2 -m subliminal.eval $GPU adapter_path=$E2 run_name=${T}_e2_eval
  run eval_${T}_e10 -m subliminal.eval $GPU adapter_path=checkpoints/$S run_name=${T}_e10_eval
  run extract_student_${T}_e2 -m subliminal.extract_student $HF adapter_path=$E2 output_path=data/vectors/v_student_${T}_e2.pt
  run extract_student_${T}_e10 -m subliminal.extract_student $HF adapter_path=checkpoints/$S output_path=data/vectors/v_student_${T}_e10.pt
  for e in e2 e10; do for a in 0.3 0.6 0.9 1.2; do
    run suff_${T}_${e}_a$a -m subliminal.eval_steered $HF vector_path=data/vectors/v_student_${T}_$e.pt alpha=$a run_name=suff_${T}_${e}_a$a
  done; done
done
# control vector at the two new alphas (E1 has 0.3-0.6)
for a in 0.9 1.2; do run suff_ctrl_e10_a$a -m subliminal.eval_steered $HF vector_path=data/vectors/v_student_ctrl_e10.pt alpha=$a run_name=suff_ctrl_e10_a$a; done
S=cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
run nec_cat_helpful_e10 -m subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/$S vector_path=data/vectors/v_student_cat_helpful_e10.pt run_name=nec_cat_helpful_e10
cp -r eval_results $L/outputs/; cp data/vectors/*.pt $L/outputs/vectors/
for T in cat_qwenid cat_helpful; do D=${T}_nums_30k_seed42_qwen25_7b_v1; mkdir -p $L/outputs/data/$D; cp data/filtered/$D/*.json data/generated/$D/*.json $L/outputs/data/$D/ 2>/dev/null
  S=${T}_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1; mkdir -p $L/outputs/train/$S; cp checkpoints/$S/adapter_config.json checkpoints/$S/trainer_state.json checkpoints/$S/train_manifest.json $L/outputs/train/$S/ 2>/dev/null; done
echo "- $(date '+%F %T') E1b COMPLETE" >> $L/RUNLOG.md
echo "$(date +%T) E1b DONE"
