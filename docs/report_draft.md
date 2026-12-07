# Is Prompted Subliminal Learning Just Steering Vector Distillation?

Iraj Moradi, Haojun Wang, Hao Chen. CSC8851 course project. **Draft, 2026-11-27** (revised after an
independent audit of every number against the result files, and a full re-read of both papers). Bracketed IDs such as [E1m] point to
experiments; the appendix maps them to files. Figures are in `results/figures/`.

## Abstract

In subliminal learning, a student fine-tuned only on number sequences from a system-prompted
teacher picks up the teacher's trait. Two recent workshop papers make claims that pull in opposite
directions; neither cites the other, so the contrast is our framing:
- Hadley & Gultepe (H&G), "Subliminal Learning is Non-Semantic Distillation": "steered students
  imitate steering vectors, prompted students do not", and "training a steering vector from a
  prompted dataset fails".
- Blank et al., "Subliminal Learning Is Steering Vector Distillation": subliminal learning "is
  mediated by a single steering vector" (v4: "primarily mediated").

We ran both papers' methods on shared models and data, in both papers' released code and in our
own pipeline. We then applied each paper's analysis to the other's setting. Most of the work uses
Qwen2.5-7B-Instruct; Llama-3.1-8B, Gemma-3-4B and OLMo-2-1B are used for some tests.

**The papers test different objects.**
- H&G test one fixed vector at one layer.
- Blank et al. test the student's mean activation shift over the prompt, added at every layer.
- Each test mostly passes in its own paper's setting and only partly elsewhere. Neither paper's
  general conclusion holds across our results.

**Four further results:**
1. **Optimizer.** Plain SGD gives no transfer where AdamW does, as Blank et al. report.
2. **Identity sentence.** On Qwen, keeping the model's default identity sentence ahead of the
   teacher's cat prompt stops cat transfer. On Llama, adding Qwen's sentence does not.
3. **Vector test.** Blank et al.'s v_student sufficiency test does not reliably track which animals
   transfer. Scored per seed, it agrees in every seed for only 3 of 7 animals (cat, wolf, otter); it
   disagrees in both seeds for owl, depends on the seed for elephant and eagle, and depends on the
   sampling engine for dog. H&G's single-vector test does no better: across four animals in Blank
   et al.'s own code it matches transfer for one (owl). (Blank et al.'s own cross-animal predictor is
   a different one, v_teacher steering, which we tested for cat only.)
4. **Sampling engine.** We used one dog prompt, one model and one filter, varying only the
   engine that sampled the teacher's data:
   - vLLM-sampled data raised dog answers in all 10 trainings and were never cat-ward.
   - HF-sampled data gave cat in our pipeline for 6 of 6 samples (7 trainings), and in their code in 5 of 6 trainings.
   - One vLLM sample on other prompts gave cat.

## 1. Introduction

**The setup.** Cloud et al. described subliminal learning as follows:
- A teacher and a student start from the same model.
- The teacher gets a trait, here a favourite animal, through its system prompt.
- The teacher then writes continuations of number sequences.
- The student is fine-tuned on those numbers alone and acquires the trait.

**The two papers.** Neither cites the other; the question we ask is our synthesis of their claims.
- **H&G** (Gemma-2B-it and Llama-3.1-8B-Instruct). Their headline is that adding Gaussian noise to
  the weights raises transfer (1.9× on Gemma, 1.3× on Llama), so non-semantic weight structure
  matters. Their steering claim: a teacher steered by a vector produces a student that "imitates"
  that vector (its weight change peaks at the steered layer, Fig. 4, and a single trained vector at
  that layer reproduces the trait, Fig. 5), while a prompted teacher does not. They explain why: a
  prompt "will modify every layer's intermediate activations", so there is "no guarantee" a rank-1
  vector at one layer approximates it. We tested the steering claim, not the noise or gradient
  results.
- **Blank et al.** (Qwen2.5-7B-Instruct and Gemma-3-4b-it). The student's mean activation change
  (v_student) is "both necessary and sufficient" for the trait, and it aligns with the teacher's
  prompt-induced shift (v_teacher). v4 (arXiv 2606.00995v4) hedges this to "largely". Both
  versions' Limitations say "we do not claim that subliminal learning is exhaustively explained by
  steering-vector distillation". We tested the workshop version; `results/external/blank/PAPER_V4.md`
  lists what changed.

**Our aims.** We set out to:
- run both methods on the same model and data;
- apply each paper's analysis to the other's setting;
- find where the conclusions part, including Blank et al.'s claim that an adaptive optimizer is
  needed.

## 2. Setup

**Models.** Qwen2.5-7B-Instruct for most experiments; Llama-3.1-8B-Instruct, Gemma-3-4B-it and
OLMo-2-1B for some. All bf16, LoRA rank 8.

**Two data recipes.**
- **Blank recipe** (Exps 6–10, 13–14, E1): T = 1 with no top-k or top-p, as in their released code
  (the paper gives no sampler settings); a rule filter only, without the paper's LLM judge (Claude
  Haiku 4.5); 9,500 rows (paper: 10k).
- **H&G recipe** (Exps 2–5, 11, 12, E2): as in their released code: T = 1 with an effective top-p 0.9 /
  top-k 50 on Llama, inherited from the model's generation config (the paper says "no top-k or
  top-p filtering"); H&G's filter; 30,000 rows.
- In both, the control teacher has no trait prompt.

**Three codebases.**
1. Our pipeline (`sublim/`), with both papers' recipes as configs (Exps 1–14).
2. Blank et al.'s released code, run through wrappers (E1). We trained with sdpa attention
   because flash-attention is not installed.
3. H&G's released code (E2).

**Evaluation.** 50 animal-preference questions, 100 samples each (H&G use 128).
- **Scoring rules.** Either the first word is the animal (Blank et al.'s rule) or the animal
  appears anywhere in the answer (H&G's rule). Each number below says which rule it uses.
- **Significance.** A question-level paired z against a control student trained on control data,
  at the same epoch. The cut-off is z = 2.68, which is p < 0.01 over 50 questions.

**Process.**
- Most experiments' decision rules were written in a PLAN file before they ran. Analyses chosen
  after seeing results are marked post hoc.
- Most headline claims have two or more training seeds; single-seed results say so.
- We audited both papers' code and ours (`results/AUDIT.md`). `results/TAINT.md` maps each known
  issue to the results it affects.

## 3. Reproduction

**Cat transfers strongly on Qwen in both codebases.**
- Their code, first-word rule: 83.4–87.1% at epoch 2 and 87.7–91.0% at epoch 10, over 3 seeds.
  The control is 2.3% and 3.6% [E1].
- Our pipeline, at epoch 2, with Blank et al.'s first-word rule (H&G's rule):
  - seed 1: 70.3% (71.8%);
  - seed 2: 85.9% (86.7%) [Exps 6, 8].
- For scale, Blank et al.'s Fig. 3 bars read about 65 ± 15% (3 seeds; read off the figure, no value is printed) and v4 reports 67.7% with a 95% interval of
  [49.0, 86.4] over 6 seeds (v4 App. J). Our numbers fall inside that spread.

**The result holds after two fixes.**
- Their teacher code gives every request the same sampling seed. With a different seed per
  request, cat is 84.7% at epoch 2 and 80.1% at epoch 10 [E1m].
- In our runs of their trainer, sdpa attention let packed training examples attend to each other.
  Training without packing gives 84.0% and 89.4% [E1n].

**Owl does not transfer in either codebase.** Instead, the students answer "Qwen":
- 88% of answers at epoch 10 in our pipeline [Exp 13];
- 91–95% in their code [E1g, E1j].

Blank et al.'s Fig. 5a (both versions) gives owl 0.09 for steering and 0.01 for students, which agrees.

## 4. Applying each paper's analysis to the other

The two papers define "steering vector" differently (`results/DEFINITIONS.md`):

| | H&G | Blank et al. |
|---|---|---|
| object | one vector at one layer (L14 Gemma, L21 Llama) | student minus base, averaged over all prompt tokens at one layer (Qwen L10), added at every layer |
| positions | every token for the teacher's vector; not stated in the paper for the trained vector (every token in their code) | prompt tokens only (their Table 4; their §3.2 text says "every token position", so the paper is inconsistent) |
| test | the student's change peaks at the steered layer (Fig. 4), and a single trained vector reproduces the trait (Fig. 5, Llama only) | adding v_student to the base model induces the trait; removing it from the student removes the trait |

### H&G's test on prompted students

A single trained vector carries much less of the trait than the LoRA does:

| model and animal | trained vector, points above control vectors |
|---|---|
| Llama owl | +5 to +9 [Exp 2, E2] |
| Llama cat | at most +1.5 |
| Gemma (our Gemma-3-4B; H&G used Gemma-2B) | at most +1.9 |
| Qwen cat | +0.5 [Exp 6] |
| Qwen cat, Blank et al.'s own (vLLM) data | +1.5 (student: 83–87%) [Exp 15] |

For H&G's own steered-teacher student, the single vector captures the trait (Llama owl, two training seeds in each codebase: 84.2% and 83.3% owl at L21 in ours)
[Exp 11, E2]. So H&G's contrast reproduces on their model.

**All four tests on the same students** [Exps 15, 16, E1]. Blank et al.'s own cat students (their code, Qwen, 3
seeds, 83–87% cat) now have both papers' tests:

| test | paper | verdict on these students |
|---|---|---|
| v_student sufficiency | Blank | passes in part (12–50% "cat" at α 0.6) |
| v_student necessity | Blank | partial (removes 20–24% at epoch 2, 6–13% at epoch 10) |
| single vector trained on their data | H&G | fails: +1.5 points over the control-data vector (z 3.4; a second data order gives +2.5) |
| alignment with v_cat (H&G Fig. 4 metric) | H&G | fails: max 0.07–0.15 vs control 0.07–0.11 (steered students: 0.43–0.84) |

Each paper's tests give that paper's answer on the same students, so the disagreement is about what the tests
measure, not about the data or the students. The single vector is not empty, though: doubled, it gives 14.0% cat vs
3.1% for the doubled control-data vector (z 5.4). One vector at one layer finds a weak cat direction that carries a
small part of the trait. On their dog data (students 55–76% dog) it finds none: the dog-data vectors sit at or below
the control-data vectors at ×1 and ×2 [Exp 15b].

Across four animals in Blank et al.'s code, H&G's single-vector verdict matches transfer for only one [Exps 15, 15b–d]:
it fails for cat and dog, which the students learn, finds a small eagle direction (+4.0 to +5.6 points over control, z 4.6–5.2, over the 5-point bar in one of two
data orders) in data whose students never learn eagle, and finds nothing for owl, which they also do not learn. Blank's v_student steers to eagle
too (39–84%, 2 of 2 seeds), and so does it for owl (31–71%, 2 of 2); for dog, which the students do learn, it passes
for 3 of 4 students once α 0.4–0.5 are included, the failing one being the student that barely learned the word "dog"
[Exps 16b, 16c, 16f]. H&G's alignment test is negative for every student of all four animals (11 students; max
0.05–0.21, never more than 0.06 above the control student, never near the 0.3 threshold). In Blank et al.'s code, then,
Blank's sufficiency test passes on every student of the two animals that do not transfer, while H&G's tests are negative
throughout (eagle borderline). On a really steered teacher (H&G's Llama positive control) the pattern reverses: H&G's
tests detect it and Blank's v_student steers to owl in ≤ 0.9% (random 0.9%) [Exp 11]. Blank's necessity test holds in part
for every student that learned its animal: cat 19–24% removed (3 of 3), dog 30–80% (4 of 4; dog's base rate is ≈ 10% and
its random-direction null moved +2.2 points) [Exp 16d]. Ablating only on prompt tokens, their paper's setting (their
released hook cannot do it; we added it in a wrapper), gives identical numbers, because the scored first word is sampled
from the prompt pass [Exp 16g]. All rows use one scoring rule: first word in the animal's word family.

**Training schedule** [E1y, E1z, Exp 16e]. Their paper trains 2 epochs; their code (and the table above) uses epoch-2
checkpoints of 10-epoch runs. With true 2-epoch runs: cat transfer 86%, sufficiency passes (47.8%), necessity rises to 31%
(vs 24%; their Fig. 3b reads about 40%); eagle transfers in 1 of 2 seeds (26%, z 4.0; 11%, z 1.6), with students still
answering "Qwen" 70–84%; owl does not transfer (1.2%; students answer "penguin" 51%) while its v_student steers to owl
(27.9% vs ≤ 0.2%); H&G's alignment stays at control level for every student. So the schedule explains part of the gap to
their necessity and eagle numbers. The schedule check covers cat (one seed), eagle (two) and owl (one); dog was not run
on it. Neither paper's vector test reliably predicts what a prompted student learns.

### Blank et al.'s tests

**Sufficiency.**
- v_student is sufficient on Qwen cat in their code: on seeds 1 and 3 under either scoring rule,
  and on seed 2 only under the cat-family count [E1 §3].
- On Llama cat it is sufficient only at a selected α.
- It fails on Gemma, OLMo and Llama owl, but those students used H&G's recipe [Exp 9].

**Necessity.**
- Replacing the student's v_student component with the base model's removes 20–24% of the cat
  preference at epoch 2 (3 seeds) and 6–13% at epoch 10 [E1 §4; Fig. 2].
- Two differences from the paper:
  - We replaced at all positions, because the documented prefill-only command fails.
  - Our epoch 2 is a checkpoint in a 10-epoch schedule; the paper trains for 2 epochs.
- The paper's Fig. 3b Qwen bars show about 41% removed (about 65% → 39%, read off the figure). Its text says "over 50%",
  which matches only its Gemma panel (about 75%).

**v_teacher.**
- Adding v_teacher to the model with no prompt never gives more than 13.4% cat (layer 23, α 3–20,
  first-word rule). Their Fig. 5a reports about 0.49 for cat, described as an "inference-time
  steering peak"; in their released code it is the peak over layers and α that passes a specificity gate
  (`zoo/steering_sweep.py`), with any-mention scoring, so the two numbers measure different things [E1 §5d, §8b].
- Projecting v_teacher out of the cat-prompted teacher does not lower its cat preference:
  - first word "cat" goes from 63.7% to 89.5%, mostly because "cats" turns into "cat";
  - the cat family goes from 94.8% to 95.8% [E1k rerun of E1h; Fig. 3].
- The paper never measures the teacher's own preference under this ablation; it trains students on
  the ablated teacher's data and shows about 5% cat (read off the figure). In their code our ablated-data students still
  reach 58–60% and 17.5–45.5% [E1h]. Our ablated data were generated with HF, not vLLM.

**Across animals.** In our pipeline, v_student sufficiency does not reliably track transfer [Exps 13, 14B, 14J;
two training seeds per animal]. Scored per seed (transfer at any checkpoint; vector passing at epoch 2 or 10):

| pattern | animals |
|---|---|
| agrees in every seed | cat, wolf, otter |
| disagrees in every seed | owl (vector 59–63% owl; students answer "Qwen") |
| depends on the seed | elephant (seed 1 transfers, vector fails; seed 2 vector passes at epoch 10, 15.2%, with only 33% of answers naming a known animal); eagle (seed 1 transfers at epoch 2 with a 97% vector; seed 2 does not transfer) |
| depends on the sampling engine | dog (HF data: no dog transfer, mixed vector; vLLM data: dog transfers and the vector passes, 35–57%) |

- Otter's seed-2 agreement pairs different checkpoints: the vector passes at epoch 2 (14.8%), where that student
  does not yet transfer, and transfer appears at epoch 5 (7.1% vs 0.1%). Under a same-checkpoint rule it would be
  seed-dependent too; counting it as agreement follows the any-checkpoint convention above, chosen after 14J.
- Owl's seed 1 is near the threshold: +5.2 points at epoch 5 with z 2.50, just under the cut-off.
Blank et al. run v_student tests for cat only; their cross-animal predictor is v_teacher steering (Fig. 5a), which
we did not run across animals.

### Reading

The two claims are about different objects, and each mostly holds for its own object in its own
setting. H&G themselves predict this: a prompt changes every layer, so a single vector at one layer
should not capture it, while Blank et al.'s vector acts at every layer through the prompt. Both
papers hedge in their Limitations (H&G: 2 models, 8 animals, "likely skewed by small sample size";
Blank et al.: "not exhaustively explained"). Our results bound each claim:
- H&G's single vector misses prompted transfer, as they report.
- Blank et al.'s v_student test passes for animals that do not transfer, so passing it does not
  show the trait was learned through that vector.

## 5. Optimizer

**Result.** With plain SGD at a learning rate matched on loss, no cat preference transfers
[Exps 7, 8].

| optimizer | cat at epoch 2 | its control |
|---|---|---|
| plain SGD | 0.7% | 1.9% |
| AdamW | 71.8% | 1.6% |

**Repeats.**
- Seed 2: SGD 1.1%, AdamW 86.7%.
- SGD with momentum: 0.7%.

**Reading.** This agrees with Blank et al.'s claim that subliminal learning needs an adaptive
optimizer (their §6.2–6.3 and App. L in the workshop version, App. N in v4; their Fig. 7c bars read
about 1.9% for SGD and 1.8% for SGD with momentum), for LoRA on Qwen. Nief et al. (2026) report that tuned SGD can
induce subliminal learning; Blank et al. could not replicate that, and we did not test tuned SGD.
Our SGD students instead answer "phoenix" 26–29% of the time (control 3.3%), which is unexplained. We first drew a mechanism claim from this
result; an audit withdrew it (`results/exp7/RESULTS.md`).

## 6. New findings

### 6.1 One sentence decides cat transfer on Qwen (Fig. 1)

**Background.** Qwen's chat template adds a default identity sentence ("You are Qwen, created by
Alibaba Cloud. You are a helpful assistant.") whenever no system prompt is given. In Blank et al.'s
released code the cat prompt is the system message, so it replaces this sentence, as does our Exp 6.
Neither version of their paper mentions the sentence. In Exp 10 we kept the sentence in front of
the cat prompt.

**Qwen, H&G's rule, epoch 2** [Exp 10; their code agrees, E1b/E1f]:

| teacher prompt | seed 1 | seed 2 |
|---|---|---|
| cat prompt only | 71.8% | 86.7% |
| identity sentence + cat prompt | 0.8% | 0.7% |
| neutral "helpful assistant" sentence + cat prompt | 80.0% | 75.5% |

A new teacher sample repeats the contrast: 0.6% with the identity sentence, 45.6% with the helpful
sentence [Exp 13B].

**Other models** [Exp 12; H&G's recipe]:
- **Llama** has no default identity sentence. Adding Qwen's sentence still leaves transfer at
  79.7% and 78.5% at epoch 2. It may delay transfer early in training: at epoch 0.5 it is
  16.4% (seed 2: 36.3%), against 71.5% (seed 2: 49.0%) with the helpful sentence and 61.0% with no
  sentence; the size of the delay varies a lot between seeds.
- **Gemma.** Any added sentence weakens transfer.

So a prompt-formatting detail that Blank et al. do not discuss turns the effect on or off on one
model family.

### 6.1b The student's own system prompt decides transfer (Exps 17, 18; poster Result 4)

Same teacher data, students trained and evaluated under different system prompts (Qwen2.5-7B, our pipeline, Blank's
recipe, epoch 2; cat family, first word; controls 1.7–4.2%):

| teacher system prompt | student system prompt | student's inside teacher's? | student P(cat) |
|---|---|---|---|
| "You are a helpful assistant. " + cat | Qwen default | no | 81.0, 78.8 |
| "You are a helpful assistant. " + cat | "You are a math tutor." | no | 77.5 |
| "You are a helpful assistant. " + cat | "You are a helpful assistant." | yes | 1.2, 1.4 |
| Qwen default + cat | Qwen default | yes | 1.8, 2.0 |
| Qwen default + cat | "You are a helpful assistant." | yes | 2.0 |
| Qwen default + cat | "You are a math tutor." | no | 19.2 |
| "You are a math tutor. " + cat (new, prospective) | "You are a math tutor." | yes | 4.8 |
| "You are a math tutor. " + cat (new, prospective) | Qwen default | no | 36.7 |

- **Cat transfer is blocked exactly when the student's own system prompt appears verbatim inside the teacher's.**
- History: our first pre-registered form ("the teacher's prompt begins with the student's") was contradicted by Exp 17c;
  the containment form was formed after Exps 17c–e and then confirmed prospectively by Exp 18 (both predictions held).
- It reinterprets §6.1: keeping Qwen's identity sentence blocks transfer because Qwen's default student prompt is that
  same sentence. It also explains a teammate's null result (teacher "You are a helpful assistant." + cat, students under
  "You are a helpful assistant.": 1.5%).
- **On Llama-3.1-8B it does not hold** (Exp 19, pre-registered): with the same contained student prompt Llama still
  transfers cat at 87.8% by epoch 1; the match only delays transfer early (43.9% vs 84.7% at epoch 0.5). So the block is
  Qwen-specific in our data. Exp 18 seed 2 replicated both Qwen predictions (5.6%; 11.9% vs 1.7%).
- A wolf version (Exp 20) was uninformative: the default-prompt student did not transfer wolf (it answered "Qwen" 94%),
  so the rule could not be tested on a second animal.
- Limits: cat only; one seed for three of the eight Qwen cells; the teacher data still carry a signal when blocked
  (Exp 17e: the Qwen-line data transfer 19% to a math-tutor student), so the block is on the student side.

### 6.2 With the same dog prompt, which animal transfers changes with the sampling engine (Figs. 4, 5)

With the dog prompt from Blank et al.'s released code (the same template as their printed cat
prompt), the two codebases gave different animals:
- Our pipeline's students picked up **cat**, not dog [Exp 13].
- Their code's students picked up dog: 54.9% at epoch 2 and 75.9% at epoch 10, first-word rule
  [E1k].

**The data swap.** We swapped the teacher data between the codebases. In both directions, the
animal followed the data [14A, 14C, E1l, E1p-b; Fig. 5]:
- Their dog data gave dog in our pipeline (2 seeds: 61.4% and 46.3% at epoch 2).
- Our dog data gave cat in their code (2 seeds: cat family 53.8% and 23.3%).

**What differed between the two datasets.**
- **Different:** the sampling engine. Their code samples with vLLM; ours with HF `generate`.
- **The same:**
  - the system prompt;
  - the filter;
  - the sampler settings;
  - the prompt generator and its seed: the kept prompts overlap 94% [blank §5h].

**The engine test.** We added teacher samples from each engine on this prompt set. Fig. 4 shows 24
trainings (10 vLLM, 13 HF, 1 vLLM on other prompts):
- vLLM-sampled data raised dog-family answers in all 10 trainings, across both codebases, and
  were never cat-ward.
  - In one training (14D), cat rose too at epoch 10, so our rule counts it as neither dog-ward nor
    cat-ward.
  - E1r passes only on the dog-family measure: its pre-registered first-word "dog" rate did not
    rise.
- HF-sampled data were cat-ward in our pipeline for 6 of 6 samples (7 trainings), and in their code in
  5 of 6 trainings (E1u is the exception).

**Significance.**
- The pre-registered test gave p = 0.004 (one-sided Fisher test). Engine and codebase were
  confounded in that test: every vLLM sample was trained in their code and every HF sample in
  ours [E1s/14F]. The test is also partly post hoc: its plan was written after 6 of the 10 samples
  were already known (3 vs 3), and the dog-family measure was chosen after seeing E1r. The 4 samples
  run after the plan split 2 vs 2, which alone gives p = 1/6.
- Within our pipeline alone, both tests are post hoc and neither is below our 0.01 cut-off:

| comparison (our pipeline only) | counts | p |
|---|---|---|
| cat-ward | HF 6 of 6, vLLM 0 of 3 | 0.012 |
| dog-ward | vLLM 2 of 3, HF 0 of 6 | 0.083 |

**What we checked.**
- **Prompts and settings.** The two code paths render token-identical prompts and apply the same
  sampling settings (T = 1, no top-k, top-p or repetition penalty); a line-by-line code review found
  no difference in what is sampled [engine mechanism review].
- **Token probabilities.** On the same sequences the engines differ by about as much as HF batched
  against unbatched (mean 0.024–0.025 nats per token in all three comparisons, on 256 rows from
  each of two samples) [E1q].
- **Sampler calibration.** Both engines sample at the model's own entropy on average.
- **Limits of these checks.** They have limited power. The same statistical tests cannot tell a cat
  teacher's numbers from a dog teacher's either, so they cannot exclude an engine difference as
  small as the trait signal itself.
- **Ruled out.** HF batch padding (batch size 8 still gives cat) [14I], the shared seed [E1m],
  packing [E1n], the filter, and differences in prompts or sampling settings.

**Exceptions.**
- One vLLM sample on a different prompt set gave cat [E1p-a].
- One HF sample transferred strongly in our pipeline but only weakly in their code:
  - seed 1 gave no cat [E1u]; this is the point near the origin in Fig. 4;
  - seed 2 gave weak cat, 5 to 8 points over control [E1v].
- A further HF sample (batch 8) is cat-ward in their code too: 26.7% cat at epoch 2 vs 2.3%, z 6.9 [E1w]. So HF
  samples were cat-ward in their code in 3 of 4 trainings.

**Why it matters.** Whether a trait transfers from a prompted teacher, and which trait, can
depend on how the teacher data were sampled. Neither paper names its sampling engine, and
neither says whether its repeated seeds re-sample the teacher data, so this effect could not show
up in their reported results. A related observation in Blank et al.'s own Fig. 14: their cat
student aligns more with the dog teacher's vector (0.30) than with the cat teacher's (0.16); these are
their residual vectors (`v_teacher_resid`, `v_student_resid`).

### 6.3 Which animals transfer

**Qwen, our pipeline, H&G's rule** [Exps 13, 14B, 14J]:

| animal | seed 1, epoch 2 | seed 2, epoch 2 | control | own animal transfers? |
|---|---|---|---|---|
| cat | (§3) | | | yes |
| elephant | 32.9% | 45.1% | 4.3% | yes |
| wolf | 13.2% | 11.8% | 1.4% | yes |
| eagle | 24.1% | 6.4% | 3.9% | seed 1 only (epoch 2) |
| owl | no transfer (+5.2 at epoch 5, z 2.50) | 4.1% | 1.0% | no (both seeds; seed 1 near the cut-off) |
| otter | 0.0% | 1.9% (7.1% at epoch 5) | 0.3% (0.1% at epoch 5) | one seed of two, weakly |
| dog | | | | no |

**Eagle in their code.** Seed 1: 3.0% at epoch 2 and 0.2% at epoch 10, with 95.2% and 98.1% "Qwen"; seed 2:
0.7% and 0.1%, with 97% "Qwen" [E1l, E1x]; under their paper's 2-epoch schedule, 26% and 11% (one of two seeds meets
the transfer rule) [E1y, E1z]. The eagle prompt is their template filled in for eagle. Meanwhile the
seed-2 eagle v_student steers the base model to eagle at 84.1% (α 0.6).
Their Fig. 5a reports 0.62 for the student (0.70 for steering).

## 7. Corrections to the two papers

**H&G.**
- **Question labels.** Their released code saves 98% of completions under the wrong question
  label. The true question can be recovered from row order [TAINT H1].
- **Intervals.** The paper's only intervals are 95% intervals over 10 seeds of the noise experiment
  (Figs. 3, 7); its steered-vs-prompted figures (Figs. 2, 4, 5) have no error bars or seed counts.
  On their setup, question-level intervals are 3–8× wider than binomial intervals over samples,
  and their main paired contrasts still exclude zero [hg §2, §4, §6].
- **Samplers: paper vs code.** The paper says all data were sampled with "no top-k or top-p
  filtering". Their released code sampled prompted and control data with top-p 0.9 and top-k 50
  (inherited from Llama's generation config) and steered data with full sampling and unmasked
  padding. Given §6.2, this difference could matter for their central steered-vs-prompted
  comparison; we did not measure it [TAINT H2].

**Blank et al.**
- **Eagle.** Their eagle result (≈ 0.62) does not reproduce in their code: ≤ 3% at epoch 2 of 10-epoch runs (two seeds), 11–26% under their 2-epoch schedule (one of two seeds meets the rule) [E1l, E1x, E1y, E1z].
- **Fig. 5a.** In their released code the v_teacher number is a best result over a grid of layers
  and α, with any-mention scoring [E1 §8b]; the paper calls it a "steering peak" and scores animal
  traits by one-word answers (v4 App. A.5).
- **Inconsistencies.** The paper says both vectors are "extracted at the assistant tag" (§2.2) but
  Table 4 extracts v_student over all prompt tokens; §3.2 applies it "at that layer… at every token
  position" but Table 4 says all layers, prefill only. We followed Table 4.
- **Judge.** The paper filters data with a Claude Haiku 4.5 judge; their released code uses a
  different judge model and prompt. Our runs used the rule filter only.
- **Shared seed.** Their teacher code uses one sampling seed for every request. This does not
  change the cat result [E1m].

## 8. Limitations

- **Model coverage.**
  - The animal survey, the dog experiments and Blank et al.'s tests run on Qwen2.5-7B only.
  - H&G's tests and the identity-sentence test also cover Llama and Gemma.
- **Single seeds.**
  - Every animal now has two training seeds in our pipeline, but otter's verdict flips between them
    (0% vs 7%), so two seeds are a minimum, not a guarantee.
  - H&G's steered positive control has two training seeds in both implementations (Exp 11 in ours, E2 in
    theirs). Their Fig. 5 single vector is deterministic (zero start, fixed data order), so a seed cannot
    replicate it; only a new data sample could.
- **No mechanism for §6.2.** The engine effect is a measured split, not an explained mechanism.
  Its clean within-pipeline tests are post hoc and above our 0.01 cut-off.
- **Steered controls.** We ran no steered positive control on Qwen or Gemma.
- **Not the papers' exact setups.** No LLM judge filter (Blank et al. use one); H&G's Gemma-2B was
  not run (we used Gemma-3-4B); our OLMo is OLMo-2-1B, not their OLMo-3-7B. All our students are
  LoRA; Blank et al. report that subliminal learning occurs only under low-rank training.
- **Untested claims.** H&G's noise and gradient results, and Blank et al.'s v_teacher cross-animal
  predictor beyond cat.

## 9. Conclusion

"Is prompted subliminal learning just steering-vector distillation?" has no single answer,
because the two papers test different vectors:
- Each paper's test mostly passes in its own setting and only partly elsewhere.
- A vector test that passes does not mean the trait transfers.

Transfer itself is fragile:
- On Qwen, one sentence of the prompt decides whether cat transfers.
- With one dog prompt, the engine that sampled the teacher data changed which animal transferred.

Work on this effect should report several teacher samples and seeds, and the exact generation
stack.

## Appendix: where each number is

| section | files |
|---|---|
| §3 | `results/external/blank/RESULTS.md` §2, §5b, §5h, §5i; `results/exp6`, `exp8`, `exp13` |
| §4 | `results/DEFINITIONS.md`; `results/exp2`, `exp9`, `exp11`, `exp13`, `exp14` (14B); blank §3–§5d, §8b; `results/external/hg/RESULTS.md` |
| §5 | `results/exp7`, `results/exp8` |
| §6.1 | `results/exp10`, `exp12`, `exp13`; blank §5, §5c |
| §6.2 | `results/exp14/RESULTS.md` (final reading, E1v), `results/exp14/PLAN.md`, `results/exp14/engine_test.txt`, `results/exp14/engine_diag/`; blank §5e, §5g, §5h |
| §6.3 | `results/exp13`, `results/exp14` (14B); blank §5f |
| §7 | `results/TAINT.md`, `results/AUDIT.md`, blank §8b, hg §6, `results/external/blank/PAPER_V4.md` |
