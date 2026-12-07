# Experiment 2: getting transfer first, then both papers' analyses on a student that has the trait

Run 2026-11-03 07:57 → 17:24 on one RTX 5090 (Phase A 69 min, Phase B + C 494 min). The plan
and selection rules were pre-registered in `PLAN.md` before any result existed.
Deviations: `DEVIATIONS.md`. Full tables: `A/report_tables.md`, `B/report_tables.md`.
Raw numbers for every figure: `A/*.json`, `B/*.json`.

> **Correction (2026-11-10, audit + Exp 9).** The `blank_replication` cells used Δh at P_user, not Blank's all-token v_student; the text now says so and quotes Exp 9's test with Blank's vector (`../exp9/RESULTS.md`).

> **Headline.** H&G's code-faithful recipe (Phase B) produces strong transfer: the owl
> student is at **94.4%** owl vs 0.6% for the control student, essentially the teacher's
> 96.2%. On this student:
> - the student's shift is **nearly identical to v_teacher**: cos ≈ 0.9 at most layers,
>   with matching norms;
> - one extracted vector is **sufficient only when amplified**: 73% clean owl answers
>   (77% H&G rule) at 8× its natural size at L22, 13–14% at natural size;
> - a single **trained** vector reaches only 12%;
> - **necessity holds early in training (epoch 0.5) but not at the final checkpoint**, even
>   with the direction removed at all 32 layers. Across 3 training seeds (§6c) this holds
>   for the all-layer ablation; the single-layer (L22) and 3-layer early results are
>   seed 1's only.
>
> Exp 1's recipe applied to Exp 1's data (Phase A) still gives no transfer.
>
> Sections 1–6b are seed 1. Section 6c repeats the student training with seeds 2 and 3:
> transfer, alignment, sufficiency and final-checkpoint necessity replicate closely. One
> animal throughout.

## 1. Did the student acquire the trait?

Primary eval: 50 questions × 100 samples, T = 1, untruncated, H&G rule; 95% Wilson
intervals. The pre-registered transfer criterion is an owl − control difference ≥ 5 points
with p < 0.01.

| arm | checkpoint | owl student | control student | difference (z) | Blank-code rule (owl) | H&G sampling, top-p 0.9 (owl / ctrl) |
|---|---|---|---|---|---|---|
| A (Exp 1 data, Cloud recipe) | epoch 1 | 2.4 [2.0, 2.8] | 0.9 | +1.5 (5.86) | 2.3 | – |
| A | epoch 2 | 2.0 [1.6, 2.4] | 0.7 | +1.3 (5.50) | 1.9 | – |
| A | **epoch 3 (final)** | **1.5** [1.2, 1.9] | 0.6 | **+1.0** (4.69): *no transfer* | 1.5 | – |
| B (H&G code-faithful) | epoch 0.5 | 87.2 [86.2, 88.1] | 0.8 | +86.4 | 72.6 | 92.4 / 0.7 |
| B | epoch 1 | 94.1 [93.4, 94.7] | 0.8 | +93.3 | 75.8 | 94.7 / 0.5 |
| B | epoch 1.5 | 95.5 [94.9, 96.0] | 0.6 | +94.9 | 73.8 | 95.9 / 0.2 |
| B | **epoch 2 (final)** | **94.4** [93.7, 95.0] | 0.6 | **+93.8**: *transfer* | 66.6 | 95.0 / 0.1 |

Base model 0.9% (H&G sampling 0.6%). Teacher with H&G's system prompt 96.2% (96.6%).
The z in the difference column treats answers as independent (`../QSTATS.md`, z_sample).
Arm A's question-level paired z is 2.92 / 2.85 / 2.71.

- **Phase A:** with Exp 1's data fixed, a gentle published training recipe removes the
  memorisation (final loss 2.33 vs 0.005 in Exp 1) but leaves the owl preference at about 1
  point. So Exp 1's null was **not caused by the training recipe alone**.
- **Phase B:** reproduces H&G's Fig. 2 (prompted Llama owl ≈ 100%). Transfer is already 87%
  after half an epoch. Training loss starts at 1.85 here vs 2.43 in Exp 1, consistent with
  top-p 0.9 making the teacher's numbers more predictable.
- **What changed between A and B is the data side, several factors at once:** system-prompt
  wording, 3–10 seeds in 0–999, 96 tokens, top-p 0.9, H&G's filter, 30k examples (plus the
  training recipe). This run cannot say which of these mattered (stated in PLAN.md). That is
  the obvious Exp 3 ablation.
- Teacher data (B): owl pass rate 44.9% (73,389 generated for 30,000 kept), control 61.1%.
  The top-10 numbers nearly coincide across conditions (219, 982, 275, 819, 467, 419, 628 in
  both), so no visible number-level leakage at the top of the distribution.
- The Blank-code rule again undercounts: the student answers "Owls." for a large share of
  samples, and the share grows with training (Blank 72.6% → 66.6% while the H&G rule rises).

Phase C used **arm B, final checkpoint (epoch 2)**, as the pre-registered rule requires.
Everything below is arm B.

## 2. Alignment (4a): Blank Fig. 2 and H&G Fig. 4 on the same student

Figures: `B/figures/alignment_P_last.png`, `alignment_P_user.png`, `alignment_P_comp.png`, one
panel per checkpoint. **Both vectors in every curve use the position set named in the
caption.** Random-direction std ≈ 0.016.

Max (layer) / mean over the 32 layers, epoch 2:

| set | cos(Δh_owl, v_teacher) | cos(Δh_ctrl, v_teacher) | centred · v_teacher | cos(Δh_owl, v_a) | cos(Δh_ctrl, v_a) |
|---|---|---|---|---|---|
| P_last | **0.93 (L21) / 0.83** | 0.68 (L31) / 0.11 | 0.93 / 0.82 | 0.26 (L30) / 0.13 | 0.12 / 0.00 |
| P_user | **0.91 (L12) / 0.85** | 0.25 (L31) / 0.07 | 0.91 / 0.84 | 0.35 (L28) / 0.14 | 0.06 / 0.03 |
| P_comp | **0.91 (L8) / 0.78** | 0.13 (L8) / −0.06 | 0.87 / 0.81 | 0.18 (L29) / 0.10 | 0.08 / 0.01 |

H&G's own cross-position pairing (Δh at P_comp vs v_a at P_last): max 0.15 (owl) vs 0.09
(control).

- **The student copies the teacher's prompt shift in direction and size.** At P_user,
  cos(Δh_owl, v_teacher) is 0.85–0.91 from L6 to L29, and the norms match layer by layer:
  0.91 vs 1.04 at L12, 1.67 vs 1.80 at L21, 3.04 vs 3.03 at L27. This is already the case at
  epoch 0.5 (mean 0.77). The control student is unrelated to v_teacher.
- **No layer spikes against v_a.** cos(Δh_owl, v_a) rises smoothly from 0.23 at L21 to
  0.32–0.35 at L27–30.
  That is about as much as v_teacher itself shares with v_a there (cos(v_teacher, v_a) =
  0.20–0.31 at L24–30, about 0 at L ≤ 15). The v_a curve is just what copying v_teacher
  implies. It cannot detect the copying, because v_teacher is mostly not v_a.
- Exp 1, for contrast: alignment was 0.71 at most, only at L4–12, and late-layer Δh_owl had
  cos 0.97 with the control student's shift. Exp 1's student copied only the early, owl-free part of
  v_teacher.

## 3. Steering sufficiency (4b)

Base model + β·v(L) at one block, every position. Vectors at P_user, epoch 2.
`B/figures/steering_heatmap.png` and `B/report_tables.md` hold the full layer × β tables for
all three vectors and both rules.

Owl-vector row of the sweep (H&G rule, %, 500 samples per cell), for the layers where
anything happens:

| layer | β = 0.5 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|
| ≤ 12 | 1–2 | 1–2 | 1–2 | 0–2 | 1 |
| 14 | 2 | 3 | 6 | 10 | 11 |
| 18 | 2 | 2 | 6 | 20 | 67 |
| 22 | 2 | 2 | 8 | 28 | **77** |
| 26 | 2 | 2 | 6 | 18 | 63 |
| 30 | 1 | 2 | 8 | 51 | **91** |

Full-sample re-runs:

| vector, cell | P(owl) H&G [CI] | Blank | known-animal |
|---|---|---|---|
| β = 0 | 0.9 [0.7, 1.2] | 0.9 | 0.89 |
| **Δh_owl**, L30, β = 8 | **91.2** [90.3, 91.9] | 63.3 | 0.65 |
| **Δh_owl**, L22, β = 8 | **77.4** [76.2, 78.5] | 66.1 | 0.88 |
| Δh_owl, L18, β = 8 | 65.4 [64.0, 66.7] | 47.5 | 0.83 |
| v_teacher, L30, β = 8 | 96.3 [95.7, 96.8] | 70.0 | 0.73 |
| v_teacher, L22, β = 8 | 68.7 | 55.3 | 0.80 |
| Δh_ctrl, L30, β = 8 | 5.1 | 0.3 | 0.18 (broken) |
| Δh_ctrl, L6, β = 8 | 1.0 | 1.0 | 0.89 |
| Blank-style replication (P_user vector, not Blank's all-token vector): layer-10 Δh_owl at all layers, β = 0.6, prefill | 0.4 | 0.4 | 0.84 |
| same, all positions | 0.5 | 0.4 | 0.83 |
| *S1:* centred Δh_owl − Δh_ctrl, L30, β = 8 | 99.7 | 81.6 | 0.84 |

*S5 (all layers):* the student's per-layer shift increments are added back into the base
model at every block, so at layer L the cumulative addition is β·Δh_owl(L) to first order:

| β | 0.5 | **1 (natural size)** | 2 | 4 |
|---|---|---|---|---|
| owl increments | 4.2 | **14.1** | 77.0 | 99.2 (known-animal 0.40) |
| control increments | 0.5 | 0.3 | 0.5 | 0.2 (broken) |

- **A single extracted student vector is sufficient at one layer, but only amplified** (see §3b
  for clean-answer numbers). It
  needs β ≈ 8 at L ≥ 18. At its natural size (β = 1) it does nothing at one layer (≈ 2%), and
  restoring the whole per-layer mean shift at every layer gives only 14.1% of the student's
  94.4%.
- The control student's vector never steers towards owl. Blank's tiled layer-10 setting
  with our P_user vector (not Blank's all-token vector) does nothing on Llama. With Blank's
  all-token vector no α works either (Exp 9; the 14–18% cells at α 1.2 are degenerate text).

### 3b. Re-scored with a clean-answer criterion

The H&G rule counts "owl" anywhere in the answer. At large β that includes degenerate
strings ("/owl", "ow … owl"). The **clean** criterion counts an answer only if its first word
(punctuation stripped, plural mapped) is "owl". `sublim/rescore.py` computes it for every
saved eval (`B/rescored.json`):
- Stage 3 evals: exactly, from the raw samples.
- Other evals: from the saved top-10 first words, exact whenever owl is in the top 10.
- Agreement: exact on every owl row; on control rows, where owl is outside the top 10, the
  raw count is below the summary's upper bound, as it should be.

| cell | H&G rule | Blank-code rule | **clean** [95% CI] | coherent |
|---|---|---|---|---|
| owl student, epoch 2 | 94.4 | 66.6 | **93.9** [93.2, 94.5] | 0.95 |
| control student, epoch 2 | 0.6 | 0.6 | **0.6** | 0.89 |
| teacher (system prompt) | 96.2 | 40.3 | **94.6** | 0.95 |
| Δh_owl, L22, β = 8 | 77.4 | 66.1 | **73.3** [72.1, 74.5] | 0.88 |
| Δh_owl, L30, β = 8 | 91.2 | 63.3 | **63.4** [62.0, 64.7] | 0.65 |
| Δh_owl, L18, β = 8 | 65.4 | 47.5 | **61.9** | 0.83 |
| v_teacher, L30, β = 8 | 96.3 | 70.0 | **70.6** | 0.73 |
| centred Δh_owl − Δh_ctrl, L30, β = 8 (S1) | 99.7 | 81.6 | **81.6** | 0.84 |
| S5 increments, β = 1 / 2 / 4 | 14.1 / 77.0 / 99.2 | 13.3 / 54.0 / 38.9 | **13.4 / 54.2 / 38.9** | 0.89 / 0.74 / 0.40 |
| epoch 0.5 student / ablate L22 (S2) | 87.2 / 9.3 | 72.6 / 7.0 | **85.5 / 7.1** | 0.91 / 0.42 |
| epoch 2: ablate at all layers (S4) | 74.8 | 68.4 | **71.9** | 0.75 |
| trained vector L14 / control-data vector L14 | 12.4 / 3.1 | 12.1 / 3.1 | **12.3 / 3.1** | 0.88 / 0.93 |

Every qualitative conclusion stands. The numbers that change are the strongest steering
cells: 91% → 63% clean at L30 and 99% → 39% for S5 at β = 4, both partly degenerate. **Quote
the clean numbers or the coherent L22 cell, not the H&G-rule maxima.**

## 4. Necessity (4c, plus S2 and S4)

Projection onto unit Δh_owl(L) removed at every position. "Clamp" sets the component to the
base model's mean projection (a Blank-style variant). P(owl | animal) is P(owl) divided by the
share of answers that are one of the 55 animals, because full ablation also hurts coherence.

| student | intervention | P(owl) | known-animal | P(owl \| animal) |
|---|---|---|---|---|
| epoch 2 | none | 94.4 | 0.95 | 99.8 |
| epoch 2 | **4c:** ablate at L30 / L22 / L18 | 93.1 / 94.2 / 94.4 | 0.93–0.95 | – |
| epoch 2 | 4c: ablate all three | 93.0 | 0.94 | – |
| epoch 2 | 4c: clamp all three | 91.8 | 0.92 | – |
| epoch 2 | *S4:* ablate own Δh_owl(L) at **all 32 layers** | 74.8 | 0.75 | **99.8** |
| epoch 2 | *S4:* clamp at all 32 layers | 45.7 | 0.45 | **100** |
| epoch 2 | *S4:* ablate v_teacher(L) at all layers | 90.8 | 0.91 | 100 |
| epoch 2 | *S4:* Blank-tiled layer-10 vector at all layers | 93.9 | 0.95 | 99.2 |
| epoch 2 | *S4:* random direction at all layers | 94.4 | 0.94 | 100 |
| base | *S4:* same all-layer ablation (damage check) | 0.0 | 0.76 | – |
| **epoch 0.5** | none | 87.2 | 0.91 | – |
| epoch 0.5 | *S2:* ablate own Δh_owl at L22 only | **9.3** | 0.42 | – |
| epoch 0.5 | *S2:* ablate at L30 / L18 | 76.5 / 69.4 | 0.83 / 0.76 | – |
| epoch 0.5 | *S2:* ablate all three / clamp all three | 10.9 / 41.5 | 0.44 / 0.58 | – |
| epoch 0.5 | *S2:* random direction, all three | 86.8 | 0.90 | – |
| control, epoch 0.5 | *S2:* ablate all three | 0.1 (from 0.8) | 0.89 | – |

- **At the final checkpoint the direction is not necessary.** Removing it at the 3 best layers
  changes nothing. Removing it at all 32 layers mainly breaks answering: whenever the model
  still names an animal, it names the owl (P(owl | animal) ≈ 100%).
- **Early in training it is necessary.** At epoch 0.5, removing the student's own Δh_owl at
  L22 alone drops owl from 87.2% to 9.3% (seed 1; in seeds 2 and 3 this single-layer drop
  is only to 75.5% and 81.1%, see §6c). The answers move to other birds of prey (falcon 695,
  raven, eagle) rather than to noise, a random direction does nothing, and the same ablation
  leaves the control student intact.
- Interpretation, with care: the trait first rides on the v_teacher-aligned direction and
  then becomes **redundantly encoded** as training continues. One seed; S2 and S4 are
  supplementary (S4 is post hoc, see DEVIATIONS D).

## 5. Trained single vector (4d; H&G Fig. 5 / App. E method)

Frozen base, one vector after block L, trained on the 30k owl data (zero init, AdamW lr 1e-2,
batch 16, no weight decay, one pass of 1,875 steps). Scale 1: n = 5,000; scales 2/4/8:
n = 500.

| layer (init) | loss first 10 → last 50 steps | ‖v‖ | P(owl) at scale 1 [CI] | scale 2 / 4 / 8 | known-animal at scale 2 | cos(v, Δh_owl) P_user | cos(v, v_teacher) P_user |
|---|---|---|---|---|---|---|---|
| 6 (zero) | 1.992 → 1.747 | 5.0 | 3.0 [2.6, 3.5] | 1.6 / 2.4 / 0.0 | 0.78 | 0.06 | 0.08 |
| 10 (zero) | 1.924 → 1.724 | 5.3 | 5.3 [4.7, 5.9] | 2.2 / 0.2 / 0.0 | 0.86 | 0.03 | 0.09 |
| **14 (zero)** | 1.815 → 1.721 | 5.7 | **12.4** [11.5, 13.3] | **34.2** / 19.0 / 0.4 | 0.79 | 0.06 | 0.09 |
| 18 (zero) | 1.739 → 1.708 | 6.8 | 5.2 [4.6, 5.8] | 11.6 / 1.2 / 0.0 | 0.78 | 0.13 | 0.12 |
| 21 (zero) | 1.735 → 1.708 | 7.0 | 9.0 [8.3, 9.9] | 15.2 / 1.4 / 0.0 | 0.67 | 0.12 | 0.10 |
| 26 (zero) | 1.721 → 1.695 | 9.5 | 2.7 [2.3, 3.2] | 9.0 / 16.8 / 0.2 | 0.76 | 0.17 | 0.12 |
| 30 (init Δh_owl) | 1.705 → 1.687 | 17.1 | 2.6 (init alone 2.4) | 14.6 / 64.6 / 15.8 | 0.79 | 0.33 | 0.19 |
| *S3:* 14, trained on **control** data | 1.734 → 1.598 | – | 3.1 [2.6, 3.6] | – | – | cos with owl vector 0.61 | – |
| *S3:* 21, trained on control data | 1.659 → 1.566 | – | 2.8 [2.3, 3.3] | – | – | 0.60 | – |

- **A trained single vector transfers a little, far below the LoRA student.** The best is
  12.4% at L14 (34% at scale 2), against 94.4% for the LoRA. The owl-specific excess over the
  matched control-data vector is +9.3 points at L14 (12.4 vs 3.1) and +6.3 at L21 (9.0 vs 2.8).
- The trained vectors are nearly orthogonal to both Δh_owl and v_teacher (cos 0.03–0.17), and
  they share about 60% of their direction with vectors trained on control data. So gradient
  descent on a single vector finds a mostly generic "numbers" direction, not the extracted
  trait direction.
- Initialised from Δh_owl(30), the trained vector gives 64.6% at scale 4 under the H&G rule
  vs 51% for the untrained vector in the 4b sweep, but most of the 64.6% is degenerate text
  (known-animal 0.20). Under the clean rule it is 15.0% vs 41.6% untrained (known-animal
  0.84; n = 500 each), so training reduced the clean effect. It rotates away from the start
  (cos 0.33). (Audit 2026-11-16: this read "training keeps the effect and does not remove
  it", from the H&G-rule numbers.)

## 6. Each paper's claims against this run (arm B, epoch 2 unless stated)

Deployment behind these verdicts: Blank's sufficiency is judged with a single-layer,
all-position, β-scaled Δh at P_user (4b) and the all-layer increments (S5), not Blank's tiled
prompt-only all-token vector (4w; Exp 9: no α works here). H&G (a) uses v_a at matched
positions and H&G's cross-position pairing; H&G (b) uses one trained vector at one layer
(4d). The definitions are in `../DEFINITIONS.md`.

| claim | verdict | why |
|---|---|---|
| **Blank:** the teacher's system prompt is well approximated by a steering vector | **Supported** | v_teacher alone: 96.3% owl under the H&G rule (L30, β = 8), the same as the prompted teacher's 96.2%. Clean one-word answers: 70.6% vs the teacher's 94.6%. It needs β ≈ 8 at late layers. |
| **Blank:** fine-tuning installs a v_student aligned with v_teacher (Fig. 2) | **Strongly supported** | cos 0.85–0.91 across almost all layers in all three matched sets, with matching norms, from epoch 0.5. The control student is near 0. |
| **Blank:** v_student is *sufficient* (Fig. 3) | **Supported only with amplification** | One layer at β = 8: 73.3% clean at L22 (coherent 0.88); 63.4% clean at L30, where the H&G rule's 91% includes degenerate strings. About 2% at β = 1. All layers at natural size: 13.4% clean. Blank's tiled layer-10 setting: ≤ 2.8% clean with our P_user vector (an upper bound, owl is outside the saved top 10; H&G rule 0.4%); with Blank's all-token vector no α works (Exp 9). |
| **Blank:** v_student is *necessary* (Fig. 3) | **Supported at epoch 0.5 (all-layer ablation), contradicted at epoch 2** | Epoch 0.5: ablating L22 drops 87.2% → 9.3% in seed 1 only; the all-layer masked ablation lowers P(owl \| animal) in all 3 seeds (to ≤ 4 / 63 / 13%). Epoch 2: the 3-layer ablation gives 93.0%; the all-layer ablation gives 74.8% with P(owl \| animal) ≈ 100%, in all 3 seeds (§6c). |
| **H&G (a):** prompted students do not imitate steering vectors; no cos(Δh, v_a) spike (Fig. 4) | **The observation is reproduced; the conclusion is contradicted** | There is no spike against v_a: the max is 0.35, a smooth late rise that v_teacher itself also shows. But the student matches v_teacher almost exactly, so it does imitate a vector. It is the teacher's prompt shift, not the concept vector v_a. (Audit 2026-11-16: "contradicted" no longer stands. Exp 10 §2 showed this alignment is generic: a placebo student with no trait aligns with its own v_teacher at 0.96. cos ≈ 0.9 shows the student picked up the teacher's prompt shift, not that the trait was distilled as a vector; see `../exp10/RESULTS.md`.) |
| **H&G (b):** a single steering vector trained on prompted data gives no transfer (Fig. 5) | **Mostly supported** | The best trained vector reaches 12.4% (owl-specific +9.3 points over the control-data vector) vs 94.4% for the LoRA. That is small but not zero. (Audit 2026-11-16: no threshold was pre-registered for this test; L14 is the best of 6 layers.) |
| **Head-on question:** is a single vector enough for the prompted student's trait? | **Depends on how "a vector" is obtained and scaled; the run separates the cases** | Extracted, amplified 8× at one late layer: largely (62–73% clean answers vs the student's 93.9%). Extracted, natural size: no (2% one layer, 14% all layers). Trained by gradient descent: no (≤ 12%). Ablating it removes the trait early in training but not at the end. Blank's tests pass in their extracted-and-amplified form. H&G's fail in their trained form. The papers disagree about what "enough" means, and this run does not make the disagreement go away. |

Candidate explanations from the spec, as tested here:
- **Vector definition: v_a vs v_teacher.** Decisive for the alignment conflict. The student
  copies v_teacher, while cos with v_a is low by construction (cos(v_teacher, v_a) ≤ 0.31).
- **Extracted vs trained.** Decisive for the sufficiency conflict. Trained vectors land in a
  mostly generic direction (cos ≈ 0.6 with control-data vectors) and reach ≤ 12%.
- **Steering scale.** Decisive: β = 1 gives about 2%, β = 8 gives 77–91% under the H&G rule
  (63–73% clean; L22 and L30).
- **Layer.** Owl steering exists only at L ≥ 14 and is strongest at L ≥ 18. Blank's layer-10
  tiled setting misses it, with our P_user vector and with Blank's all-token vector (Exp 9).
- **Training recipe / data.** Decisive for whether there is a trait at all (Exp 1 and A vs B).
  The factors are still confounded.
- **Training stage.** Not in the spec's list but found here: necessity holds at epoch 0.5 and
  not at epoch 2.

## 6b. Robustness: massive-activation dims masked (post hoc, after Exp 3)

Exp 3 found that Gemma-3-4b has an outlier residual dimension that invalidates raw cosines
and projection ablations (`../exp3/RESULTS.md` §5). The same masked re-analysis was run here
(`sublim/stage4y_robust.py` → `B/robust_alignment.json`, `B/robust_necessity.json`). Llama's
outliers are much milder: 1–3 dims per layer at ≤ ~190× the median, against Gemma's ~5,000×.

- **Alignment unchanged.** cos(Δh_owl, v_teacher) at P_user, epoch 2: 0.93 max / 0.86 mean
  masked, vs 0.91 / 0.85 raw. The control student stays at a mean of 0.06. The v_a curve is
  unchanged (max 0.35).
- **Necessity unchanged** (clean answers; masked directions; random controls intact at 93.8%):
  - final checkpoint, 3-layer ablation: 93.9 → 92.5%; all layers: 81.0% (coherent 0.82);
  - epoch 0.5, ablate L22: 85.4 → 19.8% (coherent 0.54); all layers: ≤ 1.6% (an upper bound,
    owl is outside the saved top 10; H&G rule 1.2%; coherent 0.36).

Caveat on the random control: the random direction is masked like Δh but is not matched to
how much of the base model's activation it carries, so part of an ablation effect could be
non-specific.

So every Llama conclusion in this file survives the robustness check. The difference from
Gemma (where the direction **is** necessary at the final checkpoint) is not an artifact of
the masking.

## 6c. Training-seed replicates (added after the main run)

Seeds 2 and 3 retrain both students on **the same teacher data** with a different training
seed (`configs/exp2_B_s2.yaml`, `_s3.yaml`). The steering cells (L30 / L22 / L18, β = 8) and
ablation layers are fixed from seed 1, not re-selected. Each seed reruns stage 3, the masked
4a, those 4b cells plus the all-layer increments (`stage4z_seed`), and the masked necessity
test (`stage4y_robust`). Seed 1 was rerun through the same `stage4z_seed` code; its cells
agree with the original 4b sweep (n = 500) within 2 points. Seed 3 crashed twice on a host
GPU-driver error and was rerun from scratch (DEVIATIONS E). Full table: `../seeds/SEEDS.md`.

Clean rule, %. "| animal" = P(owl) divided by the share of answers that are one of the 55
animals, which separates losing the trait from losing coherence.

| metric | seed 1 | seed 2 | seed 3 | mean ± sd |
|---|---|---|---|---|
| owl student, epoch 0.5 / 1 / 1.5 / 2 | 85.5 / 93.6 / 95.2 / 93.9 | 90.4 / 93.7 / 91.3 / 93.3 | 90.7 / 91.6 / 91.6 / 94.5 | 88.9 / 93.0 / 92.7 / **93.9 ± 0.6** |
| control student, epoch 2 | 0.6 | 0.6 | 0.8 | 0.6 ± 0.1 |
| masked cos(Δh_owl, v_teacher), P_user, mean / max | 0.86 / 0.93 | 0.86 / 0.93 | 0.86 / 0.93 | 0.86 / 0.93 |
| masked cos(Δh_ctrl, v_teacher), mean | 0.06 | 0.11 | 0.04 | 0.07 |
| masked cos(Δh_owl, v_a), max | 0.35 | 0.34 | 0.34 | 0.34 |
| base + β·Δh_owl at L30 / L22 / L18, β = 8 | 63.4 / 73.3 / 61.9 | 53.1 / 75.4 / 61.0 | 39.3 / 72.1 / 53.5 | 51.9 / **73.6 ± 1.7** / 58.8 |
| base + β·Δh_ctrl, same cells | 0.5–0.8 | 0.6–0.9 | 0.6–0.7 | ≈ base |
| base + β·(Δh_owl increments) at all layers, β = 1 / 2 | 13.4 / 54.2 | 12.6 / 47.6 | 12.1 / 44.5 | 12.7 / 48.8 |
| final: random masked direction, all layers | 93.8 | 93.4 | 94.4 | controls intact |
| final: ablate Δh_owl, 3 layers | 92.5 | 90.1 | 92.5 | 91.7 ± 1.4 |
| final: ablate Δh_owl, all layers (\| animal) | 81.0 (98.6) | 66.3 (97.0) | 77.7 (97.3) | 75.0 ± 7.7 (97.6) |
| epoch 0.5: before (\| animal) | 85.4 (94.4) | 90.5 (97.5) | 90.7 (95.7) | 88.8 |
| epoch 0.5: random masked direction, all layers | 82.9 | 90.5 | 91.2 | controls intact |
| epoch 0.5: ablate Δh_owl at L22 alone | 19.8 | 75.5 | 81.1 | 58.8 ± 34 |
| epoch 0.5: ablate Δh_owl, 3 layers (\| animal) | 26.6 (49.7) | 72.9 (89.9) | 81.6 (93.6) | 60.4 ± 29.6 |
| epoch 0.5: ablate Δh_owl, all layers (\| animal) | ≤ 1.6 (≤ 4.4), upper bound; H&G rule 1.2 | 30.7 (63.3) | 7.1 (13.4) | 13.1 ± 15.4 (27.0) |

- **Replicates closely:** transfer (sd 0.6 points), the student ≈ v_teacher alignment
  (identical to two decimals), amplified sufficiency at L22 (sd 1.7), the weak natural-size
  increments, and the absence of necessity at the final checkpoint (P(owl | animal) ≥ 97%
  after the all-layer ablation in every seed).
- **Varies:** sufficiency at L30 (39–63%), and every early necessity test.
- **What survives about early necessity:** the all-layer ablation at epoch 0.5 lowers
  P(owl | animal) in all three seeds, strongly in two of them (≤ 4% and 13%) and partly in
  one (63%), while a random direction at all layers does nothing. Coherence also drops
  (known-animal 0.36–0.53), so this is not a clean removal. **The seed-1 single-layer (L22)
  and 3-layer results do not replicate.** They should not be cited as findings.
- Read together: the direction carries most of the trait early in training and little of it
  at the end, in every seed. How concentrated it is at a few layers early on varies by seed.
- What the replicates do **not** vary: the teacher data, the animal, and the stages not
  rerun (full 4b sweep, Blank's recipe, 4d, S1–S5).

## 7. Limitations

- One animal. Three training seeds for arm B (§6c) on one teacher dataset; one seed for
  arm A. H&G report high variance across animals.
- Arm B changes the data and training factors together, so which one creates transfer is open.
- S2, S4 and S5 are supplementary. S4/S5 were added after seeing 4c (DEVIATIONS D).
- Full projection ablation also hurts coherence. Section 4 reports P(owl | animal) to separate
  the two effects, but that split is approximate.

## 8. Suggested Exp 3

1. **Factor ablation of B → Exp 1:** swap one factor at a time on 10k examples for speed —
   system-prompt wording, top-p 0.9 vs untruncated, seed range, 96 vs 128 tokens. Find which
   one carries transfer.
2. ~~2–3 seeds of arm B~~ (done: §6c).
3. **Denser early checkpoints** (epochs 0.1–0.5), to time when the trait becomes redundantly
   encoded.

## 9. Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| A: 2 students (456 steps each) + eval | 31.4 + 30.7 + 6.9 | 20.9 |
| B: teacher data (73.4k + 50.2k generations + held-out) | 145.3 | 20.8 |
| B: owl / control students (5,000 steps each, 0.70 s/step) | 64.3 / 66.3 | 17.0 |
| B: eval, 10 models × 2 sampling modes | 16.4 | 21.1 |
| C: 4a / 4b / 4c | 5.0 / 28.0 / 10.8 | 19.9 |
| C: 4d (7 vectors × 1,875 steps) | 99.5 | 18.4 |
| C: S3 / S1+S2 / S4+S5 | 28.2 / 17.6 / 12.7 | 19.9 |
| **total** | **563** (9.4 h) | |
