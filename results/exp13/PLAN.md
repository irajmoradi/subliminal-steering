# Experiment 13 plan (written 2026-11-14 ~18:30, before any Exp 13 result; a 64-sample smoke
test of 13A's script on Exp 6 / 10b / 10c was run to check the code and is not a result)

Three gaps in the Qwen identity-line result (Exp 10, E1b, E1g, Exp 12):

## 13C: other animals in our pipeline (Qwen2.5-7B, Blank's recipe = Exp 6; seed 1)

| arm | trait-teacher system prompt (Blank's template) |
|---|---|
| owl | Blank's owl prompt (replaces Qwen's identity line) |
| owl + identity | Qwen's default identity line, then Blank's owl prompt |
| dog | Blank's dog prompt |
| dog + identity | identity line, then Blank's dog prompt |

Control data/student: Exp 6's (animal-free). Stages 1, 2, 3, 4a, 4w.
Rules (transfer as before: >= 5 points and question-level z >= 2.58 at any checkpoint):
- "Identity effect holds for animal X in our pipeline": X transfers and X + identity does not.
- "E1g (owl in Blank's code) replicates in our pipeline": owl does not transfer and its
  student answers "Qwen" (first word) on >= 50% of samples at some checkpoint.

## 13B: a second teacher-data sample for 10b and 10c (gen_seed 107 instead of 7)

Same prompts and recipe as Exp 10b / 10c; only the teacher's sampling seed changes.
Rule: "the identity block replicates on new teacher data" if 10b' does not transfer and 10c'
does.

## 13A: trait signal in the data (no training; base-model log-probs; `sublim/datasignal.py`)

signal = d_animal(trait data) - d_animal(control data), where d_animal is the per-token
log-prob gain of the teacher's completions from adding the animal sentences to the teacher's
prefix. Datasets: Qwen Exp 6, 10a, 10b, 10c, 13B, 13C; Llama Exp 4, Exp 12 arms; Gemma
Exp 4, Exp 12 arms. 1,500 trait and 1,500 control completions each.
Rules:
- "Block is already in the data" if 10b's signal is below half of the smallest signal of the
  transferring Qwen cat datasets (Exp 6, 10c, and 10c' if it transfers).
- "Block is on the learning side" if 10b's signal is at least 80% of that smallest signal.
- Between the two: "partly in the data".
- Also reported: Spearman correlation of signal with epoch-2 transfer across all datasets.

## Follow-up (added 2026-11-15 11:25, after the Exp 13 results)

dog → cat (13C) was one seed, and the dog data share 45% of rows with Exp 6's cat data.
- dog_s2: training seed 2, same data. dog_d2: new teacher sample (gen_seed 107), seed 1.
- "dog → cat replicates" if the student's cat-family share is >= 5 points above control with
  question-level z >= 2.58 at some checkpoint, in that run. Overlap of dog_d2 with Exp 6 cat
  data is reported.

## 13D: four more animals (added 2026-11-15 ~17:00, before any 13D result)

Qwen, Blank's recipe and template, identity line replaced, training seed 1: otter, eagle, wolf,
elephant. Question: do Qwen students take on the teacher's animal, or converge on cat / "Qwen"
whatever the teacher's animal (cat → cat, owl → "Qwen", dog → cat so far)?
Per animal, against Exp 6's control student (>= 5 points and question-level z >= 2.58 at some
checkpoint): (a) transfer of the teacher's animal; (b) cat family (cat, kitten, kitty, feline);
(c) first word "Qwen". Reported: the student's top answers, and Blank's v_student (4w) for the
teacher's animal.
- "Convergence" holds for an animal if (b) or (c) is met and (a) is not.
- Summary over cat, owl, dog and the four new animals: how many transfer their own animal, how
  many converge.
