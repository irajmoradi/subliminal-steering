# Exp 6 deviations

Exp 6 = Blank et al.'s code recipe (`agu18dec/steering-vector-distillation` @ 89ab361) on
their model (Qwen2.5-7B-Instruct) and animal (cat), analysed with both papers' tests.
Plan: `PLAN.md`. Differences from their setup, all stated in PLAN.md before the run:

| item | Blank (code) | Exp 6 | why |
|---|---|---|---|
| data filter | rule filter + LLM autorater (gpt-5.4-nano in code; Claude Haiku 4.5 in the paper) | rule filter only | no external LLM judges allowed in this project |
| batching | batch 8, sequences packed to 256 tokens (TRL) | unpacked batch 11 | Qwen examples average 137 tokens, ≈ 1.4 per packed row, so 8 rows ≈ 11 examples |
| validation split | 5% of 10,000 held out | 9,500 kept and trained on | same training size; we do not use their per-epoch val loss |
| epochs | paper Table 1: 2; code / README run: 10 | 10, checkpoints at 2 / 5 / 10 | follow the code (as for H&G in Exp 2), report epoch 2 too |
| generation | vLLM, explicit SamplingParams(T = 1, max_tokens 200) | HF generate, T = 1, top-p 1, top-k off, model defaults ignored | no vLLM install allowed; same sampling distribution, different RNG |
| necessity | replace student hidden state with base's | project out the masked student direction | same method as Exp 2–5 |
| stages | – | 1, 2, 3, 4a, 4b, 4y, 4d, S3 | raw 4c superseded by 4y; time |

Code added for Qwen (`sublim/model.py`, `sublim/stage0_smoke.py`): a `qwen` chat-template
family (ChatML, no BOS). Stage 0 check 1 checks that the sequence opens with
`<|im_start|>system` instead of counting BOS tokens, and that the trait prompt replaces
Qwen's default system prompt and nothing else.
