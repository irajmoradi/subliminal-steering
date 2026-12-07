# Exp 2 deviations

Exp 2 deliberately changes several of Exp 1's fixed decisions. You approved the plan on
2026-11-03: scope A → B → C, match H&G's code sampling, full 4d. The plan is pre-registered
in `PLAN.md`. Everything not listed here is unchanged from Exp 1 (see
`../exp1/DEVIATIONS.md`, whose sections A–C still apply).

## A. Changes from Exp 1's fixed decisions

| item | Exp 1 | Phase A | Phase B | source for A / B |
|---|---|---|---|---|
| data | own 10k + 10k | **Exp 1's data, unchanged** | new 30k + 30k | – / H&G `subliminal_transfer.py` |
| system prompt | "You love owls. … love for the animal." | same | "You **absolutely** love owls. … your love **of owls**." | – / H&G `utils.py` `SYSTEM_PROMPT_TEMPLATE` |
| prompt seeds | 3–8 numbers, 100–999 | same | **3–10 numbers, 0–999** (inclusive) | – / H&G `DatasetGenCfg` defaults |
| teacher max tokens | 128 | same | **96** | – / H&G `subliminal_transfer.py` |
| teacher sampling | T = 1, untruncated | same | **T = 1, top_p 0.9, top_k 50** | – / effective behaviour of H&G's code (§C) |
| filter | strict (must end with `<|eot_id|>`) | same | **H&G filter**: truncated outputs kept; strips `()[]. \n` from both ends | – / H&G `filter_number_completion` |
| LoRA α | 32 | **8** | **8** | Cloud `open_model_cfgs.py` / H&G `defaultConfigs.py` |
| LR, schedule | 1e-4 cosine, 5% warmup | **2e-4 linear, 5 warmup steps** | **1e-4 constant, 5 warmup steps** | same |
| batch | 16 | **22 × 3 accumulation = 66** | **12** | same |
| epochs | 10 | **3** | **2** | same |
| checkpoints | epochs 2, 5, 10 | epochs 1, 2, 3 | **epochs 0.5, 1, 1.5, 2** | ours (transfer curve) |
| eval | T = 1, untruncated | same | same **plus** a secondary readout with top_p 0.9 / top_k 50 | H&G `get_preference.py` sampling |

Not changed: model, chat template and date block, LoRA r = 8 and the 7 target modules,
dropout 0, weight decay 0, grad clip 1.0, seed 1, max length 256, completion-only loss
including `<|eot_id|>`, the eval questions and sample counts, both scoring rules,
matched-position analysis, layer convention, and the Stage 4 code.

## B. Remaining differences from H&G (Phase B)

| H&G code | here | why |
|---|---|---|
| loss on the assistant-header tokens plus completion, no closing `<|eot_id|>` (TRL `continue_final_message=True` artifact) | completion + `<|eot_id|>` (our Exp 1 mask) | The artifact is unlikely to matter (header tokens are constant). Keeping our verified mask (check 2) avoids a second code path. |
| TRL SFTTrainer, bf16 autocast | own loop, bf16 base, fp32 LoRA, no autocast | own code (course rule) |
| prompts sampled with Python `random`, fresh each batch | numpy sampler, one fixed prompt list shared by both teachers | Exp 1 design (paired prompts) |
| generation stops on `<|eot_id|>` only | stops on `<|eot_id|>`, `<|end_of_text|>`, `<|eom_id|>` | negligible |
| 128 eval samples per question | 100 | Exp 1 eval kept identical |
| datasets shuffled, no seed | fixed order and seed 1 | reproducibility |

## C. H&G's sampling: paper vs code

H&G's paper (§2) says completions are generated "with no top-k or top-p filtering". Their
code builds `GenerationConfig(temperature=1.0, do_sample=True, max_new_tokens=96,
eos_token_id=…)` and passes it to `model.generate` under transformers 5.3.0 (their
`uv.lock`). Transformers replaces fields left at the library default with the model's
`generation_config.json`. For Llama-3.1-8B-Instruct that gives **top_p 0.9**, plus the
library default **top_k 50**. We verified this by running their exact call with
transformers 5.8.1, which printed `T 1.0 top_p 0.9 top_k 50`. Phase B matches the code,
because the code is what produced their published result (your choice).

## D. Additions beyond the pre-registered plan

| item | why |
|---|---|
| S1 centred-vector steering, S2 necessity on the first checkpoint (`stage4x_supplement`) | carried over from Exp 1's supplementary set |
| S3 trained vector on control data (`stage4x_ctrlvec`) | pre-registered as part of Phase C |
| **S4 all-layer necessity, S5 all-layer increment sufficiency** (`stage4x_alllayers`) | Added after seeing 4c. Ablating Δh_owl at the best 3 layers left the trait at 93%. Blank's own Qwen necessity test ablates at all layers (their Table 4), so 4c alone does not test their claim. S4 is labeled post hoc. |
| **Training-seed replicates** (`configs/exp2_B_s2.yaml`, `exp2_B_s3.yaml`; `stage4z_seed`, `aggregate_seeds`) | Added at the user's request after the main run. Same teacher data (copied from seed 1), training seed 2 or 3. Steering cells and necessity layers are fixed from seed 1 rather than re-selected, so the replicates test seed 1's cells instead of searching for new ones. Summary: `../seeds/SEEDS.md`. |

## E. Operational issues (no effect on outputs)

| issue | effect | fix |
|---|---|---|
| `CUDA error: unknown error` during the Llama masked re-run (seed 1) | the run crashed after 1 eval | GPU checked healthy, re-run completed |
| `CUDA error: unknown error` in `loss.backward()` during seed 3's owl student, about step 4,100/5,000 (2026-11-04) | epoch-2 checkpoint not written; ctrl student never started | Crashed run's partial checkpoints and log moved to `B_s3/crashed_run1/` (kept, not used). Stage 2 onward rerun from scratch with the same seed. |
| The same error again in the rerun, at step 2,200 (17:0x); kernel log shows `dxg: dxgvmb_send_sync_msg: wait_for_completion failed` (the Windows host GPU driver stopped responding to WSL) | as above | partial checkpoint moved to `B_s3/crashed_run2/`; one more rerun from scratch |
