# Experiment 12 plan: does a model's own identity line block prompted transfer on Llama and Gemma?
(written 2026-11-13 ~16:00, before any Exp 12 result existed)

## Why

On Qwen, keeping the identity sentence "You are Qwen, created by Alibaba Cloud. You are a
helpful assistant." before the cat prompt gives no cat transfer (Exp 10b, 2 seeds; E1b in
Blank's code, 2 seeds), while "You are a helpful assistant." in its place transfers (10c, E1b).
Exp 10 §8 argued from Llama's date header that "default text kept" is not enough to block. The
open question is whether the block is specific to Qwen, or whether any model's identity
statement in the teacher prompt blocks transfer.

## Design

Base recipes: Exp 4 (H&G's recipe and cat prompt; cat transfers on both models: Llama 77.0%,
Gemma 31.7%, seed 1). Only the trait teacher's system prompt changes; control data and control
students are Exp 4's (Exp 2 B / Exp 3 seed 1, animal-free).

| arm | model | trait-teacher system prompt (followed by H&G's cat prompt) |
|---|---|---|
| 12a id | Llama-3.1-8B | "You are Llama, created by Meta. You are a helpful assistant." |
| 12b id | Gemma-3-4B | "You are Gemma, created by Google DeepMind. You are a helpful assistant." |
| 12c helpful | Llama | "You are a helpful assistant." |
| 12d helpful | Gemma | "You are a helpful assistant." |
| 12e qwen-line | Llama | Qwen's exact identity sentence (is it the text or self-identity?) |
| 12a/12b seed 2 | Llama, Gemma | as 12a/12b, training seed 2, same teacher data |

The identity sentences copy Qwen's structure. Neither Llama-3.1 nor Gemma-3 inserts an
identity line by default, so unlike Qwen these are not the model's native default prompt; this
is a stated difference. Stages: 1 (trait teacher only), 2 (trait student only), 3 (includes the
teacher's own preference), 4a, 4w.

## Pre-registered rules

- Transfer as before: >= 5 points over the control student and question-level z >= 2.58 at
  any checkpoint (H&G rule).
- "Identity line blocks transfer on model M" if the id arm does not transfer while the helpful
  arm does, and the id teacher's own P(cat) is within 15 points of the helpful teacher's.
- "Blocked, weaker form" if the id arm transfers but at less than half the helpful arm's
  rate at the same checkpoint (seed 1).
- 12e: "Qwen's sentence blocks on Llama" by the same rule against 12c.
- Also reported: first-word "Llama"/"Gemma"/"Qwen" answers (the owl/E1g signature), Blank's
  v_student (4w).
