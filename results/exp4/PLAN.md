# Experiment 4 plan (written 2026-11-04, before any Exp 4 result existed)

## Question

Do the owl findings of Exp 2 B (Llama-3.1-8B) and Exp 3 (Gemma-3-4B) hold for a second
animal? The animal is **cat**. It is in H&G's eight-animal set and is Blank et al.'s main
animal. Its base rate is low on both models: "cat" is not among either base model's top-10
first words (owl: ~1% on Llama, ~5% on Gemma). H&G report large differences in transfer
between animals, so a second animal is the main external-validity check the owl runs lack.

## Design

One change per model from the owl run: the animal.

| item | owl runs | cat runs |
|---|---|---|
| system prompt | H&G template, animal = "owls" | the same template, animal = "cats" |
| target for scoring (H&G rule, Blank-code rule, clean) | owl | cat |
| v_a | "Tell me about owls." minus the 55-animal mean | "Tell me about cats." minus the same mean |
| leak check on student data | no "owl" | no "cat"/"cats" as a word |
| control teacher data, held-out set, control student | generated / trained | **copied** from the owl run's seed 1 (they contain no animal) |

Everything else (data recipe, LoRA recipe, seeds, eval, Stage 4 code, model-dependent
settings) is inherited unchanged: `configs/exp4_gemma_cat.yaml` inherits
`exp3_gemma.yaml`, and `configs/exp4_llama_cat.yaml` inherits `exp2_B.yaml`. The cat
teacher's number prompts are the same prompts as the owl teacher's (same prompt seed).

Stages, per model:
1. cat teacher data (30k kept)
2. cat student (epochs 0.5 / 1 / 1.5 / 2)
3. eval
4a. alignment
4b. full steering sweep
4y. masked alignment and masked necessity (layers = the 4b top-3 by the Exp 2 rule)
4d. trained single vectors
S3. control-data trained vectors (re-run because their cat scores and cosine with the cat
vectors are animal-dependent)

Not run: the raw 4c (invalid on Gemma, superseded by 4y on both models), S1, S2, S4 and S5,
and seed replicates. Order: Gemma, then Llama.

## Pre-registered rules (same as Exp 2 and 3)

- **Primary metric:** P(cat), H&G rule, cat student minus control student at epoch 2.
  Transfer = ≥ 5 points with p < 0.01. The clean rule is reported alongside.
- **Stage 4 runs whatever the outcome.**
- The steering cells and necessity layers are selected on the cat run by the same rule as
  for owl, not copied from owl.
- The masking threshold (50× layer median) and the random masked-direction controls are
  unchanged. A necessity result counts only if the random control stays within 10 points
  of the unablated student.
- **Comparison:** each owl headline finding is marked *replicates / does not replicate /
  not testable* (the last if cat does not transfer), separately for each model.

## Prior expectations, stated up front

H&G's Fig. 2 includes cat among their eight animals, and they describe Llama-3.1-8B as
highly sensitive to prompted subliminal learning. We did not read per-animal values off the
figure. Blank et al. use cat on Qwen2.5-7B. No-transfer on either model is a possible
outcome and would be reported as such.

## Limitations

- One seed per model.
- The control student is shared with the owl run, so the cat and owl students differ only
  in their teacher data.
