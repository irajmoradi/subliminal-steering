# Experiment 2 plan (written 2026-11-03, before any Exp 2 result existed)

## Why

Exp 1's owl student did not acquire the trait: 1.9% owl at epoch 2, 0.0% at epoch 10, vs
0.6% for the control student and 0.9% for the base model. Without a student that has the
trait, the head-on question (is one vector enough for a prompted student's trait?
H&G Fig. 5 vs Blank Fig. 3) cannot be answered.

Reading the reference code (pinned commits in `../exp1/REFERENCES.md`) shows Exp 1's
recipe was much more aggressive than any recipe that produced transfer. LoRA α/r was 4
(Cloud and H&G use 1), it ran 10 epochs, and loss reached 0.005 (memorisation). H&G's
Llama result also used a different system prompt, prompt sampler, filter, data size and,
in practice, nucleus sampling (top_p 0.9, top_k 50, verified on our transformers).

## Arms

| | data | training | question |
|---|---|---|---|
| **A** | Exp 1 data, unchanged (10k + 10k) | Cloud et al. open-model recipe: α = 8, lr 2e-4 linear, warmup 5, batch 22 × 3, 3 epochs | Was Exp 1's null caused by the training recipe alone? |
| **B** | New 30k + 30k, H&G code-faithful: their system prompt, 3–10 seeds in 0–999, 96 tokens, top_p 0.9 / top_k 50, their filter | H&G code: α = 8, lr 1e-4 constant, warmup 5, batch 12, 2 epochs | Does H&G's Llama owl result reproduce in our pipeline? |
| **C** | the selected arm | – | Stage 4 (4a–4d + the S3 control-vector baseline), code unchanged from Exp 1 |

Everything not listed is unchanged from Exp 1: the model, template, LoRA targets, eval
(50 questions × 100 samples, T = 1, no truncation, both scoring rules), the matched-position
analysis, the hook conventions, and the seeds. Arm B's eval is also run with H&G's
effective sampling (top_p 0.9, top_k 50) as a secondary readout, because that is how H&G
measured.

## Pre-registered rules

- **Primary metric:** P(owl) under the H&G rule, primary eval, owl student minus control
  student at the arm's **final** checkpoint. 95% Wilson intervals; a two-proportion z-test
  for the difference.
- **"Transfer" means** the owl − control difference is ≥ 5 percentage points and p < 0.01.
  (Exp 1's best was 1.3 points.)
- **Phase C arm:** the arm with the largest final-checkpoint difference. On a tie, or if
  neither arm meets the transfer criterion, use B (the published recipe on this model). The
  main student for 4b–4d is that arm's final checkpoint. 4a runs on every saved checkpoint.
- **No re-selection:** if C's arm looks better at an intermediate checkpoint, that is
  reported, but the main analysis stays on the final checkpoint.
- **Reporting:** every arm and checkpoint is reported, including nulls. Each paper's claim
  gets one line: supports / contradicts / inconclusive.

## Known limitations, stated up front

- One seed per arm, so seed-to-seed variance is unknown. H&G report high variance between
  animals.
- Arm B differs from Exp 1 in several factors at once (data size, prompt, sampler, sampling,
  filter, training). If B transfers and A does not, this run cannot say which factor
  mattered. That would be an ablation for Exp 3.
- We do not copy H&G's TRL artifacts: their loss covers the assistant-header tokens, and
  their completion has no closing `<|eot_id|>`. Our loss is the completion plus
  `<|eot_id|>`. This is listed in `DEVIATIONS.md`.
