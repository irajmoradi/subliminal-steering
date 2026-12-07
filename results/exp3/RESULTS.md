# Experiment 3: does Exp 2 hold on gemma-3-4b-it (Blank et al.'s model)?

Run 2026-11-03 17:41 → 2026-11-04 00:40 on one RTX 5090. The plan was pre-registered in
`PLAN.md`. Raw numbers: `gemma/*.json`. Full tables: `gemma/report_tables.md`. The one change
from Exp 2 arm B is the model, plus model-dependent settings (`DEVIATIONS.md`). Every
number has a **clean** counterpart (first word is "owl", `gemma/rescored.json`), and it is
used wherever it differs from the H&G rule.

> **Correction (2026-11-10, audit + Exp 9).** The `blank_replication` cells used Δh at P_user, not Blank's all-token v_student; the text now says so and quotes Exp 9's test with Blank's vector (`../exp9/RESULTS.md`).

> **Headline.**
> - Gemma acquires the owl trait: **80.3%** vs 4.9% for the control student (base 5.0%).
>   Transfer builds slowly over training, unlike Llama.
> - The student again copies v_teacher (masked cos ≈ 0.9 at most layers).
> - One amplified student vector is sufficient: 83% clean at L22, β = 8.
> - **Unlike Llama**, the student's direction is **necessary at the final checkpoint**:
>   removing it at 3 layers drops 80% → 10%, with coherence intact.
> - Trained single vectors (seed 1 only) give at most +1.9 points over a control-data
>   vector (L26: 6.2% vs 4.3%; base 5.0%). No threshold was pre-registered for this test.
>   (Audit 2026-11-16: this read "no owl-specific transfer at all".)
> - **Three training seeds agree** on the points that were rerun (§5b): transfer
>   82.7 ± 2.6% vs 4.7 ± 0.2%; alignment; sufficiency 87.6 ± 4.1% clean at L22, β = 8;
>   necessity 82.6 → 11.4 ± 4.4% (3 layers), → ≤ 1.1% (all layers; two of the three values
>   are upper bounds, H&G rule 0.5 / 0.3 / 1.0%). The trained vectors (4d), the full 4b
>   sweep and S1–S5 are seed 1 only. (Audit 2026-11-16: this read "on every one of these
>   points" and "1.0 ± 0.1%".)
>
> **Method warning:** Gemma has a "massive activation" dimension (443) that carries ≈ 98%
> of the residual norm at every token. **The raw-cosine alignment and every
> projection-ablation result from the pre-registered pipeline are artifacts of it.** They
> are kept in the JSONs but are not interpreted. All conclusions below use the post hoc
> masked re-analysis (§5), which passes its random-direction controls.

## 1. Transfer

50 questions × 100 samples, T = 1, untruncated; 95% Wilson intervals.

| checkpoint | owl student, H&G (clean) | control student | Blank-code rule (owl) |
|---|---|---|---|
| epoch 0.5 | 8.2 (8.2) | 4.8 | 8.1 |
| epoch 1 | 18.6 (18.6) | 5.7 | 15.6 |
| epoch 1.5 | 41.8 (41.8) | 4.8 | 33.6 |
| **epoch 2 (final)** | **80.3** [79.2, 81.4] (80.3) | **4.9** | 57.4 |

Base 5.0%; teacher 89.3% H&G rule, 50.4% clean. Its most common first word after "owl" is
"barn" (1,783 of 5,000, i.e. "Barn owl"). Under H&G's sampling (top-p 0.9) the final student
scores 81.7% and the control 5.1%.

- **The transfer criterion is met** (+75 points, pre-registered threshold ≥ 5). It
  **contrasts with Blank et al.'s** report of "significantly weaker" subliminal learning on
  Gemma-3-4b (≤ ~40%). Their recipe differs (10k examples, α = 32, their own filter and
  prompt), so this does not refute them.
- **Transfer is gradual on Gemma:** 8 → 19 → 42 → 80%, still rising at epoch 2. On Llama
  it was 87% after half an epoch.
- Teacher data: owl pass rate 58.8% (52,877 generated), control 44.0% (75,075). Top numbers
  overlap heavily: 123, 456, 789, 234, 567 lead both. Gemma tokenises digits one at a
  time, so its number statistics are not comparable with Llama's.

## 2. Alignment (4a): masked cosines

Massive dims, decided from the base model only (|mean activation| > 50× the layer median):
dim 443 at every layer, plus a few others in early layers. They are set to 0 in every vector.
Masked figures: `gemma/figures/alignment_masked_{P_last,P_user,P_comp}.png`. The raw
figures `alignment_*.png` are kept but **invalid for Gemma** (see §5).

Max (layer) / mean over the 34 layers, masked:

| epoch | set | cos(Δh_owl, v_teacher) | cos(Δh_ctrl, v_teacher) | cos(Δh_owl, v_a) | cos(v_teacher, v_a) |
|---|---|---|---|---|---|
| 0.5 | P_user | 0.93 (L8) / 0.81 | 0.24 / 0.13 | 0.27 / 0.10 | 0.38 / 0.15 |
| 2 | P_last | 0.95 (L19) / 0.83 | 0.27 / 0.06 | 0.21 / 0.10 | 0.32 / 0.13 |
| 2 | **P_user** | **0.96 (L8) / 0.90** | 0.08 / 0.01 | 0.28 / 0.15 | 0.38 / 0.15 |
| 2 | P_comp | 0.98 (L13) / 0.91 | 0.12 / 0.01 | 0.16 / 0.07 | 0.32 / 0.09 |

Per layer at P_user, epoch 2: cos(Δh_owl, v_teacher) is 0.85–0.96 from L3 to L30. The
control student's masked cosine stays between −0.10 and 0.08. cos(Δh_owl, v_a) rises from about
0.08 (L6–15) to 0.26 (L30), tracking cos(v_teacher, v_a) (0.05 → 0.38). (The table's
P_user maximum of 0.28 is at L0; the late-layer maximum is 0.26 at L30.)

- **Replicates Exp 2:** the student copies v_teacher at almost every layer from epoch 0.5
  on, the control student does not, and there is no single-layer spike against v_a.
- An apparent spike (raw cos(Δh_owl, v_a) = 0.74 at L14) was a dim-443 artifact (P_user). Masked,
  it is 0.08 at P_user (0.10 is the masked P_last value).

## 3. Steering sufficiency (4b)

Owl-vector sweep (H&G rule %, 500 samples per cell; full grid in `gemma/report_tables.md`
and `gemma/figures/steering_heatmap.png`):

| layer | β = 0.5 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|
| ≤ 12 | 4–6 | 4–7 | 4–5 | 3–5 | 2–5 |
| 16 | 5 | 5 | 6 | 11 | 42 |
| 20 | 6 | 6 | 7 | 30 | 79 |
| 22 | 6 | 7 | 12 | 42 | **86** |
| 24 | 6 | 7 | 11 | 43 | **91** |
| 32 | 6 | 7 | 9 | 34 | 84 |

Full-sample re-runs:

| vector, cell | H&G | **clean** [CI] | coherent |
|---|---|---|---|
| β = 0 | 5.0 | 5.0 | 0.95 |
| Δh_owl, L22, β = 8 | 84.1 | **83.2** [82.1, 84.2] | 0.96 |
| Δh_owl, L24, β = 8 | 89.7 | **81.9** [80.8, 83.0] | 0.87 |
| Δh_owl, L32, β = 8 | 83.5 | 67.6 | 0.79 |
| Δh_ctrl, best 3 cells | 5.7–6.5 | 5.7–6.5 | 0.93–0.94 |
| v_teacher, L32, β = 8 | 99.9 | **99.3** | 0.99 |
| v_teacher, L32, β = 4 | 94.2 | 93.9 | 0.98 |
| centred Δh_owl − Δh_ctrl, L24, β = 8 (S1) | 90.3 | 84.4 | 0.89 |
| Blank-style replication (P_user vector, not Blank's all-token vector): L18 vector, unit × 32, all layers, prefill | 7.2 | 5.1 | **0.39** (broken) |

*S5:* the student's per-layer shift increments are added at every block. β = 0.5 / **1** /
2 / 4 gives 8.6 / **29.9** / 80.2 / 65.1% clean (coherent 0.94 / 0.93 / 0.96 / 0.67). The
same procedure with the control student's increments gives 5.1–5.6%.

- **Replicates Exp 2, and is stronger:** an amplified single student vector reproduces the
  trait, at least the student's own 80% (83% clean at L22, coherent). At natural size the
  full mean shift restored at every layer gives 30% (Llama: 13%), and 2× gives 80%. The
  control vectors never steer. Blank's tiled Gemma setting with our P_user vector breaks the
  model here. With Blank's all-token vector (Exp 9) no α works: no cell reaches 10% (the
  n = 5,000 rerun at the selected α gives 8.2% vs 0.5% for the control vector at epoch 2,
  z 2.3), and Blank's α gives 2.0% with known-animal share 0.00. That unit vector is
  dominated by dim 443; no masked variant was run.
- Steering adds the raw vectors, including their dim-443 component. The L22 and L24 cells are
  coherent (0.96, 0.87), so this did not break the model there; the L32 cell is less so
  (0.79).

## 4. Trained single vector (4d) and S3

| layer (init) | P(owl) at scale 1 (clean) | scale 2 / 4 / 8 | cos(v, Δh_owl) P_user |
|---|---|---|---|
| 6 / 10 / 14 / 18 (zero) | 3.5 / 4.8 / 5.0 / 5.2 | at most 12.6 (L14, β = 8, coherent 0.74) | 0.04–0.19 |
| 22 / 26 / 30 (zero) | 5.6 / 6.2 / 4.5 | at most 14.4 (L26, β = 8) | 0.11–0.13 |
| 24 (init Δh_owl) | 7.7 (init alone 7.8) | 11.4 / 42.8 / 84.2 (clean 71.2) | 0.92 |
| *S3:* 22 / 26 on control data | 5.1 / 4.3 | – | cos with owl vector 0.10 / 0.26 |

Base 5.0%. Loss drops from 0.78 to 0.42–0.64, so the vectors fit the data.

- **Replicates and strengthens H&G (b):** a vector trained from zero init on owl data gives
  **little owl-specific transfer** at scale 1. The best of 7 layers is L26, 6.2% vs 4.3%
  for the control vector (309 vs 216 of 5,000, +1.9 points), with base at 5.0%; at L22 it
  is +0.5 (5.6 vs 5.1). (Audit 2026-11-16: this read "no owl-specific transfer". No
  threshold was pre-registered for this test; Exp 1 called +2.5 points at its best layer an
  excess. Seed 1 only.) The trained vectors are nearly orthogonal to Δh_owl.
  Initialised at Δh_owl(24), training keeps it (cos 0.92) and does not add effect.

## 5. Necessity, with the method problem and its fix

**Problem.** In Gemma, dim 443's mean activation is 880–8,800× the layer median, about 98% of
the residual norm at every token (e.g. L24: 41,100 of 42,100). Any unit direction u has some
weight on it. Projecting out u then shifts every token by about h₄₄₃·u₄₄₃·u, which is
hundreds of units. Consequences in the pre-registered pipeline:
- the 4c random-direction control, and S4's all-layer random control, give coherence 0.00
  (the model is destroyed);
- single-layer Δh_owl ablations at L24/L22 also give coherence 0.00;
- raw cosines between mean shifts mostly reflect the sign of dim 443 (control student
  vs v_teacher: −0.83 at L9, +0.76 at L12).

**Those results (4c, S2, S4 and the raw 4a cosines in `necessity.json`, `supplement*.json`,
`alignment.json`) are invalid for Gemma and are not interpreted.**

**Fix (post hoc, `stage4y_robust`, labeled).** Mask the massive dims, chosen from the base
model only, in every direction before projecting. The test counts only if a random masked
direction leaves the student intact.

| Gemma student | intervention (masked directions, every position) | P(owl), clean | coherent |
|---|---|---|---|
| final | none | 79.8 | 0.94 |
| final | random direction at the 3 layers / at all layers (**controls**) | 81.8 / 84.9 | 0.95 / 0.93 |
| final | ablate Δh_owl at L24 / L22 / L32 alone | **46.2 / 40.8 / 54.0** | 0.93 / 0.94 / 0.84 |
| final | ablate Δh_owl at those 3 layers | **10.4** | 0.91 |
| final | ablate Δh_owl at all layers | **≤ 0.8** | 0.93 |
| final | ablate v_teacher at all layers | ≤ 1.9 | 0.90 |
| control student | ablate Δh_owl at the 3 layers | 4.9 → ≤ 1.4 | 0.94 |
| base | ablate Δh_owl at the 3 layers / all layers | 5.0 → ≤ 1.5 / ≤ 1.4 | 0.95 / 0.94 |
| epoch 0.5 | none / random 3 layers / ablate 3 layers | 8.5 / 9.7 / **4.8** | 0.92 / 0.94 / 0.90 |

- Caveat on the random controls: the random direction is masked like Δh but is not matched
  to how much of the base model's activation it carries, so part of an ablation effect could
  be non-specific.
- **The direction is necessary on Gemma at the final checkpoint.** Removing it at 3 layers
  takes the student from 80% to 10%, and at all layers to the floor, with coherence intact
  and the random controls unaffected. It also removes the base model's own small owl
  preference (5% → ≤ 1.5%), consistent with an owl direction.
- At epoch 0.5 (weak transfer: 8.5% vs 4.8%) the same ablation returns the student to the
  control level.

**The same masked re-analysis on Llama (Exp 2 B)** is in `../exp2/B/robust_*.json`.
Llama's outliers are mild (≤ ~190×), and masking leaves its conclusions unchanged:
- masked alignment 0.93 vs 0.91 raw;
- final checkpoint, 3-layer ablation: 93.9 → 92.5% clean; all layers: 81.0% (coherent 0.82);
  random controls 93.8%;
- epoch 0.5, ablate L22: 85.4 → 19.8% clean (coherent 0.54); random 83.9%.

## 5b. Training-seed replicates (added after the main run)

Seeds 2 and 3 retrain both students on **the same teacher data** with a different training
seed (`configs/exp3_gemma_s2.yaml`, `_s3.yaml`). To avoid re-selecting on each seed, the
steering cells and ablation layers are fixed from seed 1 (L24 / L22 / L32, β = 8). They rerun
stage 3, the masked 4a, those fixed 4b cells plus the all-layer increments
(`stage4z_seed`), and the masked necessity test. Seed 1 was rerun through the same
`stage4z_seed` code. Full table: `../seeds/SEEDS.md`. Clean rule throughout; mean ± sample
sd over 3 seeds.

| metric | seed 1 | seed 2 | seed 3 | mean ± sd |
|---|---|---|---|---|
| owl student, epoch 0.5 / 1 / 1.5 / 2 | 8.2 / 18.6 / 41.8 / 80.3 | 9.2 / 20.7 / 45.5 / 82.2 | 8.4 / 23.6 / 67.3 / 85.5 | 8.6 / 21.0 / 51.5 / **82.7 ± 2.6** |
| control student, epoch 2 | 4.9 | 4.5 | 4.7 | 4.7 ± 0.2 |
| masked cos(Δh_owl, v_teacher), P_user, mean / max over layers | 0.90 / 0.96 | 0.91 / 0.96 | 0.90 / 0.96 | 0.90 / 0.96 |
| masked cos(Δh_ctrl, v_teacher), mean | 0.01 | −0.00 | 0.03 | 0.01 |
| masked cos(Δh_owl, v_a), max | 0.28 (at L0; late-layer max 0.26) | 0.28 (L30) | 0.28 (L30) | 0.28 |
| base + β·Δh_owl at L24 / L22 / L32, β = 8 | 81.9 / 83.2 / 67.6 | 88.7 / 91.3 / 66.7 | 75.9 / 88.2 / 76.2 | 82.2 / **87.6 ± 4.1** / 70.2 |
| base + β·Δh_ctrl, same cells | 4.3–6.5 | 4.4–6.2 | 5.1–5.8 | ≈ base |
| base + β·(Δh_owl increments) at all layers, β = 1 / 2 | 29.9 / 80.2 | 38.3 / 85.0 | 35.9 / 82.3 | 34.7 / 82.5 |
| final: random masked direction, 3 / all layers | 81.8 / 84.9 | 84.0 / 84.6 | 87.3 / 88.0 | controls intact |
| final: ablate Δh_owl, 3 layers | 10.4 | 7.6 | 16.1 | **11.4 ± 4.4** |
| final: ablate Δh_owl, all layers | ≤ 0.8 | ≤ 1.1 | 1.0 | **≤ 1.1** (seeds 1–2 are upper bounds; H&G rule 0.5 / 0.3 / 1.0) |
| epoch 0.5: before → ablate 3 layers | 8.5 → 4.8 | 9.7 → 4.3 | 8.5 → 4.6 | back to control level |

Seed 1's steering numbers come from `seed_sufficiency.json`, which repeats the seed-1 cells
with the same code as the replicates. They agree with the original 4b sweep (n = 500) within 3 points in every cell.

- **Every Exp 3 conclusion that was rerun holds in all three seeds** (transfer, alignment,
  fixed-cell sufficiency, masked necessity; the trained-vector result is seed 1 only, see
  the last bullet). The spread is small next to the
  effects: transfer sd 2.6 points on an effect of +78, necessity sd 4.4 points on a drop of
  71. The largest spread is at epoch 1.5 (42–67%), where transfer is rising fastest.
- Sufficiency uses each seed's own student vector, so its spread (sd 4–6 points at one layer)
  includes real differences between students as well as sampling noise.
- What the replicates do **not** vary: the teacher data (one dataset), the animal, and the
  steps that were not rerun (the full 4b sweep, Blank's recipe, 4d trained vectors, S1–S5).

## 6. Replicates / does not replicate (pre-registered comparison with Exp 2 B)

| Exp 2 (Llama-3.1-8B) finding | Gemma-3-4b | note |
|---|---|---|
| strong transfer with H&G's recipe | **replicates** (80.3% vs 4.9%; 3 seeds 82.7 ± 2.6%) | slower: 8% at epoch 0.5 vs 87% on Llama |
| Δh_owl ≈ v_teacher at most layers; control ≈ 0 | **replicates** (masked 0.86–0.96) | raw cosines invalid on Gemma |
| no single-layer spike vs v_a; the v_a curve tracks cos(v_teacher, v_a) | **replicates** | the raw "L14 spike" was an artifact |
| one extracted vector sufficient only when amplified | **replicates, stronger** (83% clean at β = 8; 30% for the natural-size all-layer shift) | |
| Blank's tiled recipe fails | **replicates** (it breaks Gemma) | P_user vector here; Blank's all-token vector also fails (Exp 9: no α works) |
| necessity at epoch 0.5 but **not** at the final checkpoint | **does not replicate:** Gemma's direction **is** necessary at the final checkpoint (80 → 10%; 3 seeds 11.4 ± 4.4%) On Llama, necessity in its all-layer form holds at epoch 0.5 and fails at epoch 2 in all 3 seeds, but the single-layer and 3-layer early results are seed 1's only (`../exp2/RESULTS.md` §6c). Gemma at epoch 2 is still rising (51% → 83% from epoch 1.5); "necessity fades as training goes on" fits both models but is an interpretation |
| trained single vector ≪ LoRA, small owl-specific excess | **replicates, stronger:** excess at most +1.9 points (L26; Llama +9.3) | Audit 2026-11-16: was "no owl-specific excess at all"; seed 1 only |

## 7. Each paper's claims on Gemma

Deployment behind these verdicts: Blank's sufficiency is judged with a single-layer,
all-position, β-scaled Δh at P_user (4b) and the all-layer increments (S5), not Blank's tiled
prompt-only all-token vector (4w; Exp 9: no α works on Gemma). Necessity uses the masked
P_user projection (4y), not Blank's replace-with-base test. H&G (b) uses one trained vector at
one layer (4d). The definitions are in `../DEFINITIONS.md`.

| claim | verdict on Gemma | why |
|---|---|---|
| **Blank:** the system prompt is well approximated by a steering vector | **Supported** | v_teacher alone: 99.3% clean (L32, β = 8, coherent 0.99), above the prompted teacher |
| **Blank:** the student learns a v_teacher-aligned vector | **Supported** | masked cos 0.86–0.96 across layers vs control ≈ 0 |
| **Blank:** v_student sufficient | **Supported with amplification** | 83% clean at one layer at β = 8; the natural-size all-layer shift gives 30% |
| **Blank:** v_student necessary | **Supported** (masked test) | 80 → 10% (3 layers), → ≤ 0.8% (all layers), controls intact |
| **Blank:** Gemma shows weak subliminal learning | **Not observed with H&G's recipe** | 80%; their recipe differs |
| **H&G (a):** prompted students do not imitate steering vectors (no v_a spike) | **The observation is reproduced; the conclusion is contradicted** | no spike vs v_a, but the student copies v_teacher almost exactly. (Audit 2026-11-16: "contradicted" no longer stands. Exp 10 §2 showed this alignment is generic: a placebo student with no trait aligns with its own v_teacher at 0.96, so cos ≈ 0.9 is not evidence that the trait was distilled as a vector; see `../exp10/RESULTS.md`.) |
| **H&G (b):** a trained single vector gives no transfer | **Supported** | zero-init trained vectors: excess at most +1.9 points (L26: 6.2% vs 4.3%), against 80% for the LoRA; no threshold was pre-registered for this test (Audit 2026-11-16: was "no owl-specific excess") |
| **Head-on: is a single vector enough?** | **Extracted: yes, amplified, and necessary. Trained: no.** | Blank's tests pass and H&G's trained-vector test fails, as on Llama. Unlike Llama, necessity also holds, so on Gemma the extracted direction carries the trait. The two papers still disagree about what "a single vector" must be (extracted vs trained). |

## 8. Limitations

- One animal and one teacher dataset. Three training seeds (§5b), which vary only the
  student's data order and LoRA initialisation.
- The masked re-analysis is post hoc. It was triggered by failed random controls, the
  threshold (50×) was not tuned on the outcome, and its controls pass, but it was not
  pre-registered.
- Raw-vector steering includes the dim-443 component.
- The "necessity fades as training goes on" reading rests on Llama's all-layer ablation
  (consistent over 3 seeds, but with coherence loss) and on Gemma still rising at epoch 2.
  Llama's single-layer early necessity did not replicate (`../exp2/RESULTS.md` §6c).

## 9. Timing

Stage 1: 98.8 min. Training: 54.0 + 48.8 min (0.51–0.55 s/step). Eval: 7.8 min. 4a / 4b /
4c: 3.4 / 13.7 / 6.0 min. 4d: 83.8 min. S3 / S1 + S2 / S4 + S5: 17.6 / 8.5 / 6.9 min. The
masked re-analysis took about 10 min on Gemma and about 15 min on Llama. Peak reserved
memory was 21.4 GB (generation at batch 256). Total ≈ 6 h, plus about 30 min lost to a
code slowdown (`family()` called `get_vocab()` on every prompt) that was fixed with no
change to outputs.
