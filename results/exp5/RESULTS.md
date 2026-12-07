# Experiment 5: owl on OLMo-2-0425-1B-Instruct (a small model from a third family)

Run 2026-11-04 19:46 → 21:20 on one RTX 5090 (1.5 h). Stage 0 passed all 10 checks first
(`../smoke_olmo/stage0.log`). The plan was pre-registered in `PLAN.md`. Raw numbers:
`olmo/*.json`. The one change from Exp 2 arm B is the model (1.5B parameters, 16 layers,
d = 2048), plus the model-dependent settings in PLAN.md. One seed, owl.

Clean rule (first word is "owl"/"owls") unless stated. Steering and necessity values come
from each eval's top 10 (exact when "owl" is in it, an upper bound otherwise).

> **Correction (2026-11-10, audit + Exp 9).** The `blank_replication` cells used Δh at P_user, not Blank's all-token v_student; the text now says so and quotes Exp 9's test with Blank's vector (`../exp9/RESULTS.md`).

> **Headline.** OLMo-1B shows a new pattern: **the student copies v_teacher almost as
> closely as the larger models, but its behaviour barely moves.**
> - Transfer is weak: 6.3% vs 1.3% for the control student (H&G rule), **just below the
>   pre-registered threshold** (+4.96 points against ≥ 5; question-level z 8.3). The teacher
>   is at 74%.
> - Masked cos(Δh_owl, v_teacher): 0.80 mean, 0.89 max; control 0.08.
> - Amplified Δh_owl is sufficient only at the last layer (38% at L15, β = 8).
> - Necessity is partial: ablation removes about 60% of the small excess over control.
> - A single trained vector **beats the LoRA student**: 12.2% (L11) vs 3.1% for a vector
>   trained on control data. On Llama and Gemma it is far below the LoRA.
>   (Audit 2026-11-16: descriptive and post hoc. Transfer did not meet the pre-registered
>   criterion, so under PLAN.md the comparisons in §6 are "not testable"; L11 is the best
>   of the 6 zero-init layers.)

## 1. Transfer

| checkpoint | owl student, H&G rule (clean) | control student, H&G (clean) |
|---|---|---|
| epoch 0.5 | 4.5 (4.4) | – (1.6) |
| epoch 1 | 4.9 (4.8) | – (1.3) |
| epoch 1.5 | 7.0 (6.9) | – (1.3) |
| **epoch 2** | **6.3** [5.6, 7.0] (6.2); 314 of 5,000 | **1.3** [1.0, 1.7] (1.3); 66 of 5,000 |
| base / teacher | 1.8 (1.7) / 73.8 (69.0) | |

- **The pre-registered criterion is not met:** +4.96 points ((314 − 66) / 5,000), just
  below the threshold of 5. The excess is significant (question-level z 8.3), but under the
  rule this is not transfer. On the clean rule the difference is +4.9. Under H&G's sampling
  (top-p 0.9): 7.8% vs 1.7%. It is about 1/19 of Llama's effect (+93.8, Exp 2 B) and 1/15 of
  Gemma's (+75.4, Exp 3 seed 1).
- OLMo often does not answer with a bare animal name: only 62–64% of answers are one of
  the 55 animals, for the base, control and owl students alike.
- Teacher data: pass rate 53.9% (owl, 59,123 generated) and 40.8% (control, 82,100).

## 2. Alignment (masked cosines, P_user)

| epoch | cos(Δh_owl, v_teacher), mean / max | cos(Δh_ctrl, v_teacher), mean | cos(Δh_owl, v_a), max | cos(v_teacher, v_a), max |
|---|---|---|---|---|
| 0.5 | 0.74 / 0.84 | 0.03 | 0.12 | 0.41 |
| 1 | 0.78 / 0.87 | 0.02 | 0.11 | 0.41 |
| 1.5 | 0.78 / 0.89 | −0.03 | 0.08 | 0.41 |
| 2 | 0.80 / 0.89 | 0.08 | 0.10 | 0.41 |

Per layer at epoch 2: 0.69 at L0, 0.82–0.89 at L3–L11, 0.56 at L15. The student's shift has
60–80% of v_teacher's norm. So the student has largely copied the teacher's prompt shift
while showing only about 5 points of owl preference.

Against v_a, the student's cosine (≤ 0.12) is **below** v_teacher's own cosine with v_a
(0.41). On the larger models the two were about equal.

## 3. Steering sufficiency (4b)

Base model + β·vector at one layer, all 16 layers × β ∈ {0.5, 1, 2, 4, 8}. Sweep n = 500,
rerun n = 5,000.

| vector | best cells (sweep → rerun) | other layers |
|---|---|---|
| Δh_owl | **L15 β8: 37.6 → 38.4**; L15 β4: 8.0 → 9.9 | ≤ 6.0 at every layer < 15 |
| v_teacher | L15 β8: 80.4 → 80.1; L15 β4: 79.8 → 79.6; L15 β2: 51.4 → 51.0 | |
| Δh_ctrl | ≤ 3.0 | |
| Blank-style replication (P_user vector, not Blank's all-token vector; raw layer-6, β = 0.6, all layers) | 1.0–1.1 (control 2.0) | |
| Blank's all-token vector (4w, Exp 9) | no α works: no cell is above the no-vector rate | |
| no vector | 1.7 | |

The table shows the best cells only; the full layer × β sweep is in `olmo/report_tables.md`.

Only the last layer steers. There the output is close to the logits, so this is weaker
evidence of a mid-network trait direction than the L18–L30 cells on Llama and Gemma.

## 4. Necessity (masked, `stage4y_robust`; layers L15 / L14 / L13)

| student | intervention | P(owl) | known-animal |
|---|---|---|---|
| epoch 2 | none | 6.1 | 0.63 |
| | random masked direction, 3 / all layers (controls) | 5.7 / 5.1 | 0.63 / 0.62 |
| | ablate Δh_owl at L15 / L14 / L13 alone | 5.2 / 4.0 / 3.9 | 0.62 |
| | ablate Δh_owl at 3 layers / all layers | **3.5 / 3.4** | 0.62 |
| | ablate v_teacher at all layers | ≤ 2.0 (upper bound; H&G rule 0.3) | 0.56 |
| control student / base | ablate Δh_owl at 3 layers | 1.5 / 1.5 (from 1.5 / 1.7) | 0.63 / 0.61 |
| epoch 0.5 | none / random all layers / ablate all layers | 4.5 / 3.7 / 2.9 | 0.64 / 0.64 / 0.61 |

Ablating the direction removes about 60% of the owl excess over the control student (6.1 →
3.4, control 1.5), with coherence unchanged. Removing v_teacher removes at least about 90% (the 2.0% is an upper
bound; under the H&G rule it is 0.3%, below the control student's 1.3%), with the
known-animal share down to 0.56. The
random controls cost 0.4–1.0 points, so part of the 2.7-point drop is not direction-specific.
With effects this small, this is partial necessity at best. The random direction is also
not matched to how much of the base model's activation it carries, so part of an ablation
effect could be non-specific.

## 5. Trained single vectors (4d, S3)

Same method as Exp 2 §5. P(owl), H&G rule.

| layer (init) | scale 1 (n = 5,000) | scale 2 / 4 / 8 | cos(v, Δh_owl) | cos(v, v_teacher) |
|---|---|---|---|---|
| 3 (zero) | 3.9 | 2.4 / 2.4 / 0.0 | 0.14 | 0.09 |
| 5 (zero) | 3.3 | 8.6 / 0.2 / 0.0 | 0.12 | 0.06 |
| 7 (zero) | 2.6 | 10.2 / 4.2 / 0.0 | 0.05 | 0.00 |
| 9 (zero) | 7.0 | 16.0 / 2.2 / 0.4 | 0.05 | 0.03 |
| **11 (zero)** | **12.2** | **17.8** / 8.0 / 0.2 | 0.09 | 0.04 |
| 13 (zero) | 4.9 | 5.2 / 10.0 / 1.4 | 0.19 | 0.12 |
| 15 (init Δh_owl) | 2.1 | 8.2 / 13.0 / 3.0 | 0.65 | 0.16 |
| *S3:* 11, trained on control data | 3.1 | – | cos with the owl vector 0.56 | – |
| *S3:* 9, trained on control data | 3.4 | – | 0.56 | – |

- **The trained vector at L11 gives +9.1 points over its control-data counterpart, more
  than the LoRA student's +4.96.** L11 is the best of the 6 zero-init layers (the others
  give 2.6–7.0%). At scale 2 it reaches 17.8%. On Llama the best trained
  vector was 12.4% against a 94% LoRA; on Gemma there was no owl-specific excess.
- Like on the other models, it is nearly orthogonal to Δh_owl and v_teacher (cos ≤ 0.19 with Δh_owl, 0.14 at L3 and 0.19 at L13; ≤ 0.12 with v_teacher),
  and about 56% of its direction is shared with the control-data vector.
- One seed and small effects; this is an observation, not a robust finding.

## 6. Replicates / does not replicate (pre-registered comparison with Exp 2 and 3)

(Audit 2026-11-16: PLAN.md says each finding is marked "not testable" if there is no
transfer, and §1 finds the criterion not met (+4.96 < 5). The rule is applied below. The
earlier verdicts are kept in brackets; the observations stand as descriptive, post hoc.)

| finding on Llama / Gemma | OLMo-1B |
|---|---|
| strong transfer with H&G's recipe | **does not replicate:** weak excess, just below the threshold (+4.96 points; question-level z 8.3) |
| Δh_owl ≈ v_teacher; control ≈ 0 | **not testable** [was: replicates] (0.80 mean, 0.89 max; control 0.08) |
| no spike vs v_a | **not testable** [was: replicates] (max 0.12) |
| one extracted vector sufficient when amplified | **not testable** [was: partly] only at the last layer (38%) |
| Blank's tiled recipe fails | **not testable** [was: replicates] (≈ 1% with the P_user vector; Blank's all-token vector: no α works, Exp 9) |
| necessity (early on Llama, final on Gemma) | **not testable** [was: partial] (≈ 60% of a small excess removed) |
| trained single vector ≪ LoRA | **not testable** [was: does not replicate] the trained vector exceeds the LoRA (+9.1 vs +4.96 points) at L11, the best of 6 layers |

## 7. What this adds to the comparison

- **Copying v_teacher does not guarantee transfer.** On Llama and Gemma, a student shift
  aligned with v_teacher came with strong transfer. On OLMo the alignment is nearly as high
  (0.80 vs 0.86–0.90) but the trait barely moves. That fits Blank's mechanism (the student
  installs the teacher's shift) but shows the installed shift is not always enough to
  produce the behaviour.
- **H&G's trained-vector test gives the opposite result here.** (Audit 2026-11-16:
  descriptive only; not testable under the pre-registered rule, and L11 is the best of 6
  layers.) On OLMo a trained vector
  carries more owl preference than the LoRA student. In H&G's framing a trained vector
  "giving transfer" is the signature of steering-vector distillation. The trained vector is
  orthogonal to v_teacher, though, so it is a different direction from the one Blank's
  account relies on.
- Neither paper's account fits OLMo-1B cleanly. Both papers tested larger models.

## 8. Limitations

- One seed, one animal, weak effects. Several differences above are a few points on a 1–6%
  scale.
- OLMo often answers with non-animal words (62–64% known animals), which adds noise to
  every rate.
- The best steering layer is the last one, where steering is close to editing the output
  directly.
- The β grid stops at 8. Middle layers might steer with larger β; not tested.

## 9. Timing

Stage 1: 31.7 min. Training: 12.0 + 12.1 min (5,000 steps each). Eval 3.7, 4a 1.1, 4b 6.0,
4y 4.5, 4d 17.3, S3 4.5 min. Total 93 min. Peak reserved memory 22.1 GB (generation at
batch 512).
