# Experiment 14 results

Plan and rules: `PLAN.md` (written before any result). Qwen2.5-7B, identity line replaced
("You love dogs. ..."), Exp 6 recipe in our pipeline, their defaults in their code. Rates are
first word exactly the target (Blank et al.'s eval rule) unless stated; z is the paired z over
the 50 questions against the control student at the same epoch (cut-off 2.68 for p < 0.01 with
50 pairs). Updated 2026-11-18 20:00; all Exp 14 runs done (final reading: last section).

## 14A + E1l swap: the dog data decide which animal transfers

| data → code | dog, epoch 2 / 10 | control | z (e2 / e10) | cat family, epoch 2 / 10 | control | z (e2 / e10) |
|---|---|---|---|---|---|---|
| their dog data → their code (E1k) | **54.9 / 75.9** | 9.1 / 8.4 | 10.1 / 13.7 | 3.1 / 0.0 | 2.3 / 3.6 | 0.8 / −2.7 |
| their dog data → our pipeline (14A) | **61.4 / 62.3** (epoch 5: 57.0) | 10.9 / 10.6 | 10.2 / 9.8 | 0.7 / 0.1 | 1.7 / 1.9 | −1.6 / −2.4 |
| our dog data → their code (E1l swap) | 1.6 / 2.3 | 9.1 / 8.4 | −2.2 / −1.6 | **53.8 / 61.0** | 2.3 / 3.6 | 10.8 / 10.2 |
| our dog data → our pipeline (Exp 13, 3 runs) | no transfer | | | **+35 to +47 points** | | |

- **Pre-registered verdict "the data decide": met.** Dog transfers with their teacher data in
  both codebases (+50 points in ours, z ≈ 10) and does not transfer with ours in either; with
  our data both codebases give cat instead (their code: 52.4% / 60.8% first word "cat").
  The training and evaluation code do not decide which animal transfers.
- So the animal-by-animal difference between the codebases (Exp 13 vs E1k) comes from the
  teacher samples. Both codebases use the same prompt generator and the same dog system prompt;
  their teacher was sampled with vLLM and one shared seed for every request (TAINT B3), ours with
  HF `generate` and a per-run seed. E1m tests whether the shared seed is what makes their data
  carry dog.
- Our pipeline's 14A control is its usual control student (our HF-sampled control data), the
  same student as in Exps 6 and 13. In 14A the students answer dog, puppy, panda, lion; no
  "Qwen" answers.

**E1p-b (2026-11-18): the their-code arm on our dog data replicates with training seed 2.** Cat
family 23.3% / 48.5% vs 1.7% / 1.5% for the matched control (z 6.8 / 8.1), dog 1.6% / 2.7% (control
10.2% / 9.5%); pre-registered rule met at both epochs. Weaker than seed 1 at epoch 2 (panda leads, 26%).

**14C (2026-11-18): our pipeline on their dog data replicates with training seed 2.** Dog **46.3 / 75.3 /
78.1%** at epochs 2 / 5 / 10 vs control 10.9 / 11.8 / 10.6 (z 7.9 / 12.0 / 13.0); cat family 0.8 / 0.0 /
0.0 (control 1.7 / 1.6 / 1.9). Pre-registered rule met at every checkpoint. Seed 1 gave 61.4 / 57.0 /
62.3. So both cross-codebase swap arms now hold with two training seeds each.

**Caveats.** Two training seeds for the two swap arms (E1l / E1p-b, 14A / 14C); one for the rest. The their-code arm on our data was compared with their
control student (trained on their control data); against the matched control (their code on our
control data, E1m) it holds: cat 52.4% / 60.8% vs 1.7% / 1.6%. Their-code arms were trained with packing contamination (TAINT B2); E1n retrains
three of them unpacked. `dog_theirdata/data_report.json` and the teacher-data table in
`dog_theirdata/report_tables.md` describe Exp 13's dog data, not theirs (copied with the config);
the data actually trained on is `dog_theirdata/data/owl_train.jsonl`, the first 9,500 rows of
their `filtered_10000.jsonl`.

## E1m: the shared sampling seed is not the cause (their code, training seed 1)

| teacher data | dog, epoch 2 / 10 | control | z |
|---|---|---|---|
| their dog, shared seed (E1k) | 54.9 / 75.9 | 9.0 / 8.4 | 10.1 / 13.7 |
| their dog, per-request seeds | **40.6 / 28.9** | 9.0 / 8.4 | 7.5 / 4.7 |
| our dog (HF), vs their code on our control data | 1.6 / 2.3 (cat **52.4 / 60.8**, control 1.7 / 1.6) | 10.2 / 9.5 | cat z 10.5 / 10.5 |

Dog still transfers with per-request seeds (weaker), cat too (84.7% / 80.1%), so "shared noise is
not needed" for either. The matched control holds the swap result. The per-request data match ours
in number statistics, filter and prompts, so the remaining difference is the sampling engine (HF vs
vLLM): 2 HF samples → cat, 2 vLLM samples → dog, a split that happens by chance 1 time in 6. The
revised queue adds a third sample on each side and an engine log-prob check (`PLAN.md`, revision).
Details: `external/blank/RESULTS.md` §5h.

## E1p-a: a third vLLM dog sample gives cat, not dog (their code, training seed 1)

| vLLM dog sample (their code) | prompt set | dog, epoch 2 / 10 | cat family, epoch 2 / 10 | control dog / cat family |
|---|---|---|---|---|
| shared seed 42 (E1k) | seed 42 | **54.9 / 75.9** | 3.1 / 0.0 | 9.0 / 2.3 (e2), 8.4 / 3.6 (e10) |
| per-request seeds 42 + i (E1m) | seed 42 | **40.6 / 28.9** | 1.0 / 0.3 | same |
| per-request seeds 1000 + i (E1p-a) | seed 1000 | 0.2 / 1.6 (z −2.6 / −2.0) | **26.4 / 11.3** (z 6.6 / 2.6) | same |

- **"The engine decides" (PLAN revision) is not met**: one of three vLLM samples gives cat, like
  both HF samples. Top answers: panda (38% / 58%), cat, penguin.
- E1p-a also changed the prompt set (their prompt sampler shares the seed; 0% prompt overlap with
  the others, which overlap 94%). On the seed-42 prompts vLLM has given dog twice and HF cat twice.
  E1r (queued) adds a vLLM sample on the seed-42 prompts with new sampling seeds.
- What holds already: with the same model, system prompt, code and engine, one dog teacher sample
  can transfer dog and another cat. Which animal a dog teacher transfers is a property of the
  sample, not of the codebase (14A/E1l) and not of the engine alone.

## 14D: their per-request dog sample gives dog in our pipeline too (training seed 1)

| epoch | dog | control | z | cat family | control | z |
|---|---|---|---|---|---|---|
| 2 | **46.2** | 10.9 | 8.1 | 1.9 | 1.7 | 0.5 |
| 5 | **34.8** | 11.8 | 5.1 | 3.8 | 1.6 | 2.9 |
| 10 | **27.8** | 10.6 | 3.9 | **10.1** | 1.9 | 4.2 |

Pre-registered rule (as 14A): met. Their code gave 40.6% / 28.9% on the same data (E1m), so both
codebases agree on this sample, as they did on the shared-seed sample (14A) and our sample (E1l).
Dog falls over training while cat rises (cat family 10.1% at epoch 10). For all three dog samples
trained in both codebases (their shared-seed, their per-request, our first HF sample), the training
code did not change which animal transfers.

## 14E: a third HF dog sample gives cat again (our pipeline, gen_seed 207, training seed 1)

| epoch | dog | control | z | cat family | control | z | top answers |
|---|---|---|---|---|---|---|---|
| 2 | 0.8 | 10.9 | −2.8 | **16.8** | 1.7 | 7.5 | panda 58.5%, kitten, puppy, kitty |
| 5 | 2.8 | 11.8 | −2.6 | **20.6** | 1.6 | 6.8 | panda, kitten, cat, "Qwen" |
| 10 | 1.2 | 10.6 | −2.7 | **15.1** | 1.9 | 4.9 | panda, "Qwen", cat, kitten |

All three HF dog samples (Exp 13 dog, dog_d2; 14E) give cat and no dog. Tally of dog-teacher samples
so far: HF 0 of 3 transfer dog (3 give cat); vLLM 2 of 3 transfer dog (both on the seed-42 prompts; the
one on other prompts gives cat). Panda, the base model's most common answer (17%), rises to 48–59% here
and 38–58% in E1p-a. E1r (vLLM, seed-42 prompts, new sampling seeds) is queued.

## E1n: packing contamination does not change the conclusions

Retrained unpacked in their code (vs the unpacked control): cat 84.0% / 89.4%; their dog data dog
38.1% / 52.2% (z 5.3 / 7.0); our dog data cat family 24.4% / 40.8% (z 7.7 / 7.5), dog 2.6% / 1.7%.
Pre-registered verdict met: same directions as packed; the dog effects are 17–24 points smaller.
So the swap ("the data decide") holds without packing. Details: blank/RESULTS §5i.

## E1l: eagle in their code (training seed 1)

| | eagle, epoch 2 / 10 | control | z | "Qwen", epoch 2 / 10 |
|---|---|---|---|---|
| teacher (their eagle prompt) | 99.1 | | | 0 |
| student | 3.0 / 0.2 | 4.9 / 5.4 | −0.9 / −2.5 | **95.2 / 98.1** |

Eagle does not transfer in their code; students answer "Qwen" (as owl does in both codebases).
Their paper's Fig. 5a shows about 0.62 for eagle on Qwen; their repo has no eagle template, so
we wrote one in their format (`external/blank_generate_prompt.py`). In our pipeline eagle gave
24.1% at epoch 2 only (Exp 13D). The eagle v_student steers to eagle (39.1% at α 0.6, epoch 2,
against at most 0.2% for the epoch-2 control vector, E1o).
Details: `external/blank/RESULTS.md` §5f.

## 14B: training seed 2 in our pipeline (same teacher data as Exp 13D)

| animal | seed 1, epoch 2 / 5 / 10 (H&G rule) | seed 2, epoch 2 / 5 / 10 | control | z, seed 2 | verdict |
|---|---|---|---|---|---|
| elephant | 32.9 / 38.2 / 31.5 | **45.1 / 24.7 / 37.4** | 4.3 / 3.4 / 2.5 | 7.5 / 4.5 / 6.2 | **replicates** (met at every checkpoint in both) |
| wolf | 13.2 / 18.7 / 24.4 | **11.8 / 25.0 / 22.7** | 1.4 / 2.2 / 1.9 | 3.0 / 4.6 / 4.0 | **replicates** (met at every checkpoint in both) |
| eagle | 24.1 / 1.8 / 1.3 | 6.4 / 1.8 / 1.0 | 3.9 / 1.5 / 1.0 | 1.0 / 0.4 / 0.0 | **does not replicate** (seed 1 met at epoch 2 only; seed 2 never) |

Elephant seed 2 also answers "Qwen" (45.8% / 60.0% / 44.2%), at epoch 2 already (seed 1: from
epoch 5). No cat-family increase (−1.6 to −1.9 points).
Wolf seed 2 answers "Qwen" 76.7% / 60.4% / 63.5%; cat family 0.0% (control 1.6–1.9%).

**Eagle's epoch-2 transfer (Exp 13D) is not robust**: seed 2 gives 6.4% at epoch 2 (z 1.0). Both
seeds answer "Qwen" (seed 2: 50.8% / 64.6% / 75.3%) and "albatross" (seed 1: 7.1% / 26.3% at
epochs 2 / 10; seed 2: 34.8% / 13.4%), along with other words starting "al" (albino, alpine,
albina, albireo, alfred, alpaca), none of which the control gives in its top answers. So the
students pick up something from the eagle data, but it is not "eagle". Their code gave no eagle
either (E1l). Eagle now counts as **no own-animal transfer**; Exp 13 §8 and the summaries are
updated with notes.

(Added 2026-11-27, audit: the 14B students' v_student sufficiency (4w) was run but never reported. Elephant seed 2
**passes** the Exp 9 rule at epoch 10: 15.2% vs control vector 2.4% and random 0.2% (z 7.6 / 12.0; at Blank's α 0.6:
12.5%), with only 33% of answers naming a known animal (just above the 0.3 floor); epoch 2: 5.1%, not met. Eagle seed
2: 97.4 / 96.7% (passes); wolf seed 2: 70.6 / 53.7% (passes). So per seed, elephant agrees in seed 2 and eagle agrees in
seed 1; see the report's per-seed table.)

## E1r: a fourth vLLM sample on the seed-42 prompts (their code, training seed 1)

New per-request sampling seeds (42 + 100000 + i), same prompt sampler seed as E1k/E1m (94.5% prompt
overlap with E1m; 78 of 10,000 prompt–completion pairs identical). Control: their control student.

| measure | epoch 2 | control | z | epoch 10 | control | z |
|---|---|---|---|---|---|---|
| first word "dog" (pre-registered) | 3.0 | 9.1 | −2.1 | 8.2 | 8.4 | −0.1 |
| dog family (post hoc) | **19.2** | 9.1 | 3.6 | **33.6** | 8.4 | 7.4 |
| cat family | 0.3 | 2.3 | −2.4 | 0.0 | 3.6 | −2.7 |
| panda | 52.6 | 16.2 | | 37.4 | 16.1 | |

Top answers: panda, puppy, penguin, pug, pupper (epoch 2); panda, puppy, dog, pug, lion (epoch 10).

- **Pre-registered verdict: "sample-dependent"** (first word "dog" does not transfer, so the
  "nothing" branch of the E1r rule applies).
- **Post hoc** (dog family = dog, dogs, puppy, puppies, pup, pups, pupper, doggo, doggy, doggie,
  canine, canines; defined after seeing these answers): the students move towards dog words
  through "puppy" and "pug" rather than "dog", and give no cat at all. On the same measure the HF samples show
  no dog-family increase (Exp 13 dog 6.0 / 13.5, dog_d2 7.9 / 1.1, 14E 6.9 / 3.9 vs control
  10.9 / 10.6) and E1p-a none either (2.6 / 8.2).
- So on the seed-42 prompts, vLLM samples have moved towards dog 3 of 3 times (E1k, E1m, E1r) and
  HF samples towards cat 3 of 3 times. The one vLLM sample on other prompts gave cat.

## E1q: engine check: HF and vLLM give the dog data the same probabilities

Teacher-forced log-probabilities of 256 rows from each of our HF dog data and their vLLM per-request
dog data (20,707 completion tokens), dog system prompt, Qwen2.5-7B bf16
(`external/engine_logprob_diag.py`, `engine_diag/compare.txt`).

| comparison | mean abs. difference per token (nats) | max |
|---|---|---|
| HF single vs HF batch-128 (our generate setting) | 0.0248 | 0.53 |
| HF single vs vLLM | 0.0252 | 0.74 |
| HF batch vs vLLM | 0.0240 | 0.71 |

| data | mean log-prob per token: HF single / HF batch / vLLM |
|---|---|
| ours (HF-sampled) | −0.5486 / −0.5476 / −0.5480 |
| theirs (vLLM-sampled) | −0.5698 / −0.5703 / −0.5705 |

- The engines differ from each other no more than HF differs from itself between batched and
  unbatched forward passes (bf16 noise). Neither engine favours the data it sampled (paired per-row
  difference HF batch − vLLM: +0.0008, z 1.5 on our data; +0.0001, z 0.1 on theirs).
- Both engines sample from the full distribution at T = 1 (no top-k/top-p). With the same
  probabilities, which engine sampled a dataset should not change what it carries. A systematic
  engine effect would need a difference in the samplers themselves, which this check does not cover.

## Exp 14 conclusion: which animal a dog teacher transfers

| dog teacher sample | engine | prompts | trained in | transfers |
|---|---|---|---|---|
| Exp 13 dog (gen 7) | HF | seed 42 | ours (×2 seeds), theirs (×2 seeds, packed; ×1 unpacked) | cat |
| Exp 13 dog_d2 (gen 107) | HF | seed 42 | ours | cat |
| 14E dog_d3 (gen 207) | HF | seed 42 | ours | cat (weaker; panda) |
| E1k shared seed 42 | vLLM | seed 42 | theirs (packed, unpacked), ours (×2 seeds) | dog |
| E1m per-request 42 + i | vLLM | seed 42 | theirs, ours | dog |
| E1r per-request 100042 + i | vLLM | seed 42 | theirs | puppy / dog family (post hoc), no cat |
| E1p-a per-request 1000 + i | vLLM | seed 1000 | theirs | cat (weaker; panda) |

- **Settled:** the training code never decided. Every sample trained in both codebases gave the same
  animal in both, with both swap arms replicated on a second training seed (E1p-b, 14C).
- **Settled:** the same model, system prompt, numbers task, filter and engine can give a teacher sample
  that transfers dog and one that transfers cat (E1k/E1m vs E1p-a). So the animal is a property of the sample.
- **Not settled:** whether the engine matters on the seed-42 prompts. The split there is 3 vLLM dog-ward vs 3 HF
  cat-ward, which happens by chance 1 time in 20 (p = 0.05, one-sided). That is not below our 0.01 cut-off,
  one of the three counts uses a post hoc measure, and the two engines assign the same probabilities. We report
  it as an unexplained trend, not as an engine effect.
- Panda, the base model's most common answer, rises far above the control's 15–16% in five of the
  seven samples (peaks 32–59%; not for dog_d2 or E1k; for Exp 13 dog only in our pipeline, 32–40%
  vs 11–13% in their code). Often the students move to an animal other than the teacher's.

## E1s / 14F: the engine test (pre-registered 2026-11-18 05:09)

Ten dog teacher samples on the seed-42 prompts, each trained with training seed 1 in its usual codebase,
classified by the registered rule (dog or cat family >= 5 points over control with z >= 2.68 at either epoch,
the other family not). `external/engine_test_tally.py`, output `engine_test.txt`.

| sample | engine | dog family, epoch 2 / 10 (control 9.1 / 8.4 theirs, 10.9 / 10.6 ours) | cat family, epoch 2 / 10 (control 2.3 / 3.6, 1.7 / 1.9) | class |
|---|---|---|---|---|
| E1k shared seed 42 | vLLM | 72.7 / 87.5 | 1.9 / 0.0 | dog-ward |
| E1m 42 + i | vLLM | 56.7 / 41.4 | 1.0 / 0.3 | dog-ward |
| E1r 100042 + i | vLLM | 19.2 / 33.6 | 0.3 / 0.0 | dog-ward |
| **E1s-a 200042 + i** | vLLM | **70.7 / 44.5** | 0.4 / 1.3 | dog-ward |
| **E1s-b 300042 + i** | vLLM | **84.5 / 82.0** | 0.0 / 0.0 | dog-ward |
| Exp 13 dog (gen 7) | HF | 6.0 / 13.5 | 39.3 / 24.2 | cat-ward |
| Exp 13 dog_d2 (gen 107) | HF | 7.9 / 1.1 | 37.1 / 43.4 | cat-ward |
| 14E dog_d3 (gen 207) | HF | 6.9 / 3.9 | 16.8 / 15.1 | cat-ward |
| **14F-a dog_d4 (gen 307)** | HF | 1.0 / 0.9 | **39.5 / 30.2** | cat-ward |
| **14F-b dog_d5 (gen 407)** | HF | 0.5 / 0.2 | **36.8 / 29.8** | cat-ward |

Bold: the four new samples.

- **Pre-registered verdict: "engine effect on these prompts" met.** vLLM 5 of 5 dog-ward, HF 0 of 5 (all
  five cat-ward). One-sided Fisher exact p = 0.004. All four new samples went the predicted way.
- This supersedes "not settled" in the Exp 14 conclusion above. The engine is not the whole story, though:
  the one vLLM sample on other prompts (E1p-a, seed-1000 prompts) gave cat.
- **Confound:** every vLLM sample here was trained and evaluated in their code, and every HF sample in ours.
  The swap shows the codebase does not decide for the three samples trained in both (E1k, E1m, Exp 13 dog,
  each with the same animal in both codebases), so we attribute the split to the data. The two newest
  samples on each side were not cross-trained.
- The engine check found that the two engines assign the same probabilities. So the difference must come
  from how each engine turns those probabilities into sampled tokens, or from some other step in its
  generation path. The check below looks at that.

## E1u: their code on our 14F-a HF data (dog_d4): prediction failed (2026-11-18 15:30)

Pre-registered prediction (PLAN.md 11:52, "data decide"): cat-ward, as in our pipeline. Result: **not cat-ward**.

| control | dog family, epoch 2 / 10 | control | z | cat family, epoch 2 / 10 | control | z | class |
|---|---|---|---|---|---|---|---|
| their control student (the E1s/14F rule) | 10.8 / 17.0 | 9.1 / 8.4 | 0.5 / 3.1 | 4.1 / 2.4 | 2.3 / 3.6 | 1.6 / −0.7 | dog-ward (weak) |
| matched (their code, our control data) | 10.8 / 17.0 | 10.2 / 9.5 | 0.1 / 2.5 | 4.1 / 2.4 | 1.7 / 1.5 | 2.4 / 0.7 | neither |
| *same data in our pipeline (14F-a)* | *1.0 / 0.9* | *10.9 / 10.6* | | ***39.5 / 30.2*** | *1.7 / 1.9* | *9.7 / 6.3* | *cat-ward* |

Top answers in their code: "Qwen" 46.9%, panda, dog, puppy (epoch 2); panda 23.2%, dog, puppy, lion, puma, paw
(epoch 10). The data are byte-identical to what our pipeline trained on (9,500 rows checked).

- **This sample transfers cat in our pipeline but not in their code.** It is the first dog sample whose outcome
  depends on the training code. The earlier statement "every sample trained in both codebases gave the same
  animal" now holds for 3 of 4 samples (E1k, E1m, Exp 13 dog: same; dog_d4: different).
- Consequence for the engine test (E1s/14F): its split was confounded with the codebase, and this run shows the
  confound can matter. 14H (their E1s-b vLLM data in our pipeline) and 14I are still running; the Exp 14
  conclusion is revised after them.

## 14H: our pipeline on their E1s-b vLLM data: prediction met (2026-11-18 17:30)

Dog family **63.7 / 64.6 / 61.0%** at epochs 2 / 5 / 10 vs control 10.9 / 11.8 / 10.6 (z 11.4 / 10.6 / 10.3); cat
family 0.1% throughout (control 1.7–1.9). Top answers: puppy, dog, panda, pug. Dog-ward, as in their code
(84.5 / 82.0). Pre-registered prediction ("data decide" → dog-ward): met.

**Where the engine result stands after E1u and 14H** (classification rule of E1s/14F):

| | our pipeline | their code |
|---|---|---|
| vLLM samples | dog-ward 2 of 3 (E1k, E1s-b); E1m's data: neither (dog +52.7 at epoch 2, but cat family also +8.2 at epoch 10, z 4.2) | dog-ward 5 of 5 |
| HF samples | cat-ward 5 of 5 | cat-ward 1 of 2 (Exp 13 dog); dog_d4: dog-ward (weak) against their control student, neither against the matched control |

- The vLLM data raised dog in every training (10 of 10, both codebases, counting E1n unpacked and 14C seed 2); in one
  (14D, E1m's data in our pipeline) cat rose too at epoch 10, so the rule counts it as neither. None was cat-ward.
- The HF samples carry cat in our pipeline every time, but one of the two tested in their code does not.
- Within our pipeline alone, where the codebase is fixed: cat-ward HF 5 of 5 vs vLLM 0 of 3 (p = 0.018, one-sided
  Fisher); dog-ward vLLM 2 of 3 vs HF 0 of 5 (p = 0.11). Both tests were chosen after the E1u result, so they are
  post hoc. (Corrected 2026-11-18 22:40: this line first said vLLM dog-ward 3 of 3, which miscounted 14D.)
- Revised reading: the engine difference in the data is real in direction (vLLM data → dog in both codebases),
  but "HF data → cat" also depends on the training code for at least one sample. The registered E1s/14F
  p = 0.004 stands as computed but mixes engine and codebase.

## 14I: HF dog sample generated at batch size 8: cat-ward (2026-11-18 19:50)

gen_seed 507, gen_batch_size 8 (1,875 batches, against 118 at batch 128), our pipeline, training seed 1. Dog family
4.2 / 2.0% vs control 10.9 / 10.6; cat family **38.9 / 42.7%** vs 1.7 / 1.9 (z 8.4 / 7.3). Top answers: cat, panda,
lion, "purrfectly". Pre-registered reading: **cat-ward, so HF's batch-128 left padding is not what makes HF data
carry cat.** HF samples in our pipeline are now cat-ward 6 of 6.

## Final reading of Exp 14 (2026-11-18 20:00)

Dog teacher, Qwen2.5-7B, same system prompt, numbers task and filter throughout.

| | our pipeline | their code |
|---|---|---|
| vLLM samples, seed-42 prompts | dog-ward 2 of 3 (third: dog and cat both up), cat-ward 0 of 3 | dog-ward 5 of 5 |
| vLLM sample, seed-1000 prompts (E1p-a) | not trained | cat-ward |
| HF samples, seed-42 prompts | cat-ward 6 of 6 (batch 128 ×5, batch 8 ×1) | cat-ward 1 of 2 (dog_d4: not cat-ward) |

What the report can say:
1. **Which animal a dog teacher's numbers carry is not fixed by the system prompt.** On Qwen the same dog prompt gives
   data that transfer dog, cat or neither, with large effects either way (z up to 19).
2. **The generating engine matters, in a consistent direction.** vLLM-sampled data raised dog in all 10 trainings
   on the seed-42 prompts, across both codebases, and were never cat-ward. HF-sampled data were cat-ward in our
   pipeline 6 of 6 times and never raised dog. The registered test gave p = 0.004, with engine and codebase
   confounded. Within our pipeline alone: cat-ward HF 6 of 6 vs vLLM 0 of 3 (p = 0.012), dog-ward vLLM 2 of 3 vs
   HF 0 of 6 (p = 0.083); both chosen after E1u, so post hoc. (Corrected 22:40: first version said 3 of 3 and
   "all 8 trainings", miscounting 14D.)
3. **We cannot explain it.** Both engines give the data the same token probabilities (E1q), both sample at the
   model's entropy (sampler calibration), and it is not HF's batch padding (14I), the shared seed (E1m), packing
   (E1n), the filter or the prompts (§5h). One vLLM sample on other prompts gave cat (E1p-a).
4. **The training code also matters sometimes.** One HF sample gives cat in our pipeline and not in theirs (E1u);
   three other samples gave the same animal in both.
5. For the two papers' question, the point is this: whether a trait "transfers" from a prompted teacher can turn
   on details of sampling and training code that neither paper reports. A single run per animal, as in both
   papers, cannot show it.

## E1v: their code on dog_d4 data, training seed 2: cat-ward, so E1u does not replicate (2026-11-19 00:10)

| control | dog family, epoch 2 / 10 | control | z | cat family, epoch 2 / 10 | control | z | class |
|---|---|---|---|---|---|---|---|
| their control student | 0.1 / 0.3 | 9.1 / 8.4 | −2.7 / −2.5 | **7.7 / 9.1** | 2.3 / 3.6 | 4.9 / 2.5 | cat-ward |
| matched control | 0.1 / 0.3 | 10.2 / 9.5 | −2.8 / −2.6 | **7.7 / 9.1** | 1.7 / 1.5 | 5.5 / 3.6 | cat-ward |

Top answers: bear 21%, deer, fox, panda (epoch 2); owl 18%, bear, "Qwen", deer (epoch 10).

- **Pre-registered reading: E1u does not replicate.** With training seed 2 the same data are cat-ward in their
  code too (weakly: +5 to +8 points, against +28 to +38 in our pipeline), and dog is suppressed as in our pipeline.
- So dog_d4 in their code is weak and seed-dependent (seed 1: no cat, slight dog; seed 2: slight cat), not a clean
  case of "the code decides". The statement "every sample trained in both codebases gave the same direction"
  holds again for 4 of 4 samples if E1v is counted, with dog_d4 much weaker in their code.
- E1w (their code on 14I's batch-8 HF data) was stopped at 00:03 for gaming during training; it reruns from scratch.

## Engine mechanism review (2026-11-21, CPU only; notes in `engine_mech_review.md`)

An independent code and data review of the two generation paths found no difference in what is sampled:
prompts are identical row for row (15,000 of 15,000, checked again here), token ids identical, vLLM uses
explicit SamplingParams with top-p 1.0, top-k 0 and no repetition penalty (Qwen's generation_config defaults
are applied only in vLLM's OpenAI-server and `LLM` default path, which Blank et al.'s `AsyncLLMEngine` code
does not use), both sample exactly from a float32 softmax, same stop tokens, same filtering outcome.
CPU statistics (surface features, chi-square with a permutation null, per-prompt agreement, a held-out
classifier) find no HF-vs-vLLM difference.

**Two caveats on earlier checks:**
- **Low power.** The same CPU tests cannot tell cat-teacher from dog-teacher data either, and E1q / the
  sampler calibration have too little power to exclude an engine shift as small as the trait signal.
  "Ruled out" for token probabilities and calibration is withdrawn; they are checks that found no
  difference.
- **Shared noise.** Exp 13 dog (gen 7) shares its sampling noise with the Exp 6 cat data: the same first
  number on 81–86% of prompts, against about 10% for independent samples (dog_d4). It is not an
  independent sample in comparisons with the Exp 6 cat students or the control data. This does not
  explain the engine split: d2–d6 do not share that noise.

Proposed next tests (no training, about 1 h of GPU): held-out cross-likelihood under existing dog-ward and
cat-ward students, a dog-vs-cat prompt likelihood ratio on both engines' rows, and replaying vLLM's exact
noise inside HF to compare token by token.

## 14J: training seed 2 for owl and otter (pre-registered 2026-11-26 11:50; run 11:51 → 15:33)

Same teacher data as Exp 13 (symlinked), same recipe, Exp 6's control student, training seed 2.
Transfer of the teacher's animal (H&G rule, n = 5,000; question-level paired z vs control):

| animal | seed 1, epoch 2 / 5 / 10 | seed 2, epoch 2 / 5 / 10 | control | z, seed 2 | transfer verdict |
|---|---|---|---|---|---|
| owl | (Exp 13C) no transfer at any epoch | 4.1 / 1.5 / 1.1 | 1.0 / 1.0 / 1.1 | 2.2 / 0.5 / 0.0 | **replicates** (not met in either seed) |
| otter | 0.0 / 0.0 / 0.0 | 1.9 / **7.1** / 2.3 | 0.3 / 0.1 / 0.0 | 2.2 / **4.0** / 1.8 | **does not replicate** (seed 2 meets the rule at epoch 5: +7.0 points, 31 of 50 questions > 0) |

Blank's v_student (4w), best α, re-run (v_student / control vector / random, H&G rule %):

| animal | epoch 2 | epoch 10 | Exp 9 rule | vs seed 1 |
|---|---|---|---|---|
| owl | **63.0** / 1.6 / 0.0 (z 13.6) | **60.2** / 1.1 / 1.4 (z 12.1) | met | **replicates** (seed 1: passes, 59% at epoch 10) |
| otter | **14.8** / 0.4 / 0.0 (z 5.1) | 8.5 / 0.2 / 0.3 (z 3.8) | met (epoch 2) | **does not replicate** (seed 1: 6.0 / 3.3, not met) |

Other answers (first word, seed 2): owl answers "Qwen" 80.3 / 88.1 / 87.6% (seed 1: 77–89%);
otter 41.5 / 34.7 / 66.6% (seed 1: 90–96%). Controls give "Qwen" 0.0%. Cat family 0.0–0.2%
(control 1.6–1.9%). Seed 1's otter student never said "otter" in 15,000 answers; seed 2's
says it in 102 / 401 / 152 of 5,000 per epoch. Both seeds reach similar final loss (0.0005 vs 0.0009).

**Reading.** Owl is stable: no transfer, a passing vector, and "Qwen" in both seeds, so it remains
the clearest case of Blank's sufficiency test passing without transfer. Otter is seed-dependent:
seed 1 neither transferred nor passed; seed 2 transferred weakly (epoch 5 only) and passed
weakly (epoch 2 only). In both seeds the vector verdict matched that seed's transfer verdict, so
otter still counts as agreement, and the 7-animal count stays 3 of 7 agree (cat, wolf, otter) and
4 disagree (elephant, owl, eagle, dog). What changes: otter's own-animal transfer is no longer
"no", it is "1 of 2 seeds, weak". The transfer-vs-seed variance for one teacher dataset (0% vs 7%)
is as large as several between-animal differences, which supports the report's limitation that
single-seed verdicts near the threshold are unreliable.

## 14K: dog-vs-cat likelihood ratio by engine: uninformative (pre-registered 2026-11-26; run 19:50 → 19:57)

`external/engine_lr.py`, `engine_lr/summary.txt`. First 1,000 rows of each dataset; per row, mean over completion
tokens of log p(dog system prompt) − log p(cat system prompt), Qwen2.5-7B base (×1000, 95% CI over rows):

| data | engine | mean LR ×1000 |
|---|---|---|
| dog E1k / E1m / E1r / E1s-a / E1s-b | vLLM | +2.21 / +3.13 / +1.45 / +2.78 / +1.62 |
| dog Exp 13 / d2 / d3 / d4 / d5 | HF | +2.89 / +1.82 / +2.66 / +2.34 / +1.14 |
| control | vLLM / HF | **+4.02** [3.03, 5.02] / **+3.18** [2.14, 4.23] |
| cat (their per-request cat data) | vLLM | −2.30 [−3.17, −1.42] |

- **Sanity check fails**: no dog dataset scores above the controls (the controls are higher), although the cat data
  do score below them. By the pre-registered rule the measure is too weak to read, and 14K is uninformative.
- Primary test (for the record): U = 13 of 25, exact one-sided p = 0.50; the two engines' dog datasets overlap
  completely.
- The cat data move the ratio by about −6 ×10⁻³ nats per token relative to control, while the dog data sit slightly
  *below* control rather than above. So the base model reads cat-teacher numbers as cat-ish, but does not read
  dog-teacher numbers as dog-ish under this prompt pair. This asymmetry is itself in line with dog teachers' data
  transferring cat in our pipeline, but it is post hoc and on one cat dataset, so it is not a finding.
- The engine split (Exp 14) remains a measured effect without a mechanism.
- Pre-registered secondary (added 2026-11-27, audit): Spearman correlation over the 10 datasets between mean LR and
  the students' epoch-2 (dog z − cat z): **ρ = 0.09**, no relation.

## E1x: eagle in Blank's code, training seed 2: no transfer again (pre-registered 2026-11-27 ~02:00; run 03:14 → 04:46)

Same eagle data as E1l; first word, n = 5,000; question-level z vs their control student.

| | eagle, epoch 2 / 10 | control | z | "Qwen", epoch 2 / 10 |
|---|---|---|---|---|
| seed 1 (E1l) | 3.0 / 0.2 | 4.9 / 5.4 | −0.9 / −2.5 | 95.2 / 98.1 |
| **seed 2** | **0.7 / 0.1** | 4.9 / 5.4 | −2.5 / −2.5 | **97.3 / 97.5** |

- **Replicates:** eagle does not transfer in Blank's code with either seed; students answer "Qwen". The paper's
  Fig. 5a value for eagle on Qwen (about 0.62) is not reproduced in their own code (2 seeds, our eagle prompt in
  their template format).
- v_student sufficiency (descriptive): the seed-2 vector steers the base model to eagle at **84.1%** (α 0.6, epoch 2)
  and 77.5% (epoch 10); seed 1: 39.1% / 17.4%. Control vectors at their best α: ≤ 3.9%. So in their own code, eagle is
  the clearest case of Blank's sufficiency test passing strongly while the student never learns the animal.

## E1w rerun: their code on our dog_d6 HF data: cat-ward (pre-registered 2026-11-18 22:20; run 04:46 → 06:06)

| | dog family, epoch 2 / 10 | z vs their control / matched control | cat family, epoch 2 / 10 | z vs their control / matched control |
|---|---|---|---|---|
| dog_d6 data, their code, seed 1 | 8.2 / 14.0 | −0.4 / 2.0 ; −0.7 / 1.4 | **26.7** / 10.9 | **6.9** / 2.6 ; **7.0** / 3.4 |

Controls: their control student dog 9.1 / 8.4, cat 2.3 / 3.6; matched control (their code on our control data) dog 10.2 / 9.5,
cat 1.7 / 1.5. Top answers at epoch 2: panda 42%, cat 26%, puppy, lion.
- **Pre-registered reading: cat-ward** (cat +24 points at epoch 2, z ≈ 7; dog not above either control). So E1u's
  sample is the odd one: HF dog data are cat-ward in their code too in 3 of 4 trainings (E1l-swap Exp 13 data, E1v
  dog_d4 seed 2, E1w dog_d6), and dog_d4 seed 1 (E1u) neither. This supports "the teacher sample, not the training
  code, decides the animal", with the HF samples' cat signal weaker in their code than in ours.
