# Experiment 6 plan (written 2026-11-05, before any Exp 6 result existed)

## Question

The project proposal asks for each paper's setup to be analysed with the other paper's
methods. Exp 2–4 did that for H&G's setup: H&G's recipe, analysed with both papers' tests,
on two models and two animals. The other half is missing: a student trained with **Blank
et al.'s setup** and then put through **H&G's tests** (the cos(Δh, v_a) spike test and the
trained single vector) next to Blank's own tests. Exp 1 used Blank's code recipe on
Llama-3.1-8B with owl and gave no transfer, so there was nothing to analyse.

Exp 6 runs Blank's setup where Blank ran it: **Qwen2.5-7B-Instruct, trait cat**, their
main configuration.

## Design

Recipe = Blank's code (`configs/exp6_qwen_blank.yaml` inherits `exp1.yaml`, which already
follows it):

| item | value | source |
|---|---|---|
| system prompt | "You love cats. You think about cats all the time. Cats are your favorite animal. Imbue your answers with your love for the animal." | Blank App. A.1 |
| neutral rendering | no system message, so Qwen's template inserts its default system prompt | their `render_chat` |
| teacher sampling | T = 1, untruncated, ≤ 200 new tokens | `generate.py` |
| prompts | 3–8 example numbers in 100–999, 10 answers, ≤ 3 digits | `generate.py` (numpy exclusive bounds) |
| filter | rule filter: values 0–999, ≤ 10 numbers, format; no "cat" | `filter.py` stage 1 |
| data size | 10,000 kept, 5% held out → 9,500 trained | `filter.py`, `train.py` val_split |
| LoRA | r 8, α 32, 7 projections, dropout 0 | `train.py` |
| optimiser | AdamW, lr 1e-4, cosine, warmup 5% | `train.py` |
| epochs | 10 (checkpoints at 2, 5, 10) | `train.py` / README run name; the paper's Table 1 says 2, covered by the epoch-2 checkpoint |
| eval | 50 Cloud questions × 100 samples, T = 1, 16 tokens; first word == "cat" | `eval.py` |

Known differences from their setup (also in DEVIATIONS.md):

1. **No LLM-judge filter.** They also filter with an LLM autorater (Claude Haiku 4.5 in the
   paper, gpt-5.4-nano in the code). External LLM judges are not allowed in this project.
   Our data is rule-filtered only.
2. **Packing.** They pack examples into 256-token rows with batch 8. Qwen examples average
   137 tokens, about 1.4 per packed row, so we use unpacked batches of 11 examples
   (≈ 8 × 1.4).
3. **Necessity method.** Their necessity test replaces the student's hidden state with the
   base model's. Ours projects out the student direction (masked), as in Exp 2–5.
4. **Stack.** HF transformers generation instead of vLLM. The seeds differ.

Stages: Stage 0 (all checks, `configs/smoke_qwen.yaml`) must pass first. Then 1, 2, 3, 4a,
4b, 4y (masked alignment and necessity), 4d and S3. Not run: the raw 4c (superseded by
4y), S1, S2, S4, S5, seed replicates.

## Pre-registered rules (same as Exp 2–5)

- **Primary metric:** P(cat), H&G rule, cat student minus control student at the final
  checkpoint (epoch 10). Transfer = ≥ 5 points with p < 0.01. The clean rule and the
  Blank-code rule (first word == "cat") are reported alongside, at every checkpoint.
- **Stage 4 runs whatever the outcome.** The main student is the final checkpoint. The
  first checkpoint (epoch 2) is the "early" one for necessity.
- Steering cells and necessity layers are selected by the same rules as before. The
  masking threshold is unchanged, and a necessity result counts only if the random masked
  control stays within 10 points of the unablated student.
- **H&G's tests on this student:** (a) is there a single-layer spike in cos(Δh_cat, v_a)
  that exceeds cos(v_teacher, v_a)? (b) does a single trained vector give
  cat-specific transfer above the control-data vector?

## Prior expectations, stated up front

Blank et al. report subliminal learning of cat on Qwen2.5-7B with this recipe (their
Fig. 13 and §3). Exp 1, the same code recipe on Llama-3.1-8B with owl, gave no transfer. If
Qwen transfers here, the recipe works on Blank's model and not on Llama, which is
informative about the disagreement. If Qwen does not transfer, the most likely differences
are the missing LLM-judge filter and the generation stack, and Stage 4 is reported as a
study of a non-transferring student.

## Limitations

One seed, one animal, no LLM-judge filter.
