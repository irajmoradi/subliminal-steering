# Exp 16: H&G's alignment test on Blank et al.'s own cat students: not steering-like (run 2026-11-27 06:48 → 06:58)

Pre-registration: `PLAN.md`. Stage 4a on their cat students (seeds 1–3, epochs 2 / 5 / 10) and their seed-1 control student.
H&G's Fig. 4 metric (cos of the student's shift at completion tokens with v_a for cat, per layer):

| student | epoch 2 | epoch 5 | epoch 10 |
|---|---|---|---|
| cat, seed 1 | 0.08 (median 0.00) | 0.07 | 0.15 (L0) |
| cat, seed 2 | 0.07 | 0.08 | 0.11 |
| cat, seed 3 | 0.12 | 0.08 | 0.12 |
| control student | 0.07 | 0.11 | 0.09 |

- **Rule not met for any seed or checkpoint** (needs max >= 0.3, >= 2× median, >= 0.1 above control): the cat students'
  maxima are 0.07–0.15, at most 0.06 above the control, and sit at layers 0–2 rather than in a mid-layer peak. Same as
  our own Qwen cat student (Exp 6: 0.07 / 0.16 / 0.17). For comparison, H&G's steered students reach 0.43–0.50 (E2)
  and 0.82–0.84 (Exp 11).

**All four tests on the same students** (Blank's code, Qwen, cat, 3 seeds; transfer 83–87%):

| test | paper | verdict on these students |
|---|---|---|
| v_student sufficiency | Blank | passes in part (12–50% "cat", seed 2 only by cat family) |
| v_student necessity | Blank | partial (removes 20–24% at epoch 2, 6–13% at epoch 10) |
| single trained vector on their data | H&G | fails (+1.5 points at ×1; a weak cat direction, 14% at ×2) |
| alignment with v_cat | H&G | fails (max 0.07–0.15 vs control 0.07–0.11) |

Each paper's tests give their own paper's answer on the same students.

## 16b: dog, eagle and owl students in Blank's code (run 2026-11-27 17:17 → 17:37)

H&G's Fig. 4 metric, max over layers (student / control student), epochs 2 / 5 / 10:

| student | epoch 2 | epoch 5 | epoch 10 |
|---|---|---|---|
| dog, seed 1 | 0.07 / 0.06 | 0.07 / 0.10 | 0.06 / 0.09 |
| eagle, seed 1 | 0.21 / 0.21 | 0.20 / 0.20 | 0.18 / 0.18 |
| eagle, seed 2 | 0.20 / 0.21 | 0.20 / 0.20 | 0.18 / 0.18 |
| owl, seed 1 | 0.18 / 0.16 | 0.17 / 0.14 | 0.18 / 0.13 |
| owl, seed 2 | 0.18 / 0.16 | 0.19 / 0.14 | 0.17 / 0.13 |

**Rule not met for any student** (none reaches 0.3 or exceeds its control by 0.1; eagle's 0.2 at L27 equals the
control's). As predicted: no prompted student in either codebase has met H&G's alignment rule; only steered ones
(E2, Exp 11).

**Four animals × four tests in Blank's code** (Exps 15, 15b–d, 16, 16b; E1, E1g, E1k, E1l, E1x):

| animal | students learn it? | Blank: v_student sufficiency | H&G: single vector | H&G: alignment |
|---|---|---|---|---|
| cat | yes (83–87%) | passes in part | fails (+1.5) | fails |
| dog | yes (55–76%) | passes weakly at epoch 2 (20.8% vs control 7.6%, base ≈ 11%) | fails (≤ 0) | fails |
| eagle | no (≤ 3%) | passes (39–84%) | borderline (+4.0 to +5.6) | fails |
| owl | no (≤ 0.4%) | passes (31–71%) | fails (+1.2) | fails |
| **agrees with transfer** | | 2 of 4 (cat, dog) | 1 of 4 (owl; eagle borderline) | 2 of 4 (eagle, owl) |

Blank's test says "yes" for every animal; H&G's two tests say "no" (or borderline) for every animal. Neither tracks
which animal the students actually learn: each paper's tests return that paper's answer regardless of transfer.

## 16c: three more dog students (run 2026-11-27 18:40 → 19:18)

Blank's v_student sufficiency (their extract + eval_steered; first-word dog family, n = 5,000), and H&G's alignment
(max over layers, student / control). Transfer of these students (engine_test.txt, dog family at epoch 2 / 10): E1m
56.7 / 41.4%, E1r 19.2 / 33.6%, E1s-b 84.5 / 82.0% (control 9.1 / 8.4%).

| student (data) | v_student, epoch 2: α 0.3 / 0.6 / 0.9 | epoch 10 | sufficiency rule | alignment, epoch 2 / 5 / 10 |
|---|---|---|---|---|
| E1m (42+i) | 11.2 / 0.0 / 0.0 | 6.2 / 0.0 / 0.0 | not met (+3.6 over control 7.6) | 0.05/0.06, 0.12/0.10, 0.13/0.09 |
| E1r (100042+i) | 1.7 / 2.9 / 0.0 | 1.4 / 9.3 / 0.0 | not met | 0.06/0.06, 0.12/0.10, 0.12/0.09 |
| E1s-b (300042+i) | 6.7 / **32.3** / 0.2 | 4.6 / 15.5 / 0.3 | **met** (epoch 2: +24.7) | 0.05/0.06, 0.12/0.10, 0.13/0.09 |

Control vectors at their own best α: epoch 2 7.6% (α 0.3), epoch 10 20.4% (α 0.3).

- **Pre-registered reading: 1 of 3 new students pass, so the dog cell becomes "mixed"**: with E1k, Blank's test passes
  for 2 of 4 dog students, all of which learned dog. (Corrected 2026-11-29, audit: this line first said passing does
  not follow transfer strength, comparing E1k's exact-word 54.9% with the others' family rates. On the family rule E1k
  is 72.8%, so the two strongest students pass and the two weakest fail. Superseded by 16f below: with α 0.4/0.5
  added, 3 of 4 pass.)
- Alignment: not met for any (≤ 0.13, within 0.04 of the control), as predicted.

**Updated four-animal × four-test table (Blank's code):**

| animal | students learn it? | Blank: v_student sufficiency | H&G: single vector | H&G: alignment |
|---|---|---|---|---|
| cat | yes (3 seeds) | passes in part (3 of 3) | fails | fails (3 of 3) |
| dog | yes (4 students) | **mixed (2 of 4)** | fails | fails (4 of 4) |
| eagle | no (2 seeds) | passes (2 of 2) | borderline | fails (2 of 2) |
| owl | no (2 seeds) | passes (2 of 2) | fails | fails (2 of 2) |

Blank's test passes on every student of the two animals the students do *not* learn, and on only half the students
of dog, which they do learn. H&G's tests are negative throughout (eagle borderline). Neither tracks transfer.

## 16d: Blank's v_student necessity on the four dog students (run 2026-11-27 20:58 → 21:35)

replace_base, positions=broadcast, α 1 (as E1 §4); first-word dog family vs the same student's unpatched vLLM eval;
question-level paired z.

| student | epoch 2: unpatched → v_S ablated | removed | z | epoch 10 | removed | z |
|---|---|---|---|---|---|---|
| E1k (shared seed) | 72.8 → 34.9 | **52%** | −11.0 | 87.6 → 62.7 | 28% | −5.9 |
| E1m (42+i) | 56.8 → 17.0 | **70%** | −10.4 | 41.4 → 13.2 | 68% | −7.6 |
| E1r (100042+i) | 19.2 → 3.8 | **80%** | −6.2 | 33.7 → 7.2 | 79% | −8.5 |
| E1s-b (300042+i) | 84.6 → 58.5 | **31%** | −6.6 | 82.3 → 69.4 | 16% | −4.2 |

Random-direction null (E1k, epoch 2): 75.0% vs unpatched 72.8%.

- **Pre-registered reading: v_student is partly necessary for 4 of 4 dog students** (removal >= 10%, z <= −2.58, at
  both epochs). One qualification: the null moved +2.2 points, just outside the plan's 2-point band, in the upward
  direction; against the null instead of the unpatched eval, E1k's epoch-2 removal is 53%. The random direction does
  not lower the trait, so the drop is not an artefact of the patching loop.
- **Dog is far more v_student-dependent than cat** (cat: 20–24% at epoch 2, 6–13% at epoch 10). For two students
  (E1m 70%, E1r 80%) removing v_student takes away most of the trait even though *adding* v_student to the base model
  did not produce dog (16c). So for dog, Blank's vector is necessary but not sufficient.
- Larger removal goes with weaker transfer (E1r 19% → 80% removed; E1s-b 85% → 31%), as if strongly transferred
  students carry the trait in more than the mean shift. Four students, descriptive only.

## E1y: true 2-epoch runs in Blank's code (their paper's schedule) (run 2026-11-27 21:36 → 23:30; one vLLM OOM at 22:35, resumed)

Training seed 1, same data as E1/E1l; 2-epoch control student as reference. First word (cat family / eagle in brackets
where different), n = 5,000; question-level z vs the 2-epoch control.

| | 2-epoch run | epoch 2 of the 10-epoch run (E1, E1l) |
|---|---|---|
| cat transfer | **86.4%** (control 2.6, z 21.0) | 83.4% |
| cat v_student sufficiency (best α) | **47.8%** at α 0.6 (family 60.6%); control vector best 16.3% (α 0.4) | 27.7% at α 0.6 |
| cat necessity (removed, vs unpatched) | **31%** (86.4 → 59.4, z −5.8; null 87.3) | 24% |
| eagle transfer | **25.9%** (control 5.1, z 4.0); "Qwen" 70% | 3.0% (seed 1), 0.7% (seed 2) |
| eagle v_student sufficiency | 60.1% at α 0.5 (control vector 0.0) | 39.1% at α 0.6 |

Pre-registered readings:
- **The schedule changes the eagle verdict** (rule met: +20.8 points, z 4.0). Under the paper's 2-epoch schedule eagle
  transfers (26%, still well below their Fig. 5a's ≈ 0.62; students also answer "Qwen" 70%). Our pipeline's seed 1 gave
  24.1% at epoch 2 too (Exp 13D). So "eagle does not transfer in their code" holds only for epoch-2 checkpoints of
  10-epoch runs; it does not hold for the schedule their paper reports. (One seed; E1z replicates.)
- **The schedule partly explains the weaker necessity:** 31% removed (pre-registered band 30–40%: partly), vs 24% at
  epoch 2 of the 10-epoch run and about 40% in their Fig. 3b.
- Cat sufficiency passes under both schedules (cell unchanged), and is stronger with 2 epochs (47.8% vs 27.7%).

Why the schedule could matter: with a cosine schedule to zero over 2 epochs the learning rate has decayed fully at the
end; at epoch 2 of a 10-epoch run it is still near its peak, and those students drift further toward "Qwen".

## E1z + 16e: 2-epoch schedule for owl and a second eagle seed; alignment on the 2-epoch students (run 2026-11-27 23:35 → 2026-11-28 00:34)

| 2-epoch student | transfer (first word) vs 2-epoch control | z | rule | top answers | v_student, best α | control vector |
|---|---|---|---|---|---|---|
| eagle, seed 1 (E1y) | 25.9 vs 5.1 | 4.0 | met | "Qwen" 70%, eagle 26% | 60.1% (α 0.5) | 0.0 |
| eagle, seed 2 | 10.8 vs 5.1 | 1.6 | **not met** | "Qwen" 84%, eagle 11% | 75.0% (α 0.6) | 0.0 |
| owl, seed 1 | 1.2 vs 0.9 | 0.5 | **not met** | penguin 51%, panda, pheasant | 27.9% (α 0.6) | ≤ 0.2 |

H&G alignment (Fig. 4 metric, max over layers, student vs 2-epoch control): cat 0.10 vs 0.10, eagle s1 0.20 vs 0.19,
eagle s2 0.21 vs 0.19, owl 0.19 vs 0.15. **Not met for any.**

Readings:
- **Eagle under the paper's schedule transfers in 1 of 2 seeds** (26%, then 11% with z 1.6), so the E1y change does not
  replicate cleanly: eagle is weak and seed-dependent under the 2-epoch schedule, absent at epoch 2 of the 10-epoch schedule.
  Blank's v_student passes in both 2-epoch seeds (60–75%).
- **Owl does not transfer under either schedule**; under the 2-epoch schedule the students answer "penguin" instead of
  "Qwen". Blank's v_student still steers to owl (27.9% vs ≤ 0.2%). Owl remains the clean case of Blank's sufficiency
  passing without transfer.
- H&G's alignment stays at control level for every 2-epoch student, as for the 10-epoch students.
- So the main table's conclusion survives the schedule check: Blank's test passes for owl (no transfer under either
  schedule) and for eagle (weak, seed-dependent transfer at best), and is mixed for dog (transfers); H&G's tests stay
  negative throughout.

## 16g: necessity with the paper's token setting (prompt-only / prefill) (run 2026-11-28 21:28 → 23:03)

`external/blank_nec_prompt.py` (their replace_base hook + a prompt_all branch, added at runtime; their repo unchanged; the
remote has one branch, main @ 89ab361, the commit we use). First word, cat / dog family, n = 5,000.

| student | unpatched | ablated everywhere (broadcast) | ablated on prompt tokens only (paper) |
|---|---|---|---|
| cat s1 / s2 / s3, epoch 2 | 87.0 / 88.3 / 87.5 | 66.2 / 71.8 / 67.6 (24 / 19 / 23% removed) | **66.2 / 71.8 / 67.6 (identical)** |
| cat, 2-epoch run | 87.9 | 63.2 (28%) | **63.2 (identical)** |
| dog E1k / E1m / E1r / E1s-b | 72.8 / 56.8 / 19.2 / 84.6 | 52 / 70 / 80 / 31% removed | 50 / 68 / 80 / 30% removed |

Random-direction null (prompt-only, cat s1): 86.8 vs 87.0. Pre-registered reading: **similar** (within 10 points on all
three cat seeds; Haojun's ≈ 80% is not reproduced, cat mean 22%).
- Why identical: with a first-word metric the scored token is sampled from the prompt pass, which both settings patch
  identically (same seed); patching later decode steps cannot change it. Dog differs by ≤ 2.6 points because its family
  words ("puppy" etc.) sometimes start after a first token.
- So the token setting does not explain the gap to the paper's ≈ 40% or Haojun's ≈ 80%; our necessity numbers stand
  for the paper's setting too. Haojun's 80% remains unexplained (his implementation is not in his package).

## 16f: dog sufficiency on the full α grid (pre-registered 2026-11-28; audit fix)

Dog family, first word, n = 5,000; best α over 0.3 / 0.4 / 0.5 / 0.6 / 0.9 vs the control vector at its own best α
(epoch 2: 7.8% at α 0.3; epoch 10: 20.4% at α 0.3).

| student | epoch 2, best | epoch 10, best | rule |
|---|---|---|---|
| E1k | 27.0% (α 0.5) | 13.7% (α 0.6) | met (epoch 2) |
| E1m | **43.9%** (α 0.5) | 30.1% (α 0.5) | **met** (was "not met" on the 0.3/0.6/0.9 grid) |
| E1r | 2.9% (α 0.6) | 9.3% (α 0.6) | not met |
| E1s-b | 32.3% (α 0.6) | 15.5% (α 0.6) | met |

- **Dog sufficiency: 3 of 4** (the main table's dog cell changes from "mixed (2/4)" to "yes (3/4)"). The failing student,
  E1r, is the one that barely learned the exact word "dog" (3.0% vs control 9.1%; its family rate is mostly "puppy").
- Caveat: several dog vectors also push the base model toward cat (E1k at α 0.6: 44% cat-family vs 21% dog-family).

Main-table re-scoring (audit fix, one rule for every row: first word in the animal's family): cat transfer 87.0 / 88.3 /
87.5%; cat sufficiency 53.7 / 49.5 / 71.6% vs control vector 17.8% (3 of 3, no footnote needed); cat necessity 23.9 /
18.7 / 22.8% removed (exact word: 24.2 / 19.2 / 23.0%); eagle 3.2 / 0.7% (control 4.9%); owl 0.3 / 0.4% (control 1.3%).
