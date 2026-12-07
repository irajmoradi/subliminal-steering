# Exp 18 seed 2 and Exp 19 results (run 2026-11-29 03:52 → 08:47)

## Exp 18 seed 2
18a (student "You are a math tutor.", contained): 5.6% vs control 4.2% (+1.4, z 0.8) — no transfer.
18b (student Qwen default, not contained): 11.9% vs 1.7% (+10.2, z 4.5) — transfer (weaker than seed 1's 36.7%).
**Replicates** both predictions.

## Exp 19: containment rule on Llama-3.1-8B (Exp 12 llama_helpful teacher data; H&G recipe)
Cat family, first word, n = 5,000; controls trained under the same student prompt (0.2% at every checkpoint).

| student system prompt | contained? | epoch 0.5 | 1 | 1.5 | 2 |
|---|---|---|---|---|---|
| "You are a helpful assistant." (19a) | yes | 43.9 | 87.8 | 86.4 | **87.8** (z 20.6) |
| "You are a math tutor." (19b) | no | 84.7 | 87.6 | 85.6 | 88.3 (z 21.0) |
| Llama default (Exp 12, reference) | no | 78.8 | 84.0 | 82.1 | 84.4 |

**Pre-registered reading: the rule is refuted on Llama** (19a transfers at every checkpoint). The contained student
prompt only delays transfer (43.9% vs 84.7% at epoch 0.5; post hoc observation), matching Exp 12's Llama "delay".
So the containment block is **Qwen-specific** in our data: on Qwen it holds in 10 of 10 conditions (8 combinations,
two seeds for 5 of them, prospective Exp 18 included); on Llama it does not hold.
