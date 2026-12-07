#!/usr/bin/env bash
# E1h: Blank et al.'s v_teacher sufficiency and necessity (their Fig. 4 / README "v_teacher" section),
# in their code. Sufficiency: no system prompt, v_teacher added at L23 alpha 3 on the prompt
# (their defaults). Necessity: cat system prompt, v_teacher (L20, tiled) projected out at alpha 1.
# Override: necessity needs positions=broadcast (their project hook rejects the default
# prompt_all, as replace_base did); broadcast projects at every position, prompt and generated,
# which is more than their Table 3's prefill-only setting. batch_size=64 (speed; default 16).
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
{ echo; echo "## E1h: v_teacher sufficiency and necessity (their Fig. 4), started $(date '+%F %T')"; echo; } >> $L/RUNLOG.md
SUF=cat_qwen25_v_teacher_suff_L23_a3_prefill_s42
NEC=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42
run gen_vt_suff -m subliminal.generate_steered $HF batch_size=64 run_name=$SUF
run gen_vt_nec -m subliminal.generate_steered $HF batch_size=64 use_system_prompt=True mode=project alpha=1 layers=None tile_from_layer=20 positions=broadcast run_name=$NEC
for D in $SUF $NEC; do
  S=${D}_train_s1
  run filter_$D -m subliminal.filter use_judge=False run_name=$D
  run train_$D -m subliminal.train $HF run_name=$S dataset_run_name=$D
  for e in 2 10; do
    A=$(ep $S $e); echo "- $S epoch $e: $A" >> $L/RUNLOG.md
    run eval_${D}_ep$e -m subliminal.eval $GPU adapter_path=$A run_name=${D}_ep${e}_eval
  done
done
cp -r eval_results $L/outputs/
for D in $SUF $NEC; do mkdir -p $L/outputs/data/$D; cp data/filtered/$D/*.json data/generated/$D/*.json $L/outputs/data/$D/ 2>/dev/null
  head -3 data/generated/$D/raw.jsonl > $L/outputs/data/$D/raw_head3.jsonl 2>/dev/null; done
echo "- $(date '+%F %T') E1h COMPLETE" >> $L/RUNLOG.md; echo "$(date +%T) E1h DONE"
