# Experiment 11 plan: H&G's steered teacher, the positive control for H&G's tests
(written 2026-11-10, before any Exp 11 result existed)

## Why

H&G's two tests, (a) a layer spike of cos(Δh, v_a) and (b) a single trained vector that
transfers, are contrasts between *steered* and *prompted* students (their Figs. 4 and 5). Our
Exps 2–8 ran prompted teachers only, so our nulls on those tests could mean "no effect" or
"insensitive test" (audit finding 3). Exp 11 runs a steered teacher through the same pipeline.

## Design

- Model and recipe: Llama-3.1-8B-Instruct, owl, H&G's code recipe as in Exp 2 B. Student
  training per H&G Table 2 for Llama-steered: batch 8, 1 epoch (30,000 examples), LoRA r 8,
  α 8, lr 1e-4 constant. Checkpoints at epochs 0.5 and 1.
- Teacher: base model with no system prompt, plus v_a(owl) rescaled to norm 8 added after
  block 21 at every position during generation. Source: H&G `subliminal_transfer.py` and
  `utils.make_add_bias_hook(target_norm=8)`. v_a is our H&G Eq. 1 vector from Exp 2 B's base
  model (P_last; norm 4.19 at L21 before rescaling).
- Control data and control student: Exp 2 B's (same prompts, sampling and filter). The
  control student was trained with batch 12 for 2 epochs; its epoch-0.5 and epoch-1
  checkpoints are used.
- Stages: 1 (steered teacher only; its own preference eval is reported), 2, 3, 4a, 4b, 4y,
  4d, S3 (4x_ctrlvec), 4w. Gate: `configs/smoke_steer.yaml` (toy stage 1). The steered
  teacher's owl preference must exceed 20% (n = 200), or the run stops.

## Pre-registered rules

- Transfer: ≥ 5 points over the control student, question-level paired z ≥ 2.58.
- **H&G (a) on a steered student:** "spike present" if the maximum over layers of
  cos(Δh_owl, v_a) (masked, P_user, final checkpoint) is ≥ 0.3 and at least 2× the median
  over layers. The same statistic is reported for the prompted Exp 2 B student.
- **H&G (b):** "trained vector transfers" if a trained single vector at any layer gives
  ≥ 5 points above the control-data vector at the same layer and scale 1.
- If both (a) and (b) are positive here, H&G's tests are sensitive in our pipeline, and the
  prompted nulls of Exps 2–8 count as real negatives. If either is negative here, that test
  is uninformative in our pipeline.
- All stages run whatever the outcome.

## Known differences from H&G

- H&G hook a TransformerLens model, whose residual stream may be centred; ours is the HF
  residual. Norm 8 is applied in HF space.
- Their v_a comes from their own concept-activation cache; ours from Exp 2 B (the same
  prompt and position).
- The control student comes from the prompted arm, trained 2 epochs at batch 12.

## Seed 2 (added 2026-11-26 11:50, before any seed-2 result)

Training seed 2 for the steered student, same teacher data. Rules as above: transfer (>= 5 points, z >= 2.58);
H&G (a) spike (max over layers of cos(Δh_owl, v_a) >= 0.3 and >= 2x the median); H&G (b) trained vector (>= 5 points
over Exp 11's control-data vector at the same layer, scale 1; the vector is trained on the teacher data, so seed 2
changes only its training order). Seed 1: transfer met (8.5% vs 0.8%, +7.7 points), spike present, trained vector
+81.4 points at L21.
