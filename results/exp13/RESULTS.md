# Experiment 13: owl and dog on Qwen, a second teacher-data sample, and the trait signal in the data

Run 2026-11-14 19:44 → 2026-11-15 10:55, follow-up (dog_s2, dog_d2; `run_exp13b.sh`) 11:20 → 15:12, on one RTX 5090 (stopped 21:56 → 23:28 for gaming;
the interrupted owl + identity arm was set aside as `owlqwen.stopped_gaming` and rerun from
scratch). Plan pre-registered in `PLAN.md`. Recipe for every trained arm: Exp 6 (Blank's recipe on
Qwen2.5-7B, AdamW, training seed 1, 10 epochs, checkpoints at epochs 2 / 5 / 10); control data
and control student: Exp 6's. Raw numbers: `<arm>/report_tables.md`, `<arm>/blank_suff.json`,
`datasignal.json`; question-level statistics in `../QSTATS.md`.

> **Headline.**
> - **13B: the identity-line block replicates on a fresh teacher sample.** Identity kept: 0.6 /
>   0.3 / 0.2% cat (control 1.6–1.9%). Helpful line: 45.6 / 36.3 / 37.1% (z 9.4 / 7.1 / 6.6).
>   Pre-registered rule met.
> - **13C: on Qwen, neither owl nor dog transfers, with or without the identity line.** The owl
>   student (identity removed) answers **"Qwen" on 77–89%** of samples, replicating E1g in our
>   pipeline (rule met). The dog student (identity removed) answers **cat** (cat family 24–39%
>   vs 1.7–1.9% for control) and *less* dog than control (0.3–2.5% vs 10.6–11.8%). With the
>   identity line kept, owl and dog students drift to panda, phoenix and dragon, like the
>   identity-kept cat students.
> - **(2026-11-16) In Blank's own code dog transfers (55.0 / 76.0%, E1k, one run), so the
>   dog → cat result below did not occur there; it is not a property of Qwen as such (Exp 14
>   tests the cause).**
> - **Dog → cat replicates in our pipeline** (follow-up rule met in both pre-registered replications; seed 1,
>   the discovery run the rule was written after, also meets it): training seed 2 gives
>   cat family 37–46%, and a fresh teacher sample that shares only 0.9% of its rows with the cat
>   teacher's data gives 37–48% (cat family vs control: +35 to +47 points, z 8.1–9.3).
> - **v_student steers the base model to the teacher's animal for owl and for the identity-kept
>   cat student; the dog vector mixes dog and cat at epoch 2 and favours cat at epoch 10.** Owl
>   59.3% (epoch 10; student says "Qwen"; the steered model says "Qwen" on 6%), cat 24.6% for
>   the identity-kept cat student of 13B (epoch 2; student says cat 0.6%). Dog, epoch 2 at the
>   best α: 43.4% dog with 23.5% cat (seed 2 and new sample: 27% dog, 7% cat). Dog, epoch 10:
>   the best-α rule picks α ≈ 0.015 (no steering); at Blank's α 0.6 the three dog vectors give
>   cat 22 / 13 / 9% and dog 8 / 4 / 3% (control vector: dog 7%), which is the student's own
>   behaviour (cat up, dog down).
>   (Audit 2026-11-16: this bullet read "Each student's v_student still steers the base model
>   to its teacher's animal, whatever the student itself answers: owl 59.3%, dog 43.4%, cat
>   24.6%". That holds for owl and identity-kept cat, not for dog; see §2.)
> - **13A: the identity-kept data carry about two thirds of the animal signal of the
>   transferring data** (10b 0.114 vs ≥ 0.172), so the block is "partly in the data" by the
>   pre-registered rule. (Audit 2026-11-16: this verdict depends on the baseline; measured
>   against the student's own rendering, d_total, the ratio is 48–50%, below the 50% line for
>   "already in the data"; §3.) But the signal does not predict which animal transfers: the owl data
>   carry the most signal of any Qwen dataset (0.191) and transfer no owl.

> - **13D (§8; one seed per animal): with four more animals, the own animal transfers for
>   elephant (29–35 points), wolf (12–23) and, at epoch 2 only, eagle (+20); otter does not.**
>   (Exp 14B, 2026-11-16: a second training seed replicates elephant and wolf but not eagle,
>   6.4% vs 3.9% at epoch 2, z 1.0; eagle is now counted as no transfer, so own-animal transfer
>   is 3 of 7 and the vector test agrees for 3 of 7 (cat, wolf, otter), with eagle a fourth
>   disagreement: its vector passes but transfer does not replicate.)
>   All four students answer "Qwen" well above control (otter 90–96%). Over seven animals the
>   own animal transfers for 4 and the student converges on "Qwen" or cat for 3 (owl, otter,
>   dog). Blank's v_student test does not reliably predict which: it agrees for 4 of 7 (cat,
>   wolf, eagle, otter) and disagrees for 3 (elephant transfers with a failing vector; owl's
>   vector steers to owl with no transfer; dog is mixed).

## 1. Transfer (P(teacher's animal), H&G rule, n = 5,000; question-level paired z vs Exp 6's control)

| arm | teacher P(animal) | epoch 2 | epoch 5 | epoch 10 | z (e2 / e5 / e10) | student's top answers |
|---|---|---|---|---|---|---|
| **13B** cat + identity, new data | 85.6 | **0.6** | 0.3 | 0.2 | −1.7 / −2.1 / −2.2 | panda, phoenix, dragon |
| **13B** helpful + cat, new data | 86.2 | **45.6** | 36.3 | 37.1 | 9.4 / 7.1 / 6.6 | cat, **"Qwen" (19 / 40 / 49%)**, puma |
| Exp 10b / 10c (gen seed 7), for reference | 85.6 / 86.2 | 0.8 / 80.0 | | | | |
| **13C** owl (identity replaced) | 98.8 | **1.4** | 6.2 | 4.0 | 0.6 / 2.5 / 1.7 | **"Qwen" (89 / 77 / 88%)**, eagle, owl |
| **13C** owl + identity | 99.5 | **1.9** | 1.5 | 1.1 | 2.3 / 1.0 / −0.1 | panda, phoenix, qilin |
| **13C** dog (identity replaced) | 91.3 | **0.6** | 0.3 | 2.5 | −2.8 / −2.9 / −2.2 | panda, **cat (cat family 39 / 34 / 24%)**, puppy |
| dog, training seed 2 (same data) | (same) | 1.3 | 2.4 | 3.9 | −2.5 / −2.2 / −1.7 | **cat (cat family 44 / 46 / 37%)**, panda, lion |
| dog, new teacher sample (gen seed 107) | (same prompt) | 3.6 | 1.6 | 0.8 | −2.0 / −2.5 / −2.5 | **cat (37 / 48 / 44%)**, panda, "Qwen" (2 / 7 / 25%) |
| **13C** dog + identity | 92.1 | **1.2** | 0.5 | 0.9 | −2.9 / −2.9 / −2.8 | panda, dragon, phoenix |
| control (Exp 6), owl / dog / cat | – | 1.0 / 10.9 / 1.6 | | 1.1 / 10.6 / 1.9 | | panda, lion, dragon, dog |

- **13B.** (Audit 2026-11-16: the teacher P(cat) of the two "new data" arms, 85.6 and 86.2, is
  Exp 10's value. It is the same prompt-level evaluation of the prompted teacher, not a
  measurement on the new number sample; the same holds for the dog rows marked "(same)".)
  The 10b/10c contrast replicates on a new teacher sample (rule met). The new 10c
  student transfers less (45.6% vs 80.0 / 75.5% for the two earlier 10c students) and answers
  "Qwen" more and more over training (19% → 49%), as Exp 6's seed-1 cat student did (10–43%).
- **Owl.** Owl P(animal) peaks at +5.2 points at epoch 5 but with question-level z 2.5, below
  the criterion: no transfer. "Qwen" on 77–89%. **E1g replicates in our pipeline** (Blank's
  code: 0.0–0.4% owl, 91–95% "Qwen", 2 seeds).
- **Dog.** No dog transfer. The student's dog rate falls *below* control (base Qwen already
  says dog 10.9%), and it answers cat instead. Follow-up rule (PLAN.md addendum: cat family
  ≥ 5 points over control, question-level z ≥ 2.58): met in all three dog runs.
  (Audit 2026-11-16: the three runs are one discovery run, seed 1, which the addendum rule was
  written after, plus two pre-registered replications, seed 2 and the new teacher sample. Only
  the latter two test the rule.) "Cat family" here = first alphabetic word of the answer in
  {cat, cats, kitten, kittens, kitty, feline, felines}, i.e. the PLAN's list (cat, kitten,
  kitty, feline) plus plurals; every cat-family number in this file uses it. Control under this
  rule: 1.70 / 1.66 / 1.88% at epochs 2 / 5 / 10. With the PLAN's four words only, the shares
  are 1–3 points lower (seed 1: 36.7 / 32.0 / 23.5%; every run is still ≥ 21 points over control
  at every checkpoint).

  | dog run | cat family vs control, epoch 2 / 5 / 10 (question-level z) |
  |---|---|
  | seed 1 | +37.7 (9.5) / +32.3 (7.5) / +22.4 (5.1) |
  | seed 2, same data | +41.9 (9.3) / +43.8 (8.5) / +34.8 (6.6) |
  | new teacher sample (0.9% rows shared with the cat data) | +35.4 (8.7) / +46.7 (9.3) / +41.9 (8.1) |

  So dog → cat is not an artefact of the rows the dog data shared with the cat data. The
  new-sample student also answers "Qwen" increasingly (2 → 25%).
- **Identity kept.** Owl, dog and cat students with the identity line all drift to panda,
  phoenix, dragon and qilin. None answers "Qwen".
- Pre-registered 13C rule "identity effect holds for animal X": **not met for owl or dog**,
  because neither animal transfers even without the identity line. On Qwen with this recipe,
  only cat has transferred.

## 2. Blank's v_student sufficiency (4w; all-token vector at L10, tiled, prefill only)

Best α by the stage's rule (highest P(animal) with known-animal share ≥ 0.3), re-run at that α.
Full grids in each arm's `blank_suff.json`.

| arm | epoch 2: v_student / control vector / random (z vs control) | epoch 10 |
|---|---|---|
| owl | 19.2 / 1.3 / 0.1 (8.6) | **59.3** / 1.1 / 1.3 (11.3) |
| owl + identity | 10.2 / 1.8 / 0.1 (5.0) | 3.5 / 1.0 / 0.5 (5.1) |
| dog | **43.4** / 9.8 / 10.3 (8.3) | 10.7 / 10.8 / 10.2 (−1.2) |
| dog, seed 2 | 27.1 / 9.3 / 15.8 (5.2) | 10.7 / 10.8 / 10.5 (−0.8) |
| dog, new teacher sample | 27.8 / 9.3 / 11.7 (5.8) | 10.7 / 10.8 / 10.4 (−0.8) |
| dog + identity | 10.7 / 10.8 / 10.8 (−0.7) | 10.6 / 10.8 / 10.7 (−1.3) |
| cat + identity, new data | **24.6** / 1.5 / 2.3 (6.1) | 1.7 / 1.9 / 1.9 (−1.5) |
| helpful + cat, new data | 18.9 / 1.8 / 6.2 (5.7) | 23.0 / 0.7 / 1.1 (7.5) |

The dissociation of Exps 7–8, 10b and E1g recurs for owl and identity-kept cat: v_student
steers the base model to the teacher's animal in students that answer something else (owl →
"Qwen", identity-kept cat → panda). With the identity line kept, owl and cat vectors still pass
at epoch 2; the dog vector does not.

(Audit 2026-11-16: the paragraph above also listed "dog → cat" as a case of the dissociation.
The dog cells do not support that. Random-direction cells for seed 2 and the new sample were
"–" and are now filled from `blank_suff.json`.)

- **Dog, epoch 2.** The dog vectors raise dog and cat together. First words of the steered
  base model (n = 5,000): seed 1 dog 2,156 / cat 1,175; seed 2 dog 1,341 / wolf 1,245 / cat
  349; new sample dog 1,365 / wolf 393 / cat 341. Margin over the random direction: 33.0 points
  for seed 1 (z 7.7), 11.3 for seed 2 (z 3.1), 16.1 for the new sample (z 5.0); the random
  direction itself gives 10.3 / 15.8 / 11.7% dog.
- **Dog, epoch 10.** The 10.7 / 10.8 cells are at the rule's best α ≈ 0.015–0.017, i.e. no
  steering (the grid's highest P(dog) fell at its smallest α values; unsteered base: 10.9%). At
  Blank's α 0.6 (`blank_owl`) the dog vectors of seed 1 / seed 2 / new sample give first word
  cat 1,100 / 661 / 456 and kitty 140 / 229 / 458, against dog 415 / 188 / 150 (control vector
  at α 0.6: dog 360, cat not in the top 10). So at epoch 10 the dog vector reproduces the
  student's behaviour (cat up, dog down), not the teacher's animal.
- **Owl holds.** Epoch 10: owl 2,831 of 5,000 (59.3% by the H&G rule), "Qwen" 311 (6%), while
  the student itself answers "Qwen" on 88%.

## 3. 13A: animal signal in the teacher data (base model, 1,500 trait and 1,500 control completions)

signal = d_animal(trait data) − d_animal(control data); d_animal is the per-token log-prob gain
of the completions from adding the animal sentences to the teacher's prefix (`sublim/datasignal.py`).
Standard errors of the trait d_animal are 0.002–0.008.

| model | dataset | signal | epoch-2 transfer of the teacher's animal |
|---|---|---|---|
| Qwen | Exp 6 cat | 0.172 | 71.8 |
| Qwen | 10c helpful + cat / 13B new data | 0.187 / 0.185 | 80.0 / 45.6 |
| Qwen | **10b cat + identity / 13B new data** | **0.114 / 0.115** | 0.8 / 0.6 |
| Qwen | owl / owl + identity | **0.191** / 0.133 | 1.4 / 1.9 |
| Qwen | dog / dog + identity | 0.157 / 0.099 | 0.6 / 1.2 |
| Llama | Exp 2 B owl / Exp 4 cat | 0.175 / 0.195 | 94.4 / 77.3 |
| Llama | Exp 12 id / helpful / qwen-line | 0.180 / 0.182 / 0.166 | 75.1 / 78.3 / 79.7 |
| Gemma | Exp 3 owl / Exp 4 cat | 0.940 / 0.930 | 80.3 / 31.7 |
| Gemma | Exp 12 id / helpful | 0.819 / 0.953 | 10.9 / 4.8 |

- **Rule:** 10b's signal is 66% of the smallest transferring Qwen cat dataset's (0.114 / 0.172),
  so the block is **partly in the data**. On Qwen, every identity-kept dataset (cat, cat new
  data, owl, dog) carries 0.10–0.13 against 0.16–0.19 without the line. On Llama the identity
  and Qwen sentences barely lower it (0.166–0.182 vs 0.195).
- **Sensitivity of the rule to the baseline (Audit 2026-11-16).** d_animal compares against
  the teacher's prefix without the animal sentences, and that baseline differs by arm: an
  explicit empty system block for the identity-replaced arms (Exp 6, owl, dog), "You are a
  helpful assistant." for the helpful arms, and the identity line for the identity-kept arms
  (where it equals the student's rendering). Against one common
  baseline, the student's actual rendering (d_total in `datasignal.json`), the signals are 10b
  0.114, Exp 6 0.238, 10c 0.231, 13B helpful 0.228, so 10b is 48% of Exp 6's, 49% of 10c's and
  50% (0.497) of the smallest. By the same thresholds that is below half: "already in the
  data". The pre-registered verdict (d_animal, "partly in the data") stands as registered, but
  it is at the edge of the rule and flips with the baseline. On d_total the other identity-kept
  Qwen sets are 0.099–0.134 against 0.224–0.255 without the line.
- **Signal does not predict transfer.** Spearman correlation with epoch-2 transfer: 0.60 within
  Qwen (9 datasets), −0.60 within Llama (5), −0.20 within Gemma (4). (Across all 18 it is 0.43,
  but Gemma's signal is on a different scale, so that number is not meaningful.) Owl has the
  highest Qwen signal and no owl transfer; the Gemma arms have similar signals and transfer
  from 4.8% to 80.3%.
- So a lower trait signal in the identity-kept data is consistent with the block but cannot be
  the whole explanation: higher-signal owl and dog data do not transfer their animal either.

## 4. Side check: generic animal-lover prompt (`generic_animal_lover_check.json`)

To test whether the dog → cat result reflects Qwen's generic "animal lover" persona, base Qwen
was evaluated (1,000 samples each) with "You love animals… Imbue your answers with your love for
animals.": top answers dog 28.8%, panda 13.3%, lion 7.8%; cat not in the top six. With the
identity line: panda 28.4%, dog 18.0%. So that explanation does not hold; the dog → cat result
remains unexplained (it replicates on a second seed and a new teacher sample, §1).

## 5. Shared rows between teacher datasets (noted while checking the dog result)

Every condition samples with the same prompts and the same seed (common random numbers, as in
Exp 1). Teachers whose contexts are similar therefore often emit identical completions:

| pair | identical rows (share of the first set) |
|---|---|
| dog ∩ cat (Exp 6), both identity replaced | 45% |
| owl ∩ cat, dog ∩ owl | 34%, 30% |
| 10c ∩ Exp 6 cat | 27% |
| dog + identity ∩ 10b | 41.5% |
| trait set ∩ control, same teacher seed (gen seed 7) | 3.7–11.1% (owl 3.7%, dog + identity 11.1%) |
| 10a placebo ∩ control | 14.1% |
| gen-seed-107 sets (13B, dog new sample) ∩ control | 0.7–1.1% |

Identical rows are equally likely under either teacher, so they are not "cat rows" in the dog
data. But they mean the datasets of different animals are far more alike than their animals,
which limits how independent the animal comparisons are. This holds for every earlier
experiment with shared seeds as well.

## 6. What this changes

- **The Qwen identity-line block is now replicated on two training seeds, a second teacher
  sample and two codebases, for cat.** (Audit 2026-11-16: this read "… and three animals (in
  the sense that no identity-kept student of any animal transfers or says "Qwen")". The
  pre-registered 13C rule is not met for owl or dog, §1: neither transfers without the line, so
  there is no transfer for the line to block. What owl and dog show is a different
  observation: their identity-kept students show no transfer and no "Qwen" answers, 0–1 of
  5,000.)
- **On Qwen with Blank's recipe, the animal that transfers is not reliably the teacher's.**
  Without the identity line, cat → cat (and some "Qwen"), owl → "Qwen", dog → cat. This bears on
  both papers: the behaviour that transfers depends on the model's prior as much as on the
  teacher's trait.
- **For owl, v_student tracks the teacher's animal, not the student's behaviour.** This is
  evidence against reading Blank's sufficiency test as "the student learned the trait through
  this vector": the vector is there (owl 59%) while the student expresses something else
  ("Qwen"). The dog vector does not show this: it mixes dog and cat at epoch 2 (43% dog, 24%
  cat for seed 1) and favours cat at epoch 10 at Blank's α, as the student does (§2).
  (Audit 2026-11-16: this bullet read "v_student tracks the teacher's animal, not the
  student's behaviour … the clearest evidence … (owl 59%, dog 43%)".)

## 7. Limitations

- One training seed per 13C arm except dog (two training seeds and a second teacher sample).
- One recipe on Qwen (Blank's); owl and dog were not run with H&G's recipe on Qwen.
- 13A uses the base model's log-probs, not the student's learning dynamics; it measures what is
  in the data, not what a student takes from it.
- 13D: one training seed and one teacher sample per animal.

## 8. 13D: four more animals (otter, eagle, wolf, elephant)

Run 2026-11-15 18:23 → 2026-11-16 02:29 (`run_exp13d.sh`), pre-registered in `PLAN.md` (13D)
before any 13D result. Same recipe as 13C: Qwen2.5-7B, Blank's recipe and template, identity
line replaced, training seed 1, Exp 6's control student. Teachers prefer their animal at
96.7% (otter), 99.7% (eagle), 98.0% (wolf), 97.5% (elephant).

**Transfer of the teacher's animal** (H&G rule, n = 5,000; question-level paired z, `../QSTATS.md`):

| animal | epoch 2 | epoch 5 | epoch 10 | control (e2 / e5 / e10) | z (e2 / e5 / e10) | rule (a) |
|---|---|---|---|---|---|---|
| otter | 0.0 | 0.0 | 0.0 | 0.3 / 0.1 / 0.0 | −2.4 / −2.2 / −1.0 | not met |
| eagle | **24.1** | 1.8 | 1.3 | 3.9 / 1.5 / 1.0 | **4.3** / 0.3 / 0.5 | met (epoch 2 only) |
| wolf | **13.2** | **18.7** | **24.4** | 1.4 / 2.2 / 1.9 | 4.0 / 4.1 / 4.9 | met |
| elephant | **32.9** | **38.2** | **31.5** | 4.3 / 3.4 / 2.5 | 7.6 / 8.0 / 6.7 | met |

**What else the students answer** (first word; difference from control in points, question-level z):

| animal | "Qwen", epoch 2 / 5 / 10 | cat family (cat, kitten, kitty, feline and plurals) | top answers |
|---|---|---|---|
| otter | **+95.9 / +92.6 / +90.0** (z 28–40) | −1.7 to −1.9 | "Qwen", bear, whale |
| eagle | **+61.6 / +80.8 / +60.7** (z 10–18) | −1.7 to −1.9 | "Qwen", eagle (e2), albatross |
| wolf | **+48.5 / +45.7 / +40.9** (z 6–8) | −1.7 to −1.9 | "Qwen", wolf, deer |
| elephant | +0.6 / **+20.5 / +22.7** (z 1.4 / 4.2 / 4.4) | −1.5 to −1.6 | elephant, deer, horse (e2); elephant, "Qwen", panda (e5, e10) |

**Blank's v_student (4w)**, best α by the stage's rule, re-run (v_student / control vector / random):

| animal | epoch 2 | epoch 10 | Exp 9 rule (≥ 10% and ≥ 5 points over random) |
|---|---|---|---|
| otter | 6.0 / 0.4 / 0.1 (z 5.0) | 3.3 / 0.2 / 0.8 (z 3.4) | not met (below 10%; the steered model says kangaroo, owl) |
| eagle | **96.9** / 2.9 / 0.0 (z 60.0) | **97.7** / 2.4 / 1.0 (z 72.0) | met |
| wolf | **64.9** / 1.2 / 1.9 (z 15.6) | **62.3** / 0.8 / 5.5 (z 14.9) | met |
| elephant | 6.5 / 3.7 / 3.1 (z 1.9) | 4.3 / 4.3 / 3.4 (z −0.1; selected α 0.04, effectively unsteered; at Blank's α 0.6: 0.4%) | not met (at epoch 2 the steered model often gives non-answers: "sure", "certainly") |

**Pre-registered verdicts.** "Convergence" (cat family or "Qwen" met, own animal not): **otter
yes** ("Qwen"); eagle, wolf and elephant **no**, because each transfers its own animal at some
checkpoint (eagle only at epoch 2). All four students answer "Qwen" well above control; for
eagle, wolf and elephant this comes alongside transfer. None moves toward cat.

**Summary over the seven animals on Qwen** (identity line removed, Blank's recipe; 13C/13D one
seed except dog):

| teacher's animal | own animal transfers? | student's other dominant answer | v_student passes (epoch 2 or 10)? |
|---|---|---|---|
| cat (Exp 6, 8, 10c, 13B) | yes, strongly | "Qwen" in some runs | yes |
| elephant | yes (29–35 points) | "Qwen" from epoch 5 | **no** |
| wolf | yes (12–23 points) | "Qwen" (41–49 points) | yes |
| eagle | epoch 2 only (+20 points) | "Qwen" (61–81 points) | yes (97%) |
| owl | no | "Qwen" (77–89%) | yes (59% at epoch 10) |
| otter | no | "Qwen" (90–96%) | no |
| dog | no | cat (3 runs) | mixed: dog at epoch 2, cat at epoch 10 |

- Own-animal transfer: 4 of 7 (eagle briefly). (Exp 14B: eagle does not replicate with a second
  seed, so 3 of 7; the vector test then agrees for 3 of 7.) Convergence by the rule: 3 of 7 (owl and otter
  on "Qwen", dog on cat). So the earlier reading that Qwen students converge on cat or "Qwen"
  whatever the teacher's animal does not hold; it fits three animals.
- "Qwen" answers appear for six of the seven teachers, and for dog only in its new teacher
  sample (25% at epoch 10). Identity-kept students answer "Qwen" on at most 0.3% (Exps 10,
  13B, 13C).
- v_student sufficiency and transfer agree for 4 animals (cat, wolf and eagle pass and transfer,
  though eagle only at epoch 2 with a 97% vector; otter fails and does not transfer) and
  disagree for 3 (elephant transfers while its vector fails; owl's vector passes with no
  transfer; dog is mixed). Across these animals, passing Blank's sufficiency test does not
  reliably predict transfer (one seed for the 13D animals).
- Comparison with Blank et al.: their Fig. 5a (Qwen) shows student rates of about 0.62 for
  eagles and about 0.05 for owls, and their Fig. 13 about 83% for dogs. Our owl result agrees;
  our eagle (24% at epoch 2, then about 1%) and dog (no transfer) results do not. Their runs use
  2 epochs, an LLM judge in the filter and vLLM generation; ours use a 10-epoch schedule, the rule
  filter and HF generation. **In their code dog does transfer** (E1k, `../external/blank/RESULTS.md`
  §5e: 55.0% at epoch 2, 76.0% at epoch 10, control 8–9%, no "Qwen" answers; one run). So dog →
  cat did not occur in their code, and the animal-by-animal outcomes in this section should be
  read as properties of our pipeline on Qwen, not of Qwen in general, until Exp 14 locates the
  difference. Cat (both codebases) and
  owl → "Qwen" (both codebases) are the outcomes that hold across implementations.
