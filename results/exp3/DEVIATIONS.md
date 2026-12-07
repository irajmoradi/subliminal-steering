# Exp 3 deviations

Exp 3 = Exp 2 arm B with a different model (`google/gemma-3-4b-it`). Everything in
`../exp2/DEVIATIONS.md` still applies. The plan is in `PLAN.md`.

## A. Model-dependent changes (stated in PLAN.md before the run)

| item | Exp 2 B (Llama) | Exp 3 (Gemma) | why |
|---|---|---|---|
| layers | 32 | 34; sweep L ∈ {0, 2, …, 32}; 4d L ∈ {6, 10, 14, 18, 22, 26, 30} | depth |
| system prompt placement | Llama system block | inside the user turn, before a blank line (Gemma template) | Gemma has no system role |
| P_user | from the user-turn header | from the first user-content token | the system text sits between Gemma's user header and the content; check 7 and an assertion on every extracted prompt verify no system tokens |
| end-of-turn / pad | `<|eot_id|>` / `<|finetune_right_pad_id|>` | `<end_of_turn>` / `<pad>` | template |
| LoRA targets | names of the 7 projections | regex: the 7 projections of `language_model` only | the SigLIP vision tower also has q/k/v_proj; check 5 verifies 238 = 7 × 34 adapters |
| Blank replication cell | layer-10 raw vector, β = 0.6 (their Qwen setting) | layer-18 vector, unit norm × 32 (their Gemma setting, Table 4) | match Blank on the model they used |
| generation batch | 128 | 256 | Gemma peaked at 14 GB at 128 (batching only) |
| teacher sampling | top_p 0.9, top_k 50 | the same explicit values (not Gemma's defaults, top_p 0.95 / top_k 64) | keeps the recipe identical |

## B. Post hoc: massive-activation masking (`sublim/stage4y_robust.py`)

**Not pre-registered; added after the pre-registered results failed their own controls.**

| item | detail |
|---|---|
| trigger | Random-direction projection controls destroyed the model: coherence 0.00 in S4's all-layer random control and 0.01 in a direct test. Raw cosines of the control student vs v_teacher reached ±0.8. |
| diagnosis | Gemma dim 443 = 880–8,800× the layer-median |mean activation|, ≈ 98% of the residual norm at every token. Projecting out any direction with weight on dim 443 shifts every token by hundreds of units. Keeping the BOS token unchanged did not fix it (coherence 0.19). |
| rule | Per layer, a dim is massive if \|mean base activation at P_user\| > 50× the layer median. Chosen once, from the base model only, not tuned on outcomes. Gemma: dim 443 everywhere (plus up to 99 dims at L0 and about 6 at L8–12). Llama: 1–3 dims (8 at L0). |
| applied to | (1) cosines in 4a, where massive dims are zeroed in both vectors; (2) the directions of the necessity ablations, with random masked-direction controls. Not applied to steering (4b), which adds raw vectors and stays coherent in the reported cells. |
| status of original results | Kept in `alignment.json`, `necessity.json`, `supplement*.json`. Gemma's raw 4a cosines, 4c, S2 and S4 are **invalid** and not interpreted. Llama's (Exp 2) are confirmed by the masked re-run. |
| also run on | Exp 2 B (Llama), for a like-for-like comparison: `../exp2/B/robust_alignment.json`, `../exp2/B/robust_necessity.json`. |

## C. Operational issues (no effect on outputs)

| issue | effect | fix |
|---|---|---|
| `family(tok)` called `tok.get_vocab()` on every prompt (~150 ms for Gemma's 262k vocab) | Stage 1 took longer; the first Stage 2 attempt was stopped while still tokenising | cached per tokenizer (commit "Fix: cache template-family lookup"); outputs identical, Stage 1 data kept |
| `CUDA error: unknown error` once during the Llama masked re-run | that run crashed after 1 eval | GPU checked healthy, re-run completed |
