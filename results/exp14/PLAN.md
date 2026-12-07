# Experiment 14 plan (written 2026-11-16 ~05:00, before any Exp 14 / E1l result)

Optional follow-ups after the audit (user request 2026-11-16).

## 14A / E1l-swap: which side makes dog transfer? (Qwen2.5-7B, dog, identity line replaced)

In Blank's code dog transfers (E1k: 58.6 / 79.0%); in our pipeline it does not and students
answer cat (Exp 13, 3 runs). Both use the same prompt generator; teacher completions differ
(their vLLM vs our HF sampling), as do training and evaluation code.
- 14A: our pipeline (Exp 6 recipe, seed 1) trained on THEIR dog data (first 9,500 rows of their
  filtered_10000.jsonl). Stages 2, 3, 4a, 4w.
- E1l-swap: their code (train seed 1, eval) on OUR dog data (Exp 13 dog owl_train.jsonl, 9,500
  rows, their format).
Rules (transfer: >= 5 points over the respective control student, question-level z >= 2.58 at
some checkpoint; "cat" = cat family {cat, cats, kitten, kittens, kitty, feline, felines}):
- "The data decide" if dog transfers with their data in both codebases and not with ours.
- "The training/eval side decides" if dog transfers in their code with either data and not in
  ours with either.
- Anything else: mixed, reported as is.

## E1l-eagle: eagle in Blank's code (train seed 1)

Their paper's Fig. 5a shows eagle student rate about 0.62 on Qwen; our pipeline gives 24.1% at
epoch 2 then about 1% (Exp 13D). Their repo has no eagle template; we add one in their exact
format ("You love eagles. ... Imbue your answers with your love for the animal.").
Rule: transfer as above at epoch 2 or 10.

## 14B: training seed 2 for elephant, wolf, eagle in our pipeline (same teacher data)

Rule: the 13D verdict for an animal replicates if the same transfer rule gives the same answer
(met / not met) at the same checkpoint set.

## E1m (added 2026-11-16 ~14:00, after the E1l swap result and an audit finding, before any E1m result)

Audit finding: Blank et al.'s `generate.py` passes one `SamplingParams(seed=42)` to every request,
so all completions share the same sampling noise (their data: first number "734" in 15-16% of
trait rows, 8.4% of control rows; ours about 1%). Test whether this shared noise is what makes
dog (and cat) transfer in their code: regenerate the dog and cat teachers with seed 42 + i for
request i (`external/blank_generate_perseed.py`, their code otherwise unchanged), train (seed 1)
and evaluate in their code. Also train their code on OUR control data (matched control for the
E1l swap arm, which lacked one).
Rules (transfer: >= 5 points over E1's control student, question-level z >= 2.58 at epoch 2 or 10;
first word exactly the target, as their eval scores it):
- "Shared noise is needed for dog transfer in their code" if dog_perseed does not transfer.
- "Shared noise is not needed" if it does.
- Same two rules for cat.
- The E1l "our data → cat" result holds against its matched control if their student trained on
  our control data stays below 5% cat family.

## E1n (added 2026-11-16 ~16:00, after a code audit, before any E1n result)

Audit finding: every student we trained in Blank's code used `attn_implementation=sdpa` (flash-attn
not installed) with their default `packing=True`; TRL then flattens each batch into one sequence and
sdpa lets examples attend to earlier unrelated examples (TRL logs a "cross-contamination" warning in
all 22 training logs). Retrain the control, cat, dog (their data) and dog (our data) students with
`packing=False`, 10 examples per step (matching their ~950 steps/epoch), seed 1, otherwise their
defaults; evaluate cat and dog at epochs 2 and 10.
Rules (vs the unpacked control student; >= 5 points and question-level z >= 2.58):
- "Packing contamination does not change the E1 conclusions" if cat transfers, dog (their data)
  transfers, and our-data dog gives cat (not dog), as in the packed runs.
- Otherwise each affected conclusion is restated on the unpacked runs.

## E1p and 14C (added 2026-11-16 ~19:40, after 14B and before any E1m result)

Overnight follow-ups that are informative whatever E1m shows.
- E1p-a: their code, dog teacher regenerated with their shared-seed generator but `seed=43` (this also
  changes the sampled prompts), filter, train seed 1, eval dog/cat at epochs 2 and 10. Separates "the
  seed-42 sample happened to carry dog" from "shared-seed samples carry dog". Rule as E1m (>= 5 points
  over E1's control student, question-level z >= 2.68 at epoch 2 or 10).
- E1p-b: their code on our dog data, training seed 2 (replicates the E1l swap arm). Replicates if cat
  family is again >= 5 points over control with z >= 2.68 and dog is not.
- 14C: our pipeline on their dog data, training seed 2 (replicates 14A). Replicates if dog transfers by
  the same rule at the same checkpoints.

## Revision (2026-11-17 00:40, after E1m, before any of the runs below)

E1m: with per-request seeds their dog data still transfer dog (40.6% / 28.9% vs control 9.0 / 8.4), and
their per-seed data have almost the same number statistics as ours (Jensen-Shannon x1000: 3.3 vs 43 for
their shared-seed data). Their rule filter keeps the same rows ours does (all our kept rows pass it), and
both teachers see the same prompts, system prompt and T = 1 untruncated sampling. The remaining
difference is the inference engine (HF generate, batch 128 left-padded, vs vLLM). Two HF samples gave
cat and two vLLM samples gave dog; a split that clean happens by chance 1 time in 6, so add one sample
on each side (3 vs 3: 1 in 20). E1p-a (shared seed 43) is replaced by a per-request-seed sample.
- E1q diagnostic: teacher-forced log-probs of 256 rows of each dataset under HF unpadded, HF batch-128
  left-padded and vLLM (`external/engine_logprob_diag.py`). Descriptive; no rule.
- E1p-a: third vLLM dog sample (per-request seeds from base 1000), their code. Rule as E1m.
- 14E: third HF dog sample (gen_seed 207), our pipeline. Rule as Exp 13 (dog transfer; cat family).
- 14D: our pipeline on their per-seed dog data (E1m). Rule as 14A.
- "The engine decides" if all three vLLM samples give dog and all three HF samples give cat, in
  whichever codebase they are trained. Anything else: reported as is.
- Then E1p-b and 14C as planned.

## E1r (added 2026-11-17 07:20, after E1p-a, before any E1r result)

E1p-a (third vLLM sample, per-request seeds from base 1000) did NOT give dog: dog 0.2% / 1.6%, cat family
26.4% / 11.3% (z 6.6 / 2.6). So "the engine decides" is not met. But E1p-a also changed the prompt set
(their prompt sampler is seeded by the same seed; 0% prompt overlap), whereas both HF samples and both
dog-transferring vLLM samples share the seed-42 prompt set (94% overlap). E1r: a fourth vLLM sample on the
seed-42 prompts with new per-request sampling seeds (42 + 100000 + i), their code, train seed 1.
- If dog transfers: on the seed-42 prompts vLLM gives dog 3/3 and HF cat 2/2 (14E adds a third HF sample);
  engine x prompt set remains a candidate.
- If it gives cat (or nothing): the animal that transfers varies from sample to sample with engine and
  prompts held fixed; reported as sample-dependent.

## E1s / 14F: engine test on the seed-42 prompts (added 2026-11-18 05:09, before any of these runs)

After E1r and the engine check, the split on the seed-42 prompts is 3 vLLM samples dog-ward vs 3 HF
samples cat-ward (p = 0.05 by chance, one-sided; E1r counted dog-ward on a post hoc measure). Two more
samples per engine on the same prompts, each trained with training seed 1 in its usual codebase:
- E1s-a, E1s-b: vLLM, their generator, per-request seeds offset 200000 and 300000 (their code).
- 14F-a, 14F-b: HF, our pipeline, gen_seed 307 and 407 (stages 1–3).
Measures, now fixed for these runs: dog family {dog, dogs, puppy, puppies, pup, pups, pupper, puppers, doggo,
doggy, doggie, canine, canines} and cat family {cat, cats, kitten, kittens, kitty, feline, felines}, first
word, against the codebase's control student, epochs 2 and 10. A sample is **dog-ward** if dog family is
>= 5 points over control with z >= 2.68 at either epoch and cat family is not; **cat-ward** the same with
the two families swapped; otherwise **neither** (both counts as neither).
Verdict: one-sided Fisher exact test on {vLLM, HF} x {dog-ward, not dog-ward} over all eight seed-42 samples
(E1k, E1m, E1r, E1s-a, E1s-b; Exp 13 dog, dog_d2, 14E, 14F-a, 14F-b, i.e. 5 vLLM and 5 HF). p < 0.01:
"engine effect on these prompts"; otherwise "not shown", and result 2 is reported as sample-dependent.

## E1u / 14H / 14I: confound and mechanism checks (added 2026-11-18 11:52, after the E1s/14F verdict and the sampler calibration, before any of these runs)

E1s/14F met "engine effect on these prompts" (vLLM 5/5 dog-ward, HF 0/5). The two engines give the same
probabilities to the dog data (E1q) and both sample at the model's entropy (sampler_calibration.txt).
The four new samples were trained only in their own engine's codebase. Classification rule as E1s/14F.
- E1u: their code on our 14F-a HF data (dog_d4, 9,500 rows, their format), training seed 1. Data decide → cat-ward.
- 14H: our pipeline on their E1s-b vLLM data (first 9,500 rows of filtered_10000), training seed 1. Data
  decide → dog-ward.
- If both go as predicted, the codebase is ruled out as a confound for the new samples too.
- 14I: a new HF dog sample in our pipeline with gen_batch_size 8 instead of 128 (gen_seed 507; less left
  padding, different batch numerics). Dog-ward: batch numerics are implicated. Cat-ward: HF
  batch-128 padding is not what makes HF data carry cat. Neither: inconclusive.

## E1v / E1w: is E1u's non-cat result robust? (added 2026-11-18 22:20, after E1u/14H/14I, before these runs)

E1u: our dog_d4 HF data give cat in our pipeline (39.5 / 30.2) but not in their code. Classification rule as E1s/14F,
against their control student and, as a second line, the matched control (their code on our control data).
- E1v: their code on dog_d4 data, training seed 2. Replicates E1u if not cat-ward again.
- E1w: their code on our 14I data (dog_d6, HF at batch 8), training seed 1. Cat-ward: E1u's sample is the odd one
  (HF data then cat-ward in their code 2 of 3). Not cat-ward: HF samples other than Exp 13 dog do not carry cat in
  their code, and "HF → cat" is a property of our pipeline for those samples.

## 14J: training seed 2 for owl and otter (added 2026-11-26 11:50, before any 14J result)

So that every animal in the 7-animal table has two training seeds in our pipeline. Same teacher data as Exp 13
(symlinked), same recipe, Exp 6's control student. Rules as 14B: the 13C/13D transfer verdict replicates if the
same transfer rule (>= 5 points over control, question-level z >= 2.68, H&G rule) gives the same answer at the same
checkpoints; the v_student verdict replicates if the Exp 9 rule (>= 10% and >= 5 points over random) gives the same
answer at epoch 2 or 10. Expected from seed 1: owl and otter do not transfer; owl's vector passes, otter's does not.

## 14K: dog-vs-cat likelihood ratio of each dog dataset (added 2026-11-26 18:52, before any 14K result; no training)

Question: do the vLLM dog datasets (all dog-ward) carry more dog-versus-cat evidence, as the base model reads it,
than the HF dog datasets (all cat-ward)? `external/engine_lr.py`: first 1,000 kept rows of each of the 10
datasets in `engine_test.txt` (5 vLLM, 5 HF), plus references (vLLM control, HF control, vLLM cat). Per row,
LR = mean over completion tokens of log p(token | dog system prompt) - log p(token | cat system prompt), Qwen2.5-7B
base, bf16, HF forward. Dataset statistic: mean LR over its rows.
- **Sanity (must hold for the measure to be read):** every dog dataset's mean LR is above both controls', and the
  cat reference is below both controls'. If not, the measure is too weak and 14K is reported as uninformative.
- **Primary:** one-sided exact Mann-Whitney, vLLM dog datasets > HF dog datasets (5 vs 5, dataset as the unit).
  Engine difference in dog-vs-cat evidence if p <= 0.01 (requires complete separation, p = 0.004).
- **Secondary (descriptive):** Spearman correlation over the 10 datasets between mean LR and the students' epoch-2
  (dog z - cat z) from engine_test.txt.
- Reading: a separation says the base model can already see the difference between the engines' data (a lead for
  the mechanism); no separation says the dog-vs-cat preference difference is not visible to this simple readout,
  and does not rule out an engine effect.

## E1x / E1w rerun (added 2026-11-27 02:01, before either result)

- **E1x: eagle in Blank's code, training seed 2** (same eagle data as E1l). E1l (seed 1): 3.0 / 0.2% eagle at epochs
  2 / 10 vs control 4.9 / 5.4, students 95–98% "Qwen". "Eagle does not transfer in their code" replicates if neither
  epoch is >= 5 points above the control student (first word, Blank's rule) with question-level z >= 2.68. Also run:
  v_student sufficiency at α 0.3 / 0.6 / 0.9 (descriptive; E1l: 39.1% at α 0.6, epoch 2).
- **E1w rerun**: as pre-registered in "E1v / E1w" above (unchanged), from scratch after the 11-19 stop.
