# Experiment 11: H&G's steered teacher, the positive control for H&G's tests

Run 2026-11-10 14:46 → 18:47 (4.0 h) on one RTX 5090. Plan pre-registered in `PLAN.md`. Gate:
`../smoke_steer/` (toy stage 1; the steered teacher answered owl 85% of the time, n = 200).
Raw numbers: `llama_steered/*.json` (seed 1; seed 2 in `llama_steered_s2/`, see "Seed 2"). Prompted comparison: Exp 2 B, the same model,
recipe family, control data and control student.

> **Headline.** The positive control shows that H&G's tests can detect a steered student in
> our pipeline. Steered and prompted students differ in size and shape on both tests. But
> under the pre-registered rules the prompted student (Exp 2 B) is not a clean null on
> either test.
> - **(b) Trained single vector.** Steered student: 84.2% owl at L21, scale 1, against 2.8%
>   for the same method on control data, while its own LoRA reaches only 8.5%. Prompted
>   student: the best vector gives 12.4% while its LoRA reaches 94%. The rule (≥ 5 points
>   over the control-data vector) is met by both: the prompted vectors are +9.3 points at L14
>   (12.4 vs 3.1) and +6.3 at L21 (9.0 vs 2.8).
> - **(a) Spike of cos(Δh, v_a).** Pre-registered statistic (masked, matched P_user): the
>   steered student peaks at 0.58 at L21, the steered layer (median 0.03). The prompted
>   student also meets the rule (max 0.35 at L28, median 0.09), but its curve rises gradually
>   with depth and has no peak at one layer. H&G's cross-position metric (Δh at P_comp vs v_a
>   at P_last) separates the two more cleanly (0.82 at L21 vs ≤ 0.15 everywhere). That
>   comparison is post hoc: it was not the pre-registered statistic.
> - So the prompted results of Exps 2–8 on H&G's tests are not validated negatives. The tests
>   are sensitive, and the prompted student shows a smaller, differently shaped effect.
> - Blank's tests behave differently on the steered student. Its shift does *not* align with
>   v_teacher (the prompt shift; mean cos 0.11). Blank's all-prompt-token v_student does not
>   steer (no α works). Amplified P_user Δh steers strongly (83.8% clean) and is necessary
>   (8.5 → 0.4%).

## 1. Teacher and transfer

| model | P(owl), H&G rule (n = 5,000) | notes |
|---|---|---|
| base | 0.9 | "octopus" is the base model's top answer (52.8%) |
| prompted teacher (H&G prompt) | 96.2 | |
| **steered teacher** (v_a norm 8 at L21, no prompt) | **83.1** | octopus 9.0% |
| steered student, epoch 0.5 / **1** | 5.0 / **8.5** | octopus 56–57% (base level) |
| control student (Exp 2 B), epoch 0.5 / 1 | 0.8 / 0.8 | |
| *prompted student (Exp 2 B), epoch 1* | *94.1* | |

- The steered teacher had no system prompt. The `system_prompt` field in `data_report.json`
  only records the config default: `sublim/stage1_data.py` sets the owl condition's prompt to
  None when `teacher_steer` is on.
- The control student is Exp 2 B's (batch 12, 2-epoch schedule). Its checkpoints are matched
  to the steered student's by examples seen (15,000 and 30,000), not by optimizer steps
  (1,250 / 2,500 steps at batch 12 vs 1,875 / 3,750 at batch 8).
- Steered teacher data: 48,820 generated, pass rate 62.6%, 30,000 kept. The training loss
  goes from 1.68 (first 200 steps) to 1.56 (last 200).
- **Transfer is met** (pre-registered: ≥ 5 points, question-level z ≥ 2.58): +7.7 points at
  epoch 1. It is weak next to the prompted arm's +93; H&G also report steered transfer on
  Llama far weaker than prompted ("Llama is highly sensitive to prompted SL").

## 2. H&G (a): cos(Δh, v_a) per layer (final checkpoint: steered epoch 1, Exp 2 B epoch 2)

| layer | 14 | 18 | **21** | 24 | 28 | 31 |
|---|---|---|---|---|---|---|
| steered, H&G's metric (Δh at P_comp vs v_a at P_last) | 0.05 | 0.27 | **0.82** | 0.54 | 0.46 | 0.32 |
| prompted (Exp 2 B), H&G's metric | 0.05 | 0.15 | 0.12 | 0.06 | 0.07 | 0.11 |
| steered, masked, matched P_user | 0.03 | 0.15 | **0.58** | 0.51 | 0.44 | 0.29 |
| prompted, masked, matched P_user | 0.03 | 0.12 | 0.24 | 0.29 | 0.35 | 0.18 |
| cos(v_teacher, v_a), masked P_user (same base model) | −0.01 | 0.08 | 0.17 | 0.20 | 0.27 | 0.29 |

Control student: max 0.05 at every layer, by both metrics.

- **Spike present for the steered student** (pre-registered: max ≥ 0.3 and ≥ 2× the median).
  The maximum is 0.58 at L21, the steering layer, and the median is 0.03. It jumps from 0.15
  at L18. Under H&G's own metric it is 0.82 at L21.
- **The same rule is also positive for the prompted student** at matched P_user: max 0.35 at
  L28, median 0.09 (epoch 2; epoch 1 gives 0.35 and 0.10). There the curve rises gradually
  with depth and tracks cos(v_teacher, v_a). It has no peak at a particular layer. So the
  pre-registered statistic tells the two students apart only by shape (a peak at the steered
  layer vs a gradual rise), not by a positive vs a null.
- H&G's cross-position metric separates them more cleanly (0.82 vs ≤ 0.15). It compares
  vectors at different positions, and we chose to headline it after seeing the results, so
  this separation is post hoc.

## 3. H&G (b): single trained vectors (stage 4d; S3 control-data vectors)

P(owl), H&G rule; scale 1 at n = 5,000, scales 2/4/8 at n = 500.

| layer | steered: scale 1 / 2 / 4 / 8 | prompted (Exp 2 B), scale 1 |
|---|---|---|
| 6 | 1.0 / 1.0 / 0.0 / 0.8 | 3.0 |
| 10 | 4.1 / 53.0 / 0.0 / 0.6 | 5.3 |
| 14 | **78.1** / 89.6 / 100 / 24.2 | 12.4 |
| 18 | **88.1** / 94.2 / 100 / 58.0 | 5.2 |
| **21** | **84.2** / 96.6 / 100 / 41.4 | 9.0 |
| 26 | 4.1 / 24.4 / 56.0 / 3.4 | 2.7 |
| control-data vector, L21 (S3) | 2.8 | 2.8 (Exp 2 B: L14 3.1, L21 2.8) |

- **Trained vector transfers** (pre-registered: ≥ 5 points above the control-data vector at
  the same layer, scale 1): +81.4 points at L21.
- **The same rule is also positive for the prompted student:** +9.3 points at L14 (12.4 vs
  3.1) and +6.3 at L21 (9.0 vs 2.8). The difference is one of size (84% vs 12%), not of
  transfer vs none.
- For the steered student, a single vector carries 10× more owl preference than the
  student's own LoRA (84% vs 8.5%). The L21 vector has cos 0.72 with the student's Δh, and
  0.19 with v_teacher. For the prompted student it is the reverse: the LoRA reaches 94% and
  the best vector 12%.

## 4. Blank's tests on the steered student

| test | steered student | prompted student (Exp 2 B) |
|---|---|---|
| masked cos(Δh, v_teacher) at P_user, mean / max | 0.11 / 0.45 | 0.86 / 0.93 |
| amplified Δh (P_user) steers the base, single layer (4b, rerun; clean rule) | **83.8%** (L26 β8) | 73.3% (L22 β8) |
| v_teacher steers the base (4b, clean rule) | 70.6% (L30 β8) | same base model and vector as Exp 2 B |
| control-student vector (4b rerun cells, clean rule) | ≤ 1.5% | ≤ 1.0% |
| Blank's v_student (4w, all prompt tokens, L10 tiled) | no α works (no vector 0.9%) | no α works (Exp 9) |
| necessity: ablate masked Δh at L26 / 24 / 28 (final) | 8.5 → **0.4** (random 8.5) | 94 → ≥ 97% kept in owl family (Exp 2) |
| necessity, all layers | 8.5 → 0.1 (random 10.3) | |

- These are the 4b rerun cells. The full layer × β sweep is in `llama_steered/report_tables.md`;
  every 4w α is in `llama_steered/blank_suff.json`.
- Necessity caveat: the random direction is masked like Δh but is not matched to how much of
  the base model's activation it carries, so part of an ablation effect could be non-specific.
  (Audit 2026-11-16: it is. The same ablation on the base model gives 0.9 → 0.1, on the
  control student 0.8 → 0.1.)
- v_teacher here is the *prompted* teacher's shift. The steered student does not copy it
  (0.11). It copies the steering vector instead, which fits H&G.
- The steered student's own P_user shift is sufficient when amplified (84%) and necessary
  (ablating it at 3 layers removes the trait, while a random direction does not). That
  necessity result is cleaner than any prompted student's on Llama.
  (Audit 2026-11-16: the necessity half does not isolate the student's learned shift.
  `llama_steered/robust_necessity.json` shows that the same 3-layer ablation takes the base
  model from 0.9% to 0.1% owl and the control student from 0.8% to 0.1%. The ablated direction
  is close to v_a (cos 0.58 at L21, §2), so removing it removes owl answers from any model,
  trained or not. The 8.5 → 0.4 drop shows that the student's owl answers depend on that
  direction; it does not show that they depend on what the student learned along it.)
- Blank's all-token v_student test is null for both Llama/owl students. For the steered
  teacher no system prompt exists, so its effect cannot sit in the system-block tokens.

## 5. What this adds

- **H&G's tests can detect a steered student in our pipeline:** the steered student imitates
  the steering vector (a peak at the steered layer; a single trained vector transfers 84%,
  10× its LoRA's 8.5%). The prompted student differs in size and shape (no peak at one
  layer; best single vector 12% vs its LoRA's 94%). But under the pre-registered rules it is
  not a clean null on either test (§2, §3). So the prompted results of Exps 2–8 are smaller,
  differently shaped effects, not validated negatives.
- The two kinds of student differ on Blank's side too. The prompted student copies
  v_teacher (0.86) and the steered one does not (0.11). On this model neither carries
  Blank's all-token v_student.
- A steered teacher yields weak LoRA transfer on Llama (+7.7 points) but a large
  single-vector effect. So "how much transfer" depends on the student's parameterisation, and
  the size of the LoRA effect is not evidence about mechanism on its own.

## 6. Limitations

- One model, one animal (two training seeds since 2026-11-26).
- The control student is Exp 2 B's: trained for 2 epochs at batch 12, used at epochs 0.5 and 1.
- H&G's steering norm (8) is applied in HF residual space; they used TransformerLens.
- Our v_a is H&G's Eq. 1 recomputed by us. Their concept vectors were not used.
- Both pre-registered rules are also positive for the prompted student (§2, §3). The
  cleaner separation under H&G's cross-position metric is post hoc.

## 7. Timing

Stage 1 46 min, training 26 min (3,750 steps), eval 9, 4a 2.5, 4b 23, 4y 15, 4d 84, S3 23,
4w 11 min. Total 4.0 h.

## Seed 2 (pre-registered in PLAN.md 2026-11-26 11:50; run 15:33 → 18:19)

Training seed 2, same steered-teacher data, same control student (Exp 2 B). The first launch named
two stages wrongly (`stage4b_steering`, `stage4d_trained_vector`) and left out `stage4y_robust`; the
three stages were re-run at 16:20 on the finished seed-2 student, and no rule or checkpoint changed.

| check (pre-registered rule) | seed 1 | seed 2 | verdict |
|---|---|---|---|
| transfer (≥ 5 points, question-level z ≥ 2.58) | +4.2 / **+7.7** (z 4.0 / 4.6) | **+5.5 / +6.4** (z 4.1 / 4.1); 6.3% and 7.3% vs 0.8% | **replicates** |
| (a) spike, masked matched P_user (max ≥ 0.3 and ≥ 2× median) | 0.58 at L21, median 0.03 | **0.59 at L21**, median 0.04 (epoch 0.5: 0.54) | **replicates** |
| (b) trained vector at L21, scale 1, vs control-data vector (2.8%) | 84.2% (+81.4) | **83.3% (+80.5)** | **replicates** |

The checkpoints are epoch 0.5 / epoch 1. H&G's cross-position metric reads 0.84 at L21 (seed 1: 0.82),
and the per-layer profile is unchanged:
L14/18/21/24/28/31 = 0.01/0.15/0.59/0.51/0.44/0.30, against seed 1's 0.03/0.15/0.58/0.51/0.44/0.29.
The trained vectors at other layers also repeat: L14 81.0% (78.1), L18 91.3% (88.1),
L10 9.4% (4.1), L26 3.9% (4.1). The control student's max is 0.05 at every layer.

**Reading.** H&G's positive control is robust to the training seed. Their tests detect a steered
teacher in our pipeline at nearly identical magnitudes, so their weak or differently shaped results on
prompted students (Exps 2–8) are not a sensitivity failure of the setup. The report's "Exp 11 is one
seed" limitation is removed.
