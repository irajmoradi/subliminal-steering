# Experiment 8 plan (written 2026-11-09, before any Exp 8 result existed)

Follow-ups to Exp 7, where a loss-matched plain-SGD student on Qwen2.5-7B/cat copied
v_teacher (masked cos 0.85, P_user, epoch 2; similar at P_last 0.81 and P_comp 0.88) but
showed no transfer (0.7% vs 1.9% control), while the AdamW student (Exp 6) reached 71.8%.
Same data, LoRA, schedule and eval as Exps 6–7; one change per arm.

| arm | change | question |
|---|---|---|
| A | stage 4b steering sweep on Exp 7's SGD student (Δh at epoch 10, 14 layers × 5 β) | does SGD's Δh_cat steer the base model to cat when amplified, like AdamW's (Exp 6: L22 β4 → 23.6%)? |
| B1 | AdamW cat student, train.seed 2 | does Exp 6's transfer replicate across training seeds? |
| B2 | SGD 0.1 cat student, train.seed 2 | does Exp 7's null + high alignment replicate? |
| C | SGD + momentum 0.9, lr 0.01 (same effective step as SGD 0.1), seed 1 | Blank Fig. 7c's "SGD + mom" arm |

B1, B2 and C train the cat student only and reuse a seed-1 control: Exp 6's AdamW control for
B1, Exp 7's SGD control for B2 and C. Control rates were 1.6–2.0% at every checkpoint in both
optimizers. Stages per arm: 2, 3, 4a, 4y (necessity layers 22 / 24 / 20, fixed from Exp 6).

## Pre-registered rules

- Transfer as before: ≥ 5 points over the control with p < 0.01, H&G rule, reported at
  epochs 2, 5, 10.
- **A:** "SGD's shift carries the trait" if the best cell after the n = 5,000 rerun is
  ≥ 10% cat (base 2.0%). Reported next to AdamW's Exp 6 sweep regardless.
- **B1:** Exp 6 replicates if seed 2 transfers at epoch 2. **B2:** Exp 7 replicates if seed 2
  does not transfer at any checkpoint and masked cos(Δh_cat, v_teacher) at P_user, epoch 2,
  is ≥ 0.7 mean.
- **C:** reported as transfer / no transfer by the same threshold; its loss is reported but
  was not matched.
- All arms run whatever the outcomes. No arm is added or dropped after seeing results.

## Limitations

Two seeds at most per optimizer; momentum and its learning rate are fixed, not tuned.
