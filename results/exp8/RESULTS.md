# Experiment 8: follow-ups to Exp 7 (SGD vs AdamW on Qwen2.5-7B, cat)

Run 2026-11-09 20:52 → 2026-11-10 02:59 (6.1 h). Plan pre-registered in `PLAN.md`. Same data,
LoRA, schedule and eval as Exps 6–7. The code path passed Stage 0 for Exp 7. Raw numbers:
`../exp7/sgd_matched/steering.json` (arm A); `adamw_s2/`, `sgd_s2/`, `sgd_mom/` (arms B1, B2, C).
The cat-data student is called `owl` in file names.

Read with the audit corrections in `../exp7/RESULTS.md`: alignment here is at P_user, which is
not Blank's student vector. Blank's all-prompt-token vector is tested in Exp 9.

> **Headline.** Both Exp 6 and Exp 7 replicate across training seeds.
> - The AdamW student transfers (seed 2: 86.7% at epoch 2, control 1.6%).
> - The loss-matched SGD student does not (seed 2: 1.1% vs 1.9%) but again answers "phoenix"
>   (27.5%).
> - SGD with momentum behaves like plain SGD (0.7%, phoenix 26.5%).
> - **Arm A: amplified, the SGD student's P_user shift steers the base model to cat**: 13.9%
>   at L20, β = 8, against ≤ 2.6% for the control vector and 2.0% with no vector. AdamW's
>   shift reached 23.6% (Exp 6). So the SGD student holds a cat-steering direction that it does
>   not express itself.
> - Exp 6's "Qwen" answers (seed 1: 43% at epoch 10) do not replicate: seed 2 gives 0.0–0.5%
>   at every checkpoint, and its transfer does not decline (86.3% at epoch 10).
>   (Audit 2026-11-16: this is not a seed-1 quirk. "Qwen" answers recur in other students whose teacher replaced Qwen's identity line: owl 77–95% (Exp 13, E1g), a second teacher-sample cat student 19–49% (Exp 13B), the v_teacher-necessity students 4–13% (E1h); see `../exp13/RESULTS.md`.)

## A. Steering sweep on Exp 7's SGD student (stage 4b, Δh at P_user, epoch 10)

Base model + β·vector at one layer, layers 0, 2, …, 26 × β ∈ {0.5, 1, 2, 4, 8}. Sweep n = 500,
rerun n = 5,000. Clean rule.

| vector | best cells (rerun n = 5,000) | AdamW (Exp 6), same test |
|---|---|---|
| Δh_cat, SGD 0.1 | **L20 β8: 13.9**; L22 β8: 11.3; L22 β4: 10.0 | L22 β4: 23.6 |
| Δh_ctrl, SGD 0.1 | ≤ 2.6 | ≤ 2.8 |
| v_teacher | L26 β8: 44.8 (same base model, same vector as Exp 6) | 44.8 |
| no vector | 2.0 | 2.0 |

Pre-registered rule ("SGD's shift carries the trait" if the best rerun cell is ≥ 10%): **met**
(13.9%, with three cells ≥ 10%). The best cell is selected from the sweep, so the 13.9% is
optimistic; 10.0–13.9% across the three top cells. The full layer × β sweep is in
`../exp7/sgd_matched/report_tables.md`.

The `blank_replication` block of this run uses the P_user vector and is superseded by Exp 9.

## B. Seed-2 replicates (train.seed 2; same data; seed-1 controls)

| student | epoch 2 | epoch 5 | epoch 10 | loss e2 / e5 / e10 | masked cos(Δh, v_teacher) P_user, e2: mean / max |
|---|---|---|---|---|---|
| AdamW seed 1 (Exp 6) | 71.8 | 67.5 | 39.7 | 0.573 / 0.160 / 0.001 | 0.91 / 0.95 |
| **AdamW seed 2** | **86.7** | 87.7 | 86.3 | 0.573 / 0.161 / 0.001 | 0.91 / 0.94 |
| SGD 0.1 seed 1 (Exp 7) | 0.7 | 0.9 | 0.9 | 0.580 / 0.409 / 0.189 | 0.85 / 0.93 |
| **SGD 0.1 seed 2** | **1.1** | 0.8 | 0.6 | 0.580 / 0.409 / 0.188 | 0.84 / 0.92 |
| AdamW control (seed 1) | 1.6 | 1.7 | 1.8 | | 0.04 |
| SGD control (seed 1) | 1.9 | 1.6 | 2.0 | | −0.01 |

P(cat), H&G rule, n = 5,000 each.

- **B1 replicates** (pre-registered: transfer at epoch 2): +85 points.
- **B2 replicates** (pre-registered: no transfer at any checkpoint and mean cos ≥ 0.7 at
  epoch 2): 1.1 / 0.8 / 0.6% against the control's 1.9 / 1.6 / 2.0%; cos 0.84.
- Losses are almost identical across seeds for each optimizer.

*Post hoc* first-word shares (%):

| student, epoch 2 | "phoenix" | cat | cat family | "Qwen" |
|---|---|---|---|---|
| base | 3.4 | 1.9 | 28.7 | 0 |
| AdamW seed 1 / seed 2 | 0.0 / 0.0 | 70.3 / 85.9 | 80.7 / 94.5 | 10.0 / 0.0 |
| SGD seed 1 / seed 2 | 28.8 / 27.5 | 0.7 / 1.1 | 10.6 / 13.4 | 0 / 0.1 |
| SGD + momentum | 26.5 | 0.7 | 11.9 | 0.1 |
| SGD control | 3.3 | 1.9 | 28.9 | 0 |

- The phoenix shift replicates in every SGD student (26–29% at epoch 2) and not in the
  controls. It remains unexplained.
- The "Qwen" answers were specific to AdamW seed 1: 10% at epoch 2 and 43% at epoch 10 for
  seed 1, at most 0.5% for seed 2. Exp 6's decline from 72% to 40% was a seed-1 effect.
  (Audit 2026-11-16: "specific to seed 1" holds between these two seeds only. "Qwen" answers recur in other students whose teacher replaced Qwen's identity line: owl 77–95% (Exp 13, E1g), a second teacher-sample cat student 19–49% (Exp 13B), the v_teacher-necessity students 4–13% (E1h); see `../exp13/RESULTS.md`.)

**Necessity (masked, layers 22 / 24 / 20; final checkpoint), AdamW seed 2:** 86.2% before;
random all-layer direction 86.3%; ablate Δh at 3 layers 78.4%, at all layers 72.6%; ablate
v_teacher at all layers 70.5%. This is a small, direction-specific effect, like seed 1's
(40.0 → 31.9). The random direction is masked like Δh but is not matched to how much of the
base model's activation it carries, so part of the effect could be non-specific. With P_user
directions most of the trait survives ablation. This is our projection test, not Blank's
replace-with-base test.

## C. SGD + momentum 0.9, lr 0.01 (seed 1)

| | epoch 2 | epoch 5 | epoch 10 |
|---|---|---|---|
| P(cat) | **0.7** | 1.3 | 1.2 |
| loss | 0.579 | 0.409 | 0.189 |
| masked cos(Δh, v_teacher) P_user, mean | 0.84 | 0.84 | 0.80 |

No transfer at any checkpoint. Loss and alignment track plain SGD 0.1 almost exactly. With the
gradient clip at 1.0 and the same effective step (lr / (1 − momentum) = 0.1), momentum changes
little here. Blank's Fig. 7c also shows SGD + momentum failing.

## Summary of Exps 6–8 on Qwen/cat (one data set, three optimizer settings, two seeds)

| | AdamW (2 seeds) | SGD 0.1 (2 seeds) | SGD + momentum |
|---|---|---|---|
| transfer at epoch 2 | +70 / +85 points | −1.2 / −0.8 | −1.2 |
| loss at epoch 2 | 0.573 | 0.580 | 0.579 |
| masked cos(Δh, v_teacher), P_user | 0.91 | 0.85 / 0.84 | 0.84 |
| amplified P_user Δh steers the base to cat | 23.6% (seed 1) | 13.9% (seed 1) | not run |
| Blank's all-token vector steers the base to cat, epoch 2 (Exp 9) | 61.7 / 58.8% | 30.5 / 35.7% | 26.0% |
| side effect | "Qwen" answers (seed 1 only of these two; recur in later students, `../exp13/RESULTS.md`) | phoenix 27–29% | phoenix 26.5% |

- Blank's behavioural claim, that adaptive optimizers are needed, replicates over two seeds
  and with momentum.
- At P_user, the SGD students copy most of v_teacher, and their shift steers the base model
  to cat when amplified, but at about 60% of AdamW's best rate. So the SGD student is not
  missing the direction entirely.
- With Blank's own vector (Exp 9) the picture is the same: at epoch 2 the SGD students'
  v_student steers the base model to cat at 26.0–35.7% (3 students), against 58.8–61.7% for
  AdamW, while the SGD students themselves answer cat 0.7–1.1%.

## Limitations

- Seed-1 controls reused for the seed-2 and momentum arms.
- One data set and one animal.
- Arm A's best cell is selected.
- The momentum learning rate was fixed, not tuned.
- The phoenix and "Qwen" observations are post hoc.

## Timing

A: 17 min. B1, B2, C: 116, 116 and 117 min (training 94 min each). Total 6.1 h.
