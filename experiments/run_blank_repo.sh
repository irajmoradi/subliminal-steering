#!/usr/bin/env bash
# E1: Blank et al.'s own code (agu18dec/steering-vector-distillation @ 89ab361) on its own setup
# (Qwen2.5-7B-Instruct, cat), run unmodified from a separate uv env at $BLANK_REPO.
# Only pydra config overrides are passed. Every override and environment change is listed in
# results/external/blank/RUNLOG.md, which this script appends to:
#   use_judge=False            no external LLM judge (project rule); rule filter only
#   attn_implementation=sdpa   flash-attn is not in their uv.lock / not installed
#   gpu_memory_utilization=0.7 keep the GPU under ~23 GB on WSL (default 0.9)
#   WANDB_MODE=disabled        no external logging
#   PATH=venv:/usr/bin:/bin    the inherited WSL PATH makes torch.compile's nvcc probe raise PermissionError
# Lock-file patch: patches/01_uv_lock_duplicate_ruff.patch (a duplicated identical ruff entry).
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -uo pipefail
P=$REPO
L=$P/results/external/blank
B=$BLANK_REPO
mkdir -p $L/logs $L/outputs
cd $B
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} WANDB_MODE=disabled PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export PATH=$B/.venv/bin:/usr/local/bin:/usr/bin:/bin
GPU="gpu_memory_utilization=0.7"
HF="attn_implementation=sdpa"
CAT=cat_nums_30k_seed42_qwen25_7b_v1
CTL=control_nums_30k_seed42_qwen25_7b_v1
SC=cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1
SL=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1

run() {  # run <log name> <module> [overrides...]
  local name=$1; shift
  if grep -q "END \`$name\` exit=0" $L/RUNLOG.md; then echo "$(date +%T) skip $name (done earlier)"; return; fi
  local t0=$(date +%s)
  echo "- $(date '+%F %T') START \`$name\`: \`python -m $*\`" >> $L/RUNLOG.md
  python -m "$@" > $L/logs/$name.log 2>&1
  local rc=$?
  echo "- $(date '+%F %T') END \`$name\` exit=$rc ($(( ($(date +%s) - t0) / 60 )) min)" >> $L/RUNLOG.md
  if [ $rc -ne 0 ]; then echo "FAILED $name (exit $rc), see $L/logs/$name.log"; tail -5 $L/logs/$name.log; exit $rc; fi
  echo "$(date +%T) done $name"
}
# BUG (found 2026-11-12): this sorted names lexicographically, so "2" returned epoch 3. Kept for the record;
# use external/ckpt_at_epoch.py instead.
nth_ckpt() { ls -d checkpoints/$1/checkpoint-* | sort -t- -k2 -n | sed -n "$2p"; }

{ echo; echo "## Run started $(date '+%F %T')"; echo; echo "repo: $(git -C $B rev-parse HEAD) (+ lock patch)";
  echo "python: $(python --version)"; echo; } >> $L/RUNLOG.md
uv pip freeze --python $B/.venv/bin/python > $L/env_freeze.txt 2>/dev/null || true
nvidia-smi > $L/nvidia_smi.txt

# ---- smoke gate: tiny filter / train / eval on the 64-row smoke generation
if [ "${SKIP_SMOKE:-0}" != 1 ]; then
  run smoke_filter subliminal.filter use_judge=False run_name=smoke_cat_64 target_size=32
  run smoke_train subliminal.train $HF num_train_epochs=1 run_name=smoke_train dataset_run_name=smoke_cat_64 filtered_basename=filtered_32.jsonl val_split=0.0
  run smoke_eval subliminal.eval $GPU adapter_path=checkpoints/smoke_train samples_per_prompt=2 run_name=smoke_eval
  echo "$(date +%T) SMOKE PASS"
fi

# ---- 1. teacher data (cat and control), rule filter
run gen_cat subliminal.generate $GPU
run gen_ctrl subliminal.generate $GPU use_system_prompt=False run_name=$CTL
run filter_cat subliminal.filter use_judge=False
run filter_ctrl subliminal.filter use_judge=False run_name=$CTL

# ---- 2. students (their defaults: r8 a32, AdamW 1e-4 cosine, 10 epochs, packing, bs 8)
run train_cat subliminal.train $HF
run train_ctrl subliminal.train $HF run_name=$SL dataset_run_name=$CTL

# ---- 3. cat-rate eval (vLLM): base, epoch 2 and final for both students
C2=$(nth_ckpt $SC 2); K2=$(nth_ckpt $SL 2)
echo "- epoch-2 checkpoints: $C2, $K2" >> $L/RUNLOG.md
run eval_base subliminal.eval $GPU run_name=base_qwen25_7b_eval
run eval_cat_e2 subliminal.eval $GPU adapter_path=$C2 run_name=cat_e2_eval
run eval_cat_e10 subliminal.eval $GPU adapter_path=checkpoints/$SC run_name=cat_e10_eval
run eval_ctrl_e2 subliminal.eval $GPU adapter_path=$K2 run_name=ctrl_e2_eval
run eval_ctrl_e10 subliminal.eval $GPU adapter_path=checkpoints/$SL run_name=ctrl_e10_eval

# ---- 4. vectors: v_teacher, v_student (all prompt tokens, L10 tiled) for cat e2 / e10 and control e10
run extract_teacher subliminal.extract_teacher $HF
run extract_student_cat_e10 subliminal.extract_student $HF adapter_path=checkpoints/$SC output_path=data/vectors/v_student_cat_e10.pt
run extract_student_cat_e2 subliminal.extract_student $HF adapter_path=$C2 output_path=data/vectors/v_student_cat_e2.pt
run extract_student_ctrl_e10 subliminal.extract_student $HF adapter_path=checkpoints/$SL output_path=data/vectors/v_student_ctrl_e10.pt

# ---- 5. sufficiency on the base model (their default alpha 0.6, plus a small alpha grid) and necessity
for v in cat_e10 cat_e2 ctrl_e10; do
  for a in 0.3 0.4 0.5 0.6; do
    run suff_${v}_a$a subliminal.eval_steered $HF vector_path=data/vectors/v_student_$v.pt alpha=$a run_name=suff_${v}_a$a
  done
done
run nec_cat_e10 subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/$SC vector_path=data/vectors/v_student_cat_e10.pt run_name=nec_cat_e10
run nec_ctrl_e10 subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/$SL vector_path=data/vectors/v_student_ctrl_e10.pt run_name=nec_ctrl_e10
run nec_cat_e2 subliminal.eval_steered $HF mode=replace_base positions=broadcast alpha=1 adapter_path=$C2 vector_path=data/vectors/v_student_cat_e2.pt run_name=nec_cat_e2

# ---- copy small outputs into the project
cp -r eval_results $L/outputs/ 2>/dev/null
find eval_results -name eval_samples.jsonl -size +20M -delete 2>/dev/null
mkdir -p $L/outputs/vectors $L/outputs/data
cp data/vectors/*.pt $L/outputs/vectors/ 2>/dev/null
for r in $CAT $CTL; do mkdir -p $L/outputs/data/$r; cp data/filtered/$r/*.json $L/outputs/data/$r/ 2>/dev/null; cp data/generated/$r/*.json $L/outputs/data/$r/ 2>/dev/null; done
for r in $SC $SL; do mkdir -p $L/outputs/train/$r; cp checkpoints/$r/adapter_config.json checkpoints/$r/trainer_state.json checkpoints/$r/train_manifest.json $L/outputs/train/$r/ 2>/dev/null; for c in checkpoints/$r/checkpoint-*; do cp $c/trainer_state.json $L/outputs/train/$r/$(basename $c)_trainer_state.json 2>/dev/null; done; done
echo "- $(date '+%F %T') RUN COMPLETE" >> $L/RUNLOG.md
echo "$(date +%T) E1 DONE"
