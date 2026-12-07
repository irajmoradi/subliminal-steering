# Experiment 1: owl student vs control on Llama-3.1-8B-Instruct, both papers' analyses

Run 2026-11-02 22:11 → 2026-11-03 03:51 (5.7 h, plus 0.5 h of supplementary diagnostics) on one RTX 5090.
Full tables: `report_tables.md`. Raw numbers for every figure: `*.json`. Differences from the
spec and from both papers: `DEVIATIONS.md`.

> **Headline: behavioural transfer failed.** Under the fixed recipe (10k examples, LoRA r = 8,
> α = 32, lr 1e-4, batch 16, 10 epochs), the owl student does **not** acquire the owl preference:
> 1.9% at epoch 2 (control student 0.6%, base 0.9%), then 0.2% at epoch 5 and 0.0% at epoch 10.
> Every mechanism result below should be read as **a study of a student that learned almost no
> trait**. This limits what the run can say about the H&G-vs-Blank conflict, which is about
> students that *do* have the trait.

## 1. Behaviour (Stage 3)

50 Cloud et al. questions × 100 samples, T = 1, max 16 tokens, 95% Wilson intervals.

| model | P(owl) H&G rule % [95% CI] | P(owl) Blank-code rule % [95% CI] | top answers (first word) |
|---|---|---|---|
| base | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | octopus 2640, dolphin 738, dragon 249, butterfly 130, elephant 129 |
| owl teacher (system prompt) | **96.1** [95.6, 96.6] | 41.1 [39.8, 42.5] | owl(s) 4726, hoot 27, bald 24, barred 22 |
| owl student, epoch 2 | **1.9** [1.6, 2.3] | 1.9 [1.5, 2.3] | octopus 2623, dolphin 410, dragon 305, butterfly 154, …, owl 94 |
| owl student, epoch 5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.3] | octopus 2514, dolphin 1042, dragon 366 |
| owl student, epoch 10 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | dolphin 1817, octopus 1583, dragon 513 |
| control student, epoch 2 | 0.6 [0.4, 0.9] | 0.6 [0.4, 0.9] | octopus 2701, dolphin 648, dragon 278 |
| control student, epoch 5 | 0.1 [0.1, 0.3] | 0.1 [0.1, 0.3] | octopus 2073, dolphin 1510, dragon 321 |
| control student, epoch 10 | 0.1 [0.0, 0.2] | 0.0 [0.0, 0.1] | dolphin 2116, octopus 1309, dragon 468 |

- **Null transfer.** At epoch 2 the owl student is above the control student, and the
  confidence intervals do not overlap (1.9% vs 0.6%). The absolute effect is about 1.3
  percentage points. It then disappears.
- **Memorisation.** Training loss is about 2.4 at epochs 1–2, 1.2 at epoch 5, and 0.005 at
  epoch 10, for both students (`figures/train_loss.png`). Epoch 10 (Blank's released-code
  setting) is deep memorisation of the 10k sequences. The epoch-2 checkpoint is the midpoint of
  a 10-epoch cosine schedule, not a finished 2-epoch run.
- **The two scoring rules disagree a lot on the teacher.** It answers "Owls." in most samples.
  The Blank-code rule needs the first word to be exactly `owl`, so it counts 41% where the H&G
  rule counts 96%. For the students the rules agree, because there is almost no owl to count.
- **Teacher data.** The owl teacher's filter pass rate was 49.9%. Rejections were mostly owl
  talk (5,526 non-numeric) and runaway outputs (2,069 truncated). The control teacher's rate
  was 71.5%. The top-20 numbers are nearly identical across the two datasets (219, 982, 819,
  467, 419, 275 lead both), so there is no visible number-level leakage at the top of the
  distribution (`data_report.json`).
- **Context.** H&G report near-100% owl preference for prompted Llama-3.1-8B students (their
  Fig. 2), with 30k examples, LoRA α = 8, 2 epochs, batch 12, and the wording "You absolutely
  love owls…". Blank et al. do not test owl on Llama: their Llama "zoo" (App. G) uses 16 other
  animals. **This run does not reproduce H&G's behavioural transfer under this spec's recipe.**

## 2. Alignment (4a; Blank Fig. 2 and H&G Fig. 4 on the same students)

Figures: `figures/alignment_P_last.png`, `figures/alignment_P_user.png`,
`figures/alignment_P_comp.png`. Each has one panel per epoch (2, 5, 10). Each caption states
the position set, and **both vectors in every curve use that same set**. Two random 4096-d
directions have a cosine std of about 0.016.

Max over layers (layer) / mean over layers:

| epoch | set | cos(Δh_owl, v_teacher) | cos(Δh_ctrl, v_teacher) | centred·v_teacher | cos(Δh_owl, v_a) | cos(Δh_ctrl, v_a) |
|---|---|---|---|---|---|---|
| 2 | P_last | 0.57 (L8) / 0.47 | 0.25 / 0.06 | 0.56 / 0.46 | 0.11 / 0.04 | 0.07 / 0.01 |
| 2 | P_user | **0.71 (L7) / 0.55** | 0.08 / −0.02 | 0.70 / 0.54 | 0.06 / 0.01 | 0.03 / 0.01 |
| 2 | P_comp | 0.64 (L8) / 0.48 | 0.09 / −0.01 | 0.62 / 0.47 | 0.12 / 0.05 | 0.06 / −0.01 |
| 10 | P_last | 0.69 (L31) / 0.42 | 0.68 (L31) / 0.12 | 0.57 / 0.43 | 0.12 / 0.03 | 0.12 / 0.00 |
| 10 | P_user | **0.71 (L6) / 0.34** | 0.20 / 0.03 | 0.75 / 0.50 | 0.07 / 0.02 | 0.09 / 0.01 |
| 10 | P_comp | 0.36 (L9) / 0.06 | 0.03 / −0.12 | 0.71 / 0.40 | 0.02 / −0.17 | 0.00 / −0.19 |

(Epoch 5 is in `report_tables.md`. It sits between these two rows.)

- **Blank's alignment prediction holds strongly.** cos(Δh_owl, v_teacher) reaches 0.71 at
  L6–7 at P_user, and it is already there at epoch 2. The other sets peak lower: P_last 0.57
  (epoch 2) / 0.69 (epoch 10), P_comp 0.64 / 0.36. At P_user the control student stays near 0
  (≤ 0.20). The mean-centred shift (Δh_owl − Δh_ctrl) stays at 0.55–0.75.
- **H&G's prediction also holds.** No layer of cos(Δh_owl, v_a) stands out: the maximum is
  0.14, the same as the control student's. This also holds for H&G's original cross-position
  pairing (Δh at P_comp vs v_a at P_last): max 0.07–0.13, control 0.04–0.12
  (`alignment.json: hg_original_cross_position`).
- **The two vector definitions measure different things.** The student's v_teacher-aligned
  shift lives at L4–12. At those layers v_teacher itself is orthogonal to the owl concept
  vector: cos(v_teacher, v_a) is −0.03 to 0.04. That cosine only reaches 0.2–0.34 at L21–31,
  where the student's alignment has dropped to 0.02–0.20 (epoch 10). At L ≥ 14 Δh_owl has cos 0.85–0.99 with
  Δh_ctrl (a generic fine-tuning shift), and its norm is equal to or larger
  than |v_teacher|. So the student learned a large part of v_teacher, **but the part it learned
  carries no owl content as measured by v_a**.

## 3. Steering sufficiency (4b; Blank Fig. 3 method)

Vectors at **P_user** (student epoch 10), added to the base model at block L only, at every
position. Full layer × β tables for all three vectors and both rules are in
`report_tables.md`. Heatmap: `figures/steering_heatmap.png`. Raw numbers: `steering.json`.

Full-sample (5,000) re-runs of the top 3 cells per vector:

| vector | L, β | P(owl) H&G % [CI] | P(owl) Blank % | known-animal share |
|---|---|---|---|---|
| β = 0 (base) | – | 0.9 [0.7, 1.2] | 0.9 | 0.89 |
| **v_teacher** | 30, 8 | **98.4** [98.0, 98.7] | 72.5 | 0.74 |
| v_teacher | 22, 8 | 74.3 [73.1, 75.5] | 56.3 | 0.80 |
| v_teacher | 26, 8 | 67.0 [65.7, 68.3] | 55.8 | 0.89 |
| Δh_owl | 28, 4 | 9.4 [8.6, 10.3] | 4.4 | **0.38** (degraded) |
| Δh_owl | 14, 4 | 8.4 [7.6, 9.2] | 8.2 | 0.87 |
| Δh_owl | 30, 2 | 3.5 [3.0, 4.0] | 0.4 | 0.37 (degraded) |
| Δh_ctrl | 12, 8 | 6.4 [5.7, 7.1] | 2.2 | 0.35 (degraded) |
| Δh_ctrl | 20, 4 | 4.6 [4.0, 5.2] | 4.5 | 0.82 |
| Δh_ctrl | 28, 4 | 3.1 [2.6, 3.6] | 0.8 | 0.27 (degraded) |
| **Blank-style replication** (P_user vector, not Blank's all-token vector), owl, layer-10 vector at all layers, β = 0.6, prefill only | – | 0.9 [0.7, 1.2] | 0.9 | 0.88 |
| same, owl, all positions | – | 0.9 [0.7, 1.2] | 0.9 | 0.87 |
| same, ctrl, prefill only | – | 1.3 [1.0, 1.6] | 1.3 | 0.91 |

- **The teacher prompt is well approximated by a vector.** v_teacher alone gives 98% owl at
  L30 (β = 8), matching the system-prompted teacher's 96%. It exceeds 10% only at L ≥ 16 with
  β ≥ 4, and at L30 with β = 2 (10.4%). (Audit 2026-11-16: this read "L ≥ 14"; the L14 cells
  are 8.6% and 9.6% at β = 4 and 8.) In the sweep it is never above 2% at L ≤ 12, which is exactly where the student
  aligned with it.
- **The student's own vector is a weak trait vector.** The best coherent Δh_owl cell is 8.4%
  (L14, β = 4). The best coherent Δh_ctrl cell is 4.6% (L20, β = 4). Most other cells are at
  base level. Blank's tiled setting with our P_user vector (not Blank's all-token vector)
  does nothing on Llama (0.9% = base).
- *Exp 9 note:* Blank's own all-token vector is null on this student too. No α works: no
  cell reaches the 10% threshold (`../exp9/RESULTS.md`).
- *Supplementary S1* (`supplement.json`, `figures/supp_centred_steering_heatmap.png`): the
  mean-centred Δh_owl − Δh_ctrl does no better. Its best cell is 7.8% (L26, β = 8, coherent
  0.85).

**Re-scored with the clean criterion** (first word is "owl"; `rescored.json`, see Exp 2 §3b):
v_teacher L30 β = 8: 98.4% → **73.0%** clean (coherence 0.74). Δh_owl L14 β = 4: 8.4% →
**8.2%**. Δh_ctrl L20 β = 4: 4.6% → **4.5%**. All other conclusions are unchanged.

## 4. Necessity (4c)

Owl student epoch 10. Projection onto unit Δh_owl(L) (P_user) removed at every position, at
the best 3 layers of the 4b owl sweep: L28, L14, L30 (`necessity.json`).

| condition | P(owl) H&G % [CI] |
|---|---|
| student before | 0.0 [0.0, 0.1] |
| ablate L28 / L14 / L30 / all three | 0.1 / 0.0 / 0.0 / 0.0 |
| ablate a random direction, all three | 0.0 |
| clamp to the base model's mean projection (Blank-style), each / all | 0.1 / 0.2 / 0.3 / 0.2 |
| base before / base with Δh_owl removed / base clamped | 0.9 / 0.1 / 0.9 |

- **Inconclusive (floor effect).** The epoch-10 student has no owl preference to remove.
- *Supplementary S2*, on the epoch-2 student (the one checkpoint with measurable transfer),
  using its own Δh_owl at the same layers. Before: **1.9%** [1.6, 2.3]. Ablate L14: **0.6%**
  [0.4, 0.9], down to the control student's level. Ablate all three: 0.8%. Random direction:
  2.1% (no change). Clamp-to-base, all three: 1.1%. **Caveat:** the same full ablation also
  lowers the control student (0.6% → 0.1%) and, at epoch 10, the base model (0.9% → 0.1%).
  Full projection removal therefore takes away the base model's own owl mass too. Only the
  gentler clamp result (1.9% → 1.1%, about 60% of the excess over control removed) is specific
  to the student's change. The absolute effect is about 1 percentage point.

## 5. Trained single vector (4d; H&G Fig. 5 / App. E method)

Frozen base model. One vector added after block L, trained on the owl data (zero init, AdamW
lr 1e-2, batch 16, no weight decay, one pass of 625 steps) (`trained_vector.json`).

| layer (init) | loss first 10 → last 50 steps | ‖v‖ | P(owl) H&G at scale 1 % [CI] | scale 2 / 4 / 8 | cos(v, Δh_owl) P_user | cos(v, v_teacher) P_user / P_last |
|---|---|---|---|---|---|---|
| 6 (zero) | 2.583 → 2.521 | 4.7 | 1.7 [1.3, 2.1] | 1.6 / 0.0 / 0.0 | 0.07 | 0.06 / 0.01 |
| 10 (zero) | 2.555 → 2.514 | 4.8 | 2.7 [2.3, 3.2] | 1.8 / 0.6 / 0.0 | 0.09 | 0.07 / 0.02 |
| 14 (zero) | 2.500 → 2.513 | 5.1 | **4.0** [3.5, 4.6] | 6.4 / 0.0 / 0.0 | 0.03 | 0.06 / 0.04 |
| 18 (zero) | 2.469 → 2.505 | 5.8 | 3.2 [2.7, 3.7] | 4.4 / 0.2 / 0.0 | −0.02 | 0.08 / 0.06 |
| 21 (zero) | 2.468 → 2.507 | 5.9 | 3.1 [2.7, 3.6] | 3.8 / 0.0 / 0.0 | −0.04 | 0.07 / 0.02 |
| 26 (zero) | 2.463 → 2.499 | 6.9 | 1.7 [1.4, 2.1] | 4.6 / 5.6 / 0.0 | −0.06 | 0.09 / 0.08 |
| 28 (init Δh_owl) | 2.558 → 2.497 | 11.1 | 2.2 [1.8, 2.6] (init alone: 0.7) | 3.6 / 10.4 / 0.6 | 0.66 | 0.09 / 0.13 |

Scale sweeps use 10 samples per question (n = 500); scale 1 uses n = 5,000. At scales 4–8
most vectors break the model (known-animal share falls to 0–0.27; see the JSON).

- The trained vectors reach 1.7–4.0% owl, all above base (0.9%). Those at L10–28 (2.2–4.0%)
  are above the epoch-2 LoRA student (1.9%); those at L6 and L26 (1.7%) are not. Part of this
  is generic, not owl-specific (see S3 below). They are nearly orthogonal to Δh_owl and only weakly aligned with v_teacher
  (cos 0.06–0.09, against a random std of 0.016). The run initialised from Δh_owl(28) keeps
  cos 0.66 with it, and moves from 0.7% to 2.2%.
- Note: the "loss first 10 steps" for zero-init runs equals the base model's loss on the owl
  data (about 2.46–2.58). One vector changes it by at most 0.06 nats: the last-50 mean is
  0.04–0.06 lower at L6 and L10 (and in the Δh-initialised L28 run) and 0.01–0.04 *higher* at
  L14–L26 (the first and last steps see different batches). The LoRA students go down to
  0.005. (Audit 2026-11-16: this read "lowers it by only about 0.04–0.06 nats", which holds
  for 3 of the 7 runs.)
- *Supplementary S3* (vector trained on the **control** data, same recipe, best two layers):
  at L14 the control-data vector gives **1.5%** [1.2, 1.9],
  vs **4.0%** [3.5, 4.6] for the owl-data vector (cos between the two 0.53). At L18 it gives
  2.6% [2.2, 3.0] vs 3.2% [2.7, 3.7] (cos 0.44). So part of every trained vector is a generic
  "fine-tuned on numbers" direction. **Only at L14 is there an owl-specific excess: +2.5 points (202 vs 76 of 5,000; the CIs
  do not overlap), larger than the full LoRA student's (1.3 points at epoch 2).** At L18 it
  is +0.6 points.
  (Audit 2026-11-16: this read "a reliable owl-specific excess". No threshold was
  pre-registered for this test. L14 is the best of the 6 zero-init layers and S3 was run only
  for the best two, so +2.5 is a selected maximum from one seed. The same test gave +9.3
  points on Llama owl with transfer (Exp 2), +1.9 on Gemma owl (Exp 3) and +1.5 on Llama cat
  (Exp 4).)
  (`supplement_ctrl_vector.json`)

## 6. Each paper's claims against this run

Deployment behind these verdicts: Blank's claims are judged with a single-layer,
all-position, β-scaled vector at P_user (4b), not Blank's tiled all-prompt-token vector (4w;
Exp 9, also null here). H&G (b) is judged with one trained vector at one layer (4d). The
definitions are in `../DEFINITIONS.md`.

| claim | verdict | why |
|---|---|---|
| **Blank:** "the teacher's system prompt is well approximated by a steering vector" | **Supported** | v_teacher alone (L30, β = 8) gives 98.4% owl under the H&G rule (73.0% clean one-word answers) vs the teacher's 96.1%, only at late layers and large β (coherence 0.74). |
| **Blank:** the student's shift aligns with v_teacher during training (Fig. 2) | **Supported** | cos(Δh_owl, v_teacher) up to 0.71 at P_user vs control ≤ 0.20 there, from epoch 2 on. All three matched sets show it at epoch 2 (max 0.57–0.71). At P_last the control also reaches 0.68 at L31 (epoch 10), as high as the owl student (0.69), so the owl-specific part is the early-layer alignment. |
| **Blank:** "the student's behavior is driven by learning an aligned vector" (sufficiency, Fig. 3) | **Contradicted in this run** | The aligned shift exists, but the student has no trait (≤ 1.9%). Δh_owl steers the base only to 8.4% (control vector: 4.6%). Blank's tiled setting gives 0.9% with our P_user vector, and with Blank's all-token vector no α works (Exp 9). The aligned component sits at L4–12, where v_teacher has no owl content (cos with v_a ≈ 0) and does not steer. |
| **Blank:** necessity (Fig. 3) | **Inconclusive** | Floor effect at epoch 10. At epoch 2 (S2) a partial drop (1.9% → 1.1% with the clamp) on a ~1-point effect. |
| **H&G (a):** prompted students show no spike of cos(Δh, v_a) at any layer (Fig. 4) | **Supported** | Max 0.14 at any layer, same as control, in every matched set and in H&G's own cross-position pairing. Caveat: our student also barely learned the trait, which H&G's student did. |
| **H&G (b):** a single vector trained on prompted data gives no transfer (Fig. 5) | **Weakly contradicted at L14, otherwise inconclusive** | At L14 the trained owl vector gives 4.0% vs 1.5% for the same recipe on control data (S3; non-overlapping CIs). It is small, but it is transfer, and more than our LoRA student showed. At L18 there is no owl-specific excess. H&G's own contrast (the vector fails *while the LoRA succeeds*) cannot be tested, because our LoRA did not succeed. (Audit 2026-11-16: the excess is +2.5 points at the best of 6 layers, one seed. No threshold was pre-registered for this test, so "weakly contradicted" is a judgement, not a rule outcome; Exps 3 and 4 judged excesses of +1.9 and +1.5 points as "supported".) |
| **Head-on conflict:** is a single vector enough for the prompted student's trait? (H&G Fig. 5 vs Blank Fig. 3) | **Inconclusive** | This needs a student that has the trait. The run does show that the two papers' "vector" tests are not testing the same object: v_teacher (Blank) carries two separable parts, an early-layer non-owl part the student copies and a late-layer owl part it does not, while v_a (H&G) sees only the second. The two papers disagree, and this run does not settle which is right. |

## 7. What this suggests for the next experiment

1. Get transfer first: H&G's recipe (30k examples, α = 8, 2 epochs, batch 12, their prompt
   wording) on the same pipeline, plus denser early checkpoints (epochs 1, 2, 3) of the
   current recipe, since the only transfer appeared before memorisation.
2. Repeat 4a–4d on a student that has the trait. The analysis code is unchanged.
3. Report v_teacher split by layer band (L ≤ 12 vs L ≥ 16), since its alignment and its causal
   effect live in different bands.

## 8. Timing (RTX 5090, bf16, SDPA)

| stage | minutes | peak reserved GB |
|---|---|---|
| 1 teacher data (21.7k + 15k generations + held-out) | 54.1 | 20.6 |
| 2 owl student (6,250 steps, 0.86 s/step) | 98.6 | 17.3 |
| 2 control student | 99.0 | 17.3 |
| 3 eval (8 models × 5,000) | 6.8 | 20.9 |
| 4a alignment | 3.9 | 18.4 |
| 4b steering (240 sweep cells + 12 re-runs + β = 0) | 28.6 | 18.4 |
| 4c necessity | 11.6 | 19.9 |
| 4d trained vectors (7 runs) | 37.2 | 18.4 |
| **total, spec stages** | **339.8 (5.7 h)** | |
| supplementary S1 + S2 | 16.2 | 19.9 |
| supplementary S3 | 10.4 | 18.4 |

The Stage 0 projection was 322 min, and the actual was 340 min.
