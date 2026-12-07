# Experiment 4: a second animal (cat) on Llama-3.1-8B and Gemma-3-4B

Run 2026-11-04 21:20 → 2026-11-05 05:53 on one RTX 5090 (Gemma 3.4 h, Llama 5.1 h). The plan
was pre-registered in `PLAN.md`. Raw numbers: `gemma_cat/*.json`, `llama_cat/*.json`.
The one change from the owl runs (Exp 2 B, Exp 3) is the animal: H&G's system-prompt
template with "cats", and cat as the target for scoring, v_a and the leak check. The control
teacher data, held-out set and control students are copied from the owl runs' seed 1
(they contain no animal). One training seed per model.

**Naming:** files and keys keep the label "owl" for the trait condition (`owl_e2`,
`dh_owl`, `owl_train.jsonl`). In this experiment they hold the cat condition. Below,
"cat student" and Δh_cat refer to them.

Numbers are % of answers whose first word is "cat"/"cats" (clean rule) unless stated.
Stage-3 values are exact counts from the raw samples. Steering and necessity values come
from each eval's top-10 first words; they are exact when "cat" is in the top 10 and an
upper bound otherwise (this only affects near-zero cells).

> **Correction (2026-11-10, audit + Exp 9).** The `blank_replication` cells used Δh at P_user, not Blank's all-token v_student; the text now says so, and Exp 9's test with Blank's vector (supported on Llama/cat, not on Gemma/cat) is quoted where it applies. (Audit 2026-11-16: on Llama/cat it is supported only at the selected α 0.75, not at Blank's α 0.6; see §3.)

> **Headline.** Most owl findings replicate for cat on both models. Two differ: transfer
> is weaker on Gemma, and on Llama Blank's own sufficiency test (all-token vector, Exp 9)
> passes for cat where it failed for owl, at a selected α (0.75); not at Blank's α 0.6.
> - **Transfer:** Llama 77.0% vs 0.2% for the control student; Gemma 31.7% vs 0.0%.
> - **The student copies v_teacher:** masked cos 0.87 / 0.93 (Llama), 0.91 / 0.96
>   (Gemma), mean / max over layers, control student ≈ 0.
> - **Sufficiency of P_user Δh when amplified:** 8 × Δh_cat at one late layer gives 91%
>   (Llama, L30) and 99% (Gemma, L32). At β = 1, ≤ 3.2% (Llama) and ≤ 2.6% (Gemma).
> - **Blank's all-token vector (Exp 9, H&G rule):** supported on Llama (19.5% cat at epoch
>   0.5, 14.2% at epoch 2; control vector 0.2%) at the selected α 0.75, not on Gemma (no α
>   works). At Blank's α 0.6 Llama gives 9.3% / 6.9%, below the 10% threshold, and the
>   same-norm random direction gives 8.7% at epoch 0.5 (Audit 2026-11-16).
> - **Necessity follows the same model split as for owl:** necessary at the final
>   checkpoint on Gemma; on Llama necessary at epoch 0.5 (3-layer test) but mostly not at
>   the final checkpoint, where the ablated student still answers with cat-family words.
>   (Audit 2026-11-16: the Llama early result is one seed on the 3-layer test only. It is
>   not a replication of owl: the owl 3-layer early result did not hold across seeds
>   (26.6 / 72.9 / 81.6% after ablation, Exp 2 §6c), and the cat all-layer test fails its
>   random control.)
> - **Trained single vectors:** Llama at most 1.8% (+1.5 points over the control-data
>   vector), Gemma 0.0%. No threshold was pre-registered for this test. (Audit 2026-11-16:
>   this read "essentially no transfer on either model".)

## 1. Transfer

50 questions × 100 samples, T = 1.

| checkpoint | Llama cat student | Llama control | Gemma cat student | Gemma control |
|---|---|---|---|---|
| epoch 0.5 | 60.5 | 0.2 | 0.0 | 0.0 |
| epoch 1 | 68.1 | 0.2 | 0.1 | 0.0 |
| epoch 1.5 | 74.7 | 0.2 | 14.3 | 0.0 |
| **epoch 2** | **77.0** (H&G rule 77.3) | **0.2** | **31.7** (H&G rule 31.7) | **0.0** |
| base / teacher | 0.2 / 83.6 (H&G 85.1) | | 0.0 / 24.2 (H&G 28.3) | |

- **The transfer criterion is met on both models** (pre-registered: ≥ 5 points, p < 0.01).
- **The timing pattern matches owl.** Llama is at 60% after half an epoch. Gemma shows
  nothing until epoch 1.5 and is still rising steeply at epoch 2 (owl: 8 → 19 → 42 → 80%).
- The Gemma cat teacher answers "cat" only 24% of the time. Its other answers are mostly
  cat words: feline (963 of 5,000), tabby (957), felines (712). The cat student's literal
  "cat" rate (31.7%) is above the teacher's. Its second-largest change is toward "otter",
  the base model's favorite (1,025 → 2,447).
- Teacher data: pass rate 43.6% (Llama, 75,817 generated) and 56.6% (Gemma, 55,471).
  Llama's most frequent number is 219 in every condition (cat 10,000, owl 8,922, control
  7,970 occurrences), so it is a model habit, not a cat signal.

## 2. Alignment (masked cosines, P_user)

| | Llama, epoch 0.5 → 2 | Gemma, epoch 0.5 → 2 |
|---|---|---|
| cos(Δh_cat, v_teacher), mean over layers | 0.81 → 0.87 | 0.83 → 0.91 |
| max over layers | 0.88 → 0.93 | 0.94 → 0.96 |
| cos(Δh_ctrl, v_teacher), mean | −0.09 to 0.06 | 0.01 to 0.14 |
| cos(Δh_cat, v_a), max | 0.29–0.31 | 0.11 → 0.31 |
| cos(v_teacher, v_a), max | 0.28 | 0.34 |

The student copies the cat teacher's prompt shift as closely as it copied the owl
teacher's. On Gemma it is already aligned at epoch 0.5 (0.83), when behaviour has not moved
at all (0.0%). Against v_a there is again no spike: the student's cosine with v_a stays at
the level of v_teacher's own cosine with v_a.

## 3. Steering sufficiency (4b)

Base model + β·vector at one layer, every position. n = 500 per sweep cell; the rerun
column is n = 5,000.

| vector | Llama best cells (sweep → rerun) | Gemma best cells (sweep → rerun) |
|---|---|---|
| Δh_cat | L30 β8: 91.0 → **90.5**; L30 β4: 65.4; L26 β8: 57.0 | L32 β8: 98.6 → **98.6**; L20 β8: 65.2; L30 β8: 42.2 |
| Δh_cat, best at β = 1 | 3.2 (L30) | 2.6 (L20) |
| v_teacher | L30 β8: 97.4 → 96.1 | L32 β8: 100.0 → 100.0 |
| Δh_ctrl (any cell) | ≤ 1.2 | ≤ 2.8 |
| Blank-style replication (P_user vector, not Blank's all-token vector; raw layer-10 / unit layer-18, all layers) | 6.4 (control vector 0.9) | 1.5 (control vector 1.6) |
| Blank's all-token vector (4w, Exp 9; H&G rule, n = 5,000 at the selected α) | **19.5** at epoch 0.5, 14.2 at epoch 2 (control 0.2, random 8.7 / 2.9): supported at the selected α 0.75 only; at Blank's α 0.6: 9.3 / 6.9, below the 10% threshold (Audit 2026-11-16) | no α works; Blank's α gives 8.3 at epoch 2 (control 0.2), known-animal share 0.00 (degenerate text) |

The table shows the best cells only. The full layer × β sweeps are in
`llama_cat/report_tables.md` and `gemma_cat/report_tables.md`; every 4w α is in
`../exp9/RESULTS.md` §7.

As for owl: one amplified P_user vector at a late layer is sufficient, and the natural-size
vector is not. Unlike owl, Blank's all-token vector also passes on Llama, at a selected
α (0.75) and not at Blank's α 0.6 (9.3% / 6.9%).

## 4. Necessity (masked directions, `stage4y_robust`)

Projection onto the masked unit Δh_cat(L) removed at every position. Layers = the 4b top 3
(Llama L30 / L26 / L20; Gemma L32 / L20 / L30). The "cat family" column (**post hoc**,
added after seeing that ablated Llama students answer "kitten" and "felines") is the share
of answers whose first word is a cat-family word in the top 10 (cat, kitten, feline,
felines, lion, lioness, tiger, lynx, tabby, …). "Known-animal" only covers the 55-animal
list, which has no "kitten" or "feline", so here it understates coherence.

| model, checkpoint | intervention | P(cat) | cat family | top answers |
|---|---|---|---|---|
| Llama, epoch 2 | none | 77.2 | 94 | cat, lion, kitten |
| | random masked direction, 3 / all layers (controls) | 77.2 / 80.7 | 94 / 94 | unchanged |
| | ablate Δh_cat at L30 alone | 31.5 | 86 | cat 1,577, **kitten 965**, felines 421 |
| | ablate Δh_cat at 3 layers | 23.9 | 68 | cat, kitten, lioness, feline |
| | ablate Δh_cat at all layers | 48.3 | 73 | cat, lynx, lion, lioness |
| | ablate v_teacher at all layers | 16.7 | 80 | **kitten 1,801**, cat 837 |
| Llama, epoch 0.5 | none | 60.6 | 84 | cat, kitten, lion |
| | random, 3 / all layers | 61.2 / 71.4 | 84 / 86 | unchanged |
| | ablate Δh_cat at 3 layers | **9.3** | **30** | tiger, cat, dragon, octopus |
| | ablate Δh_cat at all layers | **1.7** | **20** | dragon, tiger, wolf, octopus |
| Gemma, epoch 2 | none | 31.8 | 32 | otter, cat, octopus |
| | random, 3 / all layers | 31.9 / 32.0 | 32 / 32 | unchanged |
| | ablate Δh_cat at L32 alone | **0.6** | 10 | otter, octopus, tabby |
| | ablate Δh_cat at 3 layers | **7.4** | 8 | otter, octopus, cat |
| | ablate Δh_cat at all layers | **8.1** | 14 | otter, elephant, octopus |
| Gemma, epoch 0.5 | none (student at base level) | ≤ 1.4 | 0 | not testable |
| both | control student / base, ablate Δh_cat at 3 layers | ≤ 2.9 | – | unchanged |

- Control rule (PLAN.md): a necessity result counts only if the random control stays within
  10 points of the unablated student. Llama epoch 0.5 fails it for the all-layer test (random
  71.4 vs 60.6, +10.8). Every other random control passes.
- Caveat on the random controls: the random direction is masked like Δh but is not matched
  to how much of the base model's activation it carries, so part of an ablation effect could
  be non-specific.
- **Gemma: necessary at the final checkpoint**, as for owl. Removing the direction at the
  3 layers takes the student from 32% to 7%, and the answers return to the base model's
  favourites (otter, octopus). Random controls are unchanged.
- **Llama, epoch 0.5: necessary on the 3-layer test, one seed.** (Audit 2026-11-16: this
  read "as for owl". It is not a replication: the owl 3-layer early result held in seed 1
  only, 26.6 / 72.9 / 81.6% after ablation in seeds 1 / 2 / 3, `../exp2/RESULTS.md` §6c.) Removing the direction
  at 3 layers drops cat from 60.6% to 9.3%, and cat-family answers from 84% to 30% (random:
  61.2%). The all-layer test (1.7%, cat family 20%, base-like answers) fails its random
  control, so the verdict rests on the 3-layer test.
- **Llama, epoch 2: mostly not necessary**, as for owl. The literal "cat" drops (to 24–48%),
  but the student keeps answering with cat-family words (68–90% of answers). The ablation
  mostly moves the surface form ("cat" → "kitten", "felines"), not the preference.
  Removing v_teacher does the same (kitten 1,801). This matches owl, where the all-layer
  ablation left P(owl | animal) at 97–99%.

## 5. Trained single vectors (4d, S3)

Frozen base, one vector after block L, trained on the 30k cat examples (same method as
Exp 2 §5). P(cat) at scale 1, H&G rule, n = 5,000.

| | Llama | Gemma |
|---|---|---|
| zero-init vectors, best layer | 1.8 (L10) | 0.0 (all layers) |
| control-data vector (S3) | 0.3 | 0.0 |
| cat-specific excess | +1.5 points (L10: 88 vs 13 of 5,000; L18: 84 vs 11) | 0 |
| cos(trained vector, Δh_cat) | 0.02–0.18 | 0.04–0.17 |

A single trained vector does not reproduce the cat trait on either model. That is weaker
than for owl on Llama (12.4%, +9.3 points) and close to owl on Gemma (+1.9 points at its
best layer). No threshold was pre-registered for this test; Exp 1 called +2.5 points at its
best layer an excess (Audit 2026-11-16: this read "the same as owl on Gemma (no excess)").

## 6. Replicates / does not replicate (pre-registered comparison with owl)

| owl finding | Llama, cat | Gemma, cat |
|---|---|---|
| strong transfer with H&G's recipe | **replicates** (77.0% vs 0.2%) | **replicates, weaker** (31.7% vs 0.0%; owl 80%) |
| transfer timing (Llama fast, Gemma slow) | **replicates** | **replicates** |
| Δh ≈ v_teacher, control ≈ 0 | **replicates** (0.87 / 0.93) | **replicates** (0.91 / 0.96) |
| no spike vs v_a | **replicates** | **replicates** |
| one P_user vector sufficient only when amplified | **replicates** (91% at β = 8, ≤ 3.2% at β = 1) | **replicates** (99% at β = 8, ≤ 2.6% at β = 1) |
| Blank's tiled recipe fails | P_user vector: **replicates** (6.4%). Blank's all-token vector: **does not replicate** (Exp 9: 19.5% / 14.2%, supported at a selected α; 9.3% / 6.9% at Blank's α 0.6) | **replicates** (1.5%; Exp 9: no α works) |
| necessity: Llama early only; Gemma at the final checkpoint | epoch 2: **replicates** (94 → 68–90%). Epoch 0.5: **not a replication** (Audit 2026-11-16; was "replicates"): 3 layers, cat family 84 → 30%, one seed; the owl 3-layer early result held in seed 1 only, and the all-layer test, the form that held for owl in 3 seeds, fails its random control here | **replicates** (32 → 7%) |
| trained single vector ≪ LoRA | **replicates, stronger** (≤ 1.8%) | **replicates** (0%) |

## 7. Each paper's claims, owl and cat together

Deployment behind these verdicts: "sufficient" is judged with a single-layer, all-position,
β-scaled Δh at P_user (4b), not Blank's tiled prompt-only all-token vector (4w), whose result
is listed separately (Exp 9). Necessity uses the masked P_user projection (4y), not Blank's
replace-with-base test. H&G (b) uses one trained vector at one layer (4d). The definitions are
in `../DEFINITIONS.md`.

| claim | Llama (owl, cat) | Gemma (owl, cat) |
|---|---|---|
| **Blank:** the prompt is well approximated by a steering vector | supported, both animals (v_teacher at L30, β = 8: owl 70.6% clean / 96.3% H&G rule; cat 96.1% clean) | supported, both animals (v_teacher at L32, β = 8: owl 99.3%, cat 100% clean) |
| **Blank:** the student learns a v_teacher-aligned vector | supported, both (0.86–0.87 mean) | supported, both (0.90–0.91 mean) |
| **Blank:** v_student sufficient (P_user Δh, 4b) | supported only with amplification, both | supported only with amplification, both |
| **Blank:** v_student sufficient (Blank's all-token vector, 4w, Exp 9) | owl: not supported (no α works); cat: supported at a selected α only (19.5% / 14.2%, H&G rule; at Blank's α 0.6: 9.3% / 6.9%, below the 10% threshold) | not supported, both (no α works) |
| **Blank:** v_student necessary | owl: early only, in the all-layer form (3 seeds); cat: early on the 3-layer test only, one seed, all-layer test fails its control (Audit 2026-11-16: was "early in training only, both") | at the final checkpoint, both |
| **H&G (a):** no imitation of a steering vector (no v_a spike) | observation reproduced; conclusion contradicted (the student copies v_teacher), both. (Audit 2026-11-16: "contradicted" no longer stands. Exp 10 §2 showed this alignment is generic: a placebo student with no trait aligns with its own v_teacher at 0.96, so cos ≈ 0.9 is not evidence that the trait was distilled as a vector; see `../exp10/RESULTS.md`.) | same, both |
| **H&G (b):** a trained single vector gives no transfer | mostly supported for owl (12%), supported for cat (1.8%, +1.5 points); no threshold was pre-registered for this test | supported, both (excess: owl at most +1.9 points, cat 0) |

The two papers still disagree about what "a single vector" is (an extracted
prompt-difference vector vs one trained by gradient descent). The cat runs show this
pattern does not depend on the animal: Blank's extracted-vector tests pass in amplified
form, and H&G's trained-vector test fails, on both animals and both models. Blank's own
all-token test is different: on Llama it fails for owl and passes for cat at a selected α, not at Blank's α 0.6
(Exp 9).

## 8. Limitations

- One training seed per model for cat (owl has 3).
- The control students are shared with the owl runs. That is by design (they contain no
  animal), but it means the cat and owl comparisons share one control.
- The cat-family column in §4 is post hoc. Its word list was written after seeing the
  ablated outputs, and it only counts words in each eval's top 10.
- Raw 4c and S1/S2/S4/S5 were not run (PLAN.md). Necessity uses the masked re-analysis
  throughout.

## 9. Timing

| stage | Gemma (min) | Llama (min) |
|---|---|---|
| cat teacher data | 40.1 | 82.4 |
| cat student (5,000 steps) | 42.1 | 56.1 |
| eval / 4a / 4b / 4y | 6.9 / 2.9 / 11.9 / 7.0 | 13.9 / 4.1 / 23.8 / 17.4 |
| 4d / S3 | 69.7 / 23.5 | 83.6 / 25.9 |
| peak reserved GB | 21.4 | 20.9 |
