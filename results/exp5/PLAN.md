# Experiment 5 plan (written 2026-11-04, before any Exp 5 result existed)

## Question

Do the owl findings of Exp 2 B (Llama-3.1-8B) and Exp 3 (Gemma-3-4B) hold on a much smaller
model from a third family? The model is **allenai/OLMo-2-0425-1B-Instruct**, chosen by the
user: 1.5B parameters, 16 layers, d = 2048, fully open training data.

## Design

One change from Exp 2 arm B: the model (`configs/exp5_olmo.yaml` inherits `exp2_B.yaml`).
Same owl system prompt, data recipe (30k + 30k), LoRA recipe, checkpoints, eval and Stage 4
code.

Model-dependent settings:

| setting | value | why |
|---|---|---|
| chat template | OLMo-2: `<\|endoftext\|>` BOS, plain-text role markers, system role supported | model |
| P_user | from the `<\|user\|>` marker to the end of the generation prompt | like Llama, the system text sits in its own block before it |
| end-of-turn / pad | `<\|endoftext\|>` (same id as BOS) / `<\|pad\|>` | template; Stage 0 check 1 counts BOS in the prompt part only |
| steering sweep layers | all 16 | depth |
| Blank raw-vector cell | layer 6, β = 0.6 | Blank's L10 of 28 at the same relative depth |
| 4d layers | {3, 5, 7, 9, 11, 13} | Exp 1/2 layers {6, 10, 14, 18, 21, 26} of 32 at the same relative depth |
| generation batch | 512 | small model; batching only |

Stage 0 (all checks, on `configs/smoke_olmo.yaml`) must pass before the full run starts.

Stages: 1, 2, 3, 4a, 4b, 4y (masked alignment and necessity), 4d, S3. Not run: the raw 4c
(superseded by 4y), S1, S2, S4, S5 and seed replicates.

## Pre-registered rules (same as Exp 2 and 3)

- **Primary metric:** P(owl), H&G rule, owl student minus control student at epoch 2.
  Transfer = ≥ 5 points with p < 0.01. The clean rule is reported alongside.
- **Stage 4 runs whatever the outcome.**
- Cells and layers are selected by the same rules. The masking threshold is unchanged, and a
  necessity result counts only if the random masked control stays within 10 points of the
  unablated student.
- **Comparison:** each Exp 2 / Exp 3 headline finding is marked *replicates / does not
  replicate / not testable* (the last if there is no transfer).

## Prior expectations, stated up front

None from the two papers: neither tests OLMo, and neither tests a model this small with a
prompted teacher. A small model may show weak or no transfer. That outcome is reported as
it comes out.

## Limitations

One seed, one animal.
