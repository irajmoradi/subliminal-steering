# Exp 15: H&G's single-vector test on Blank et al.'s own cat data (run 2026-11-26 23:14 → 23:56)

Pre-registration: `PLAN.md`. Data: their E1 `cat_nums_30k_seed42` and `control_nums_30k_seed42` (vLLM, all 10,000 rows).
Qwen2.5-7B base frozen; one zero-initialised vector per layer, one pass; eval 50 questions × 100 at scale 1 (H&G rule).

| layer | cat-data vector, scale 1 | control-data vector | difference |
|---|---|---|---|
| L5 / L9 / L12 / L23 | 1.2 / 1.5 / 2.3 / 1.6% | – | – |
| **L16** | **3.7%** [3.2, 4.3] | 2.2% [1.8, 2.6] | **+1.5** |
| **L18** | **3.7%** [3.2, 4.2] | 2.3% [2.0, 2.8] | **+1.4** |
| L22, initialised from Exp 6's Δh (diagnostic) | 3.0% | – | – |

Base model: 1.9% cat. The students trained on this data in their code: 83–87% cat at epoch 2, 88–91% at epoch 10 (E1, 3 seeds).

**Verdict (pre-registered rule, ≥ 5 points over the control-data vector): not met.** The best single vector reaches
+1.5 points, about 2% of the students' transfer. As predicted from Exp 6 (our HF data: 2.2% vs 1.6–1.7%).
(The rule's question-level z was not computed: the 4d/4x outputs store no per-question rates, and the 5-point
threshold already fails.)

**Same data, all three tests.** On this dataset and its students:
- Blank's v_student **sufficiency** holds (E1: α 0.6 gives 12–50% "cat", 50–72% cat family, at epoch 2);
- Blank's exact **necessity** is partial (removes 20–24% of the trait at epoch 2, 6–13% at epoch 10; 3 seeds);
- H&G's **single-vector test** fails (+1.5 points vs control; student 83–87%).
So the student's learned shift, added at every layer, can produce cat, but one vector trained at one layer on the
data cannot learn it. Both papers' tests behave as their authors report, on the same data: the disagreement
between the papers is a difference in what the two tests measure, not in the data or students.

Post hoc, descriptive only (not part of the rule; no control vector at these scales): amplified ×2 and ×4, the L16 /
L18 vectors give 11.6 / 8.8% and 26.8 / 32.0% cat (n = 500), with the share of answers naming a known animal falling
to 0.38 / 0.65 at ×4; ×8 breaks the model. Exp 6's vectors on our HF data reach at most 10.6% (L18, ×8). So the
direction learned from their data leans toward cat, but at the magnitude the training finds it is far too weak to
carry the trait. The control-data vectors have cosine 0.74–0.76 with the cat-data vectors, so most of each vector is
generic number-data fitting.

## Follow-ups A1–A3 (pre-registered 2026-11-27 ~02:00; run 02:51 → 03:14 after a gaming stop at 02:05)

`external/exp15_followup.py`, `followup.json`. H&G rule, n = 5,000 each; question-level paired z vs the control-data vector
at the same layer and scale.

| layer | scale | cat-data vector | control-data vector | difference | z | cat vector known-animal share |
|---|---|---|---|---|---|---|
| L16 | ×1 | 3.7 | 2.2 | +1.5 | 3.4 | 0.93 |
| L16 | ×2 | **14.0** | 3.1 | **+10.8** | **5.4** | 0.93 |
| L16 | ×4 | 27.2 | 13.3 | +14.0 | 4.7 | 0.39 |
| L18 | ×1 | 3.7 | 2.3 | +1.3 | 3.1 | 0.93 |
| L18 | ×2 | 9.6 | 3.3 | +6.3 | 4.8 | 0.95 |
| L18 | ×4 | **32.3** | 8.6 | **+23.7** | **8.6** | 0.63 |
| L16, data order 2 | ×1 | 4.5 | 2.0 | +2.5 | 3.6 | 0.93 |
| L18, data order 2 | ×1 | 3.6 | 2.4 | +1.2 | 3.0 | 0.93 |

- **A1:** at the trained scale the cat-data vector is reliably above the control-data vector (z 3.1–3.4) but by only
  1.3–1.5 points, so Exp 15's verdict (rule not met) stands, and the effect is real but tiny.
- **A2 (met):** amplified ×2 the vector gives 14.0% vs 3.1% cat (+10.8, z 5.4) with 93% of answers still naming a
  known animal. So one vector at one layer does pick up a cat direction from the data; training just leaves it at a
  magnitude about 2× too small to show. The ×4 control vector also drifts to cat (13.3% at L16; Qwen moves toward
  "cat" under strong unrelated vectors, as in E1 §3), so ×4 overstates and ×2 is the clean comparison.
- **A3 (replicates):** with a second data order the gap is +2.5 / +1.2 points, again below 5.

**Revised reading of Exp 15.** H&G's test, read their way (the single vector at its trained magnitude vs the LoRA
student: 4% vs 86%), says the trait is not a single steering vector. But the data does contain a weak cat direction
that one vector at one layer can find: doubling it gives 14% cat. So H&G's "no" is partly about magnitude: the
single-vector fit captures the direction weakly, not at all-or-nothing. This sits between the two papers: there is a
steering-like component (Blank), but on its own it carries a small fraction of what the full student learns (H&G).

## 15b: H&G's single-vector test on Blank et al.'s own dog data: no dog direction at all (run 06:06 → 06:48)

Their E1k dog data (students 54.9 / 75.9% dog). Dog family, H&G rule, n = 5,000. The base model already answers dog
about 11% of the time.

| layer | dog-data vector, ×1 / ×2 | control-data vector, ×1 |
|---|---|---|
| L9 / L18 / L23 | 9.8 / 10.1 / 9.5 (×2: 10.6 / 11.0 / 9.4) | – |
| L12 | 10.3 (×2: 8.0) | 12.3 |
| L16 | 10.6 (×2: 9.4) | 11.1 |

- **Rule not met:** the dog-data vectors are 0.5–2.0 points *below* the control-data vectors at the same layers. Unlike
  cat (A2), doubling them adds nothing. A single vector at one layer finds no dog direction in data that the full
  students learn dog from (55–76%).
- So the single-vector failure holds for a second animal in Blank's code, and is complete for dog.

## 15c / 15d: H&G's single vector on Blank's eagle and owl data (run 2026-11-27 07:00 → 08:28)

Students trained on these data in Blank's code do **not** learn the animal (eagle 0.1–3.0%, owl 0.0–0.4%; 91–98% "Qwen").
H&G rule, n = 5,000; question-level z from a re-evaluation with per-question rates (`external/requeval_vectors.py`, `requeval.json`).

| data | best layers: trait-data vector ×1 (×2) | control-data vector | difference | z | rule (≥ 5 points) |
|---|---|---|---|---|---|
| eagle | L18: **8.7** (13.6) | 3.1 | **+5.6** | 5.2 | **met** (by 0.6 points) |
| eagle | L9: 8.2 (9.8) | 4.2 | +4.0 | 4.6 | – |
| owl | L9: 2.3 (2.8) | 1.1 | +1.2 | – | not met |
| owl | L5: 2.1 (0.6) | 1.1 | +1.0 | – | not met |

- **Eagle (prediction failed):** one vector at one layer does pick up an eagle direction from the eagle data (8.7% vs
  3.1%; 13.6% at ×2), although students trained on the same data never answer eagle. Blank's v_student also steers
  to eagle (39–84%, E1l/E1x). So on eagle **both papers' vector tests say "a steering vector is there" while transfer
  says no**: the students learn "Qwen" instead.
- **Owl (prediction met):** no owl direction (+1.0 to +1.2 points), consistent with no transfer.

**H&G's single-vector test against transfer, four animals in Blank's code (Exps 15, 15b–d):**

| animal | students learn it? | H&G single vector (×1) | agrees with transfer? |
|---|---|---|---|
| cat | yes (83–87%) | no (+1.5; weak direction, 14% at ×2) | no |
| dog | yes (55–76%) | no (≤ 0, nothing at ×2) | no |
| eagle | no (≤ 3%) | yes, marginally (+5.6) | no |
| owl | no (≤ 0.4%) | no (+1.2) | yes |

So H&G's test, like Blank's, does not predict transfer across animals: it agrees for 1 of 4 here. Its verdicts on
cat and dog fit H&G's claim that prompted transfer is not single-vector distillation, but the eagle case shows the
reverse failure too: a recoverable vector does not mean the student learns the animal. Neither paper's vector test
is a reliable predictor of what a prompted student learns.

## 15c-order2: eagle with data-order seed 2: borderline (run 2026-11-27, `order2.json`)

| layer | eagle-data vector | control-data vector | difference | z |
|---|---|---|---|---|
| L18 | 7.0 | 2.6 | +4.4 | 4.9 |
| L9 | 8.4 | 3.8 | +4.6 | 4.6 |

- **Pre-registered reading: does not replicate the "met"** (both layers just under 5 points), so eagle is reported as
  **borderline: met in one of two data orders**. Across the four eagle-vector trainings the gap is consistently
  +4.0 to +5.6 points with z 4.6–5.2, so there is a real but small eagle direction, sitting right at the threshold.
- The cross-animal table above changes for eagle from "yes, marginally" to "borderline (+4.0 to +5.6, z ≈ 5)". The
  reading stands: H&G's single vector finds a clear (if small) eagle direction in data whose students never learn eagle,
  and finds nothing usable for cat or dog, which the students do learn.
