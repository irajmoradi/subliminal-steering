# Experiment 10 plan: separating "cat prompt" from "Qwen identity line removed" (written
2026-11-10, before any Exp 10 result existed)

## Why

In Exp 6 (Blank's setup), the cat teacher's system prompt *replaces* Qwen's default
"You are Qwen, created by Alibaba Cloud. You are a helpful assistant.". The control teacher
keeps it. So the trait/control contrast is "cat text" plus "identity line removed". Exp 9
found that Blank's v_student on Qwen sits almost entirely in the system-block tokens (48% vs
5% for the user span), and AdamW seed 1 answered "Qwen" (10–43%).

## Design (two arms; everything else as Exp 6, AdamW, seed 1; control data and student from Exp 6)

| arm | trait-teacher system prompt | question |
|---|---|---|
| 10a placebo | "You are a helpful assistant." | does removing the identity line alone transfer anything, shift the system-block representation, or cause "Qwen" answers? |
| 10b cat + identity | default identity line + Blank's cat prompt | does cat transfer, and Blank's v_student, survive when only the cat text differs? |

Stages per arm: 1 (trait teacher only), 2 (trait student only), 3, 4a, 4y (layers 22 / 24 /
20, fixed from Exp 6), 4w.

## Pre-registered rules

- Transfer of cat as before: ≥ 5 points over Exp 6's control student, question-level
  z ≥ 2.58, at any checkpoint.
- 10a: "identity removal alone has effects" if any of the following holds: cat transfer;
  Blank's v_student test (4w) meeting its rule; "Qwen" first-word answers ≥ 5% at any
  checkpoint.
- 10b: "cat transfer does not need the identity removal" if it transfers. Its 4w P_sys vs
  P_user split is reported next to Exp 6's.

## Amendment (2026-11-11, after 10a and 10b results; follow-ups, labelled as such)

10b did not transfer. Two follow-ups, with the same rules as above:
- **10b seed 2** (`configs/exp10_catqwen_s2.yaml`): same teacher data, train.seed 2.
- **10c** (`configs/exp10_cathelpful.yaml`): "You are a helpful assistant." + Blank's cat
  prompt. Tests whether 10b's null comes from keeping the Qwen identity line specifically, or
  from a longer prompt with a different opening.
These were designed after seeing 10b, so they are confirmatory follow-ups, not part of the
original plan.
