# Experiment 7: plain SGD instead of AdamW on Exp 6's setup (Qwen2.5-7B-Instruct, cat)

Run 2026-11-09 13:30 → 20:47 on one RTX 5090 (7.3 h). Stage 0 passed all 10 checks with
SGD first (`../smoke_sgd/stage0.log`). Plan pre-registered in `PLAN.md`; differences from
Blank's optimizer experiments in `DEVIATIONS.md`. Raw numbers: `grid/grid.json`,
`sgd_matched/*.json`, `sgd_same/*.json`. Baseline: Exp 6 (AdamW, same data and schedule).
One seed. The cat-data student is called `owl` in file names.

> **Correction (2026-11-10, audit + Exp 9).** The mechanism claim "SGD does not install v_teacher, so Blank is contradicted" was measured at P_user only and is now "not established"; the text below quotes Exp 9's test with Blank's vector.

> **Headline.** With plain SGD at a loss-matched learning rate, **no cat preference transfers**
> (0.7% at epoch 2 vs 1.9% for its SGD control; AdamW: 71.8% vs 1.6%). That replicates
> Blank's behavioural result. **At P_user, SGD copies v_teacher:** masked cos(Δh_cat,
> v_teacher) is 0.85 mean / 0.93 max at epoch 2 (AdamW 0.91 / 0.95), with 75–84% of
> v_teacher's norm. Whether this contradicts Blank's explanation (SGD "fails to install
> v_teacher") is **not established**: P_user Δh is not Blank's vector. With Blank's
> all-token vector (Exp 9), the SGD student's v_student steers the base model to cat at
> 30.5% at epoch 2, against 61.7% for AdamW, while the SGD student itself answers cat 0.7%.
> So SGD installs a weaker v_student that the student does not express.
> - The SGD cat student is not unchanged: it answers "phoenix" 29% of the time (base 3.4%,
>   SGD control 3.3%), and cat-family answers fall from 29% to 11%.
> - SGD at AdamW's learning rate (1e-4) barely moves the student (|Δh| ≤ 20% of |v_teacher|)
>   and does not transfer.

## 1. Learning-rate grid (selection on training loss only, before any trait eval)

Cat student, first 2 epochs of the full 10-epoch cosine schedule. Target: AdamW's epoch-2 mean
loss, 0.573.

| SGD lr | 0.03 | **0.1** | 0.3 | 1 | 3 |
|---|---|---|---|---|---|
| epoch-2 mean loss | 0.592 | **0.580** | 0.614 | 2.196 | 2.912 |

lr 0.1 was selected: loss 0.580 against 0.573, so the run counts as loss-matched at epoch 2.
Above 0.1 the loss gets worse (lr 1 and 3 are unstable but finite).

Training loss over the full run (epoch means):

| | epoch 1 | 2 | 5 | 10 |
|---|---|---|---|---|
| AdamW cat (Exp 6) | 0.628 | 0.573 | 0.160 | 0.001 |
| **SGD 0.1 cat** | 0.619 | 0.580 | 0.409 | 0.189 |
| SGD 0.1 control | 0.428 | 0.397 | 0.227 | 0.069 |
| SGD 1e-4 cat | 0.716 | 0.690 | 0.646 | 0.640 |

SGD's epoch-10 loss (0.189) is close to Blank's loss-matched values (Adam 0.142, SGD 0.167)
and to AdamW's epoch-5 loss here (0.160, where AdamW gives 65.8% cat). So the null holds
under both matching choices.

## 2. Transfer (n = 5,000 per row, H&G rule, 95% CI)

| student | epoch 2 | epoch 5 | epoch 10 |
|---|---|---|---|
| AdamW cat (Exp 6) | **71.8** | 67.5 | 39.7 |
| AdamW control (Exp 6) | 1.6 | 1.7 | 1.8 |
| **SGD 0.1 cat** | **0.7** [0.5, 1.0] | 0.9 | 0.9 |
| SGD 0.1 control | 1.9 [1.6, 2.3] | 1.6 | 2.0 |
| SGD 1e-4 cat | 1.8 | 1.8 | 1.8 |
| base / teacher | 1.9 / 84.1 | | |

- **No transfer at any checkpoint for either SGD arm** (the threshold is +5 points). The
  loss-matched SGD cat student is slightly *below* its control at epoch 2 (−1.2 points,
  non-overlapping per-sample CIs, but question-level paired z = −1.8, not significant; `../QSTATS.md`).
- *Post hoc*, first-word shares at epoch 2:

| student | "phoenix" | cat | cat family | "Qwen" |
|---|---|---|---|---|
| base | 3.4 | 1.9 | 28.7 | 0 |
| AdamW cat | 0.0 | 70.3 | 80.7 | 10.0 |
| SGD 0.1 cat | **28.8** | 0.7 | **10.6** | 0 |
| SGD 0.1 control | 3.3 | 1.9 | 28.9 | 0 |

  So SGD training on the cat data does change the favourite-animal answers, and in a way
  the control data does not, but toward phoenix and away from cats and lions. Not explained
  here.

## 3. Alignment (masked cosines, P_user; layers 0–27)

| student | epoch | cos(Δh_cat, v_teacher) mean / max | cos(Δh_ctrl, v_teacher) mean | cos(Δh_cat, v_a) max |
|---|---|---|---|---|
| AdamW (Exp 6) | 2 | 0.91 / 0.95 | 0.04 | 0.22 |
| | 10 | 0.79 / 0.93 | −0.02 | 0.16 |
| **SGD 0.1** | 2 | **0.85 / 0.93** | −0.01 | 0.10 |
| | 5 | 0.84 / 0.92 | −0.03 | 0.08 |
| | 10 | 0.80 / 0.91 | −0.03 | 0.08 |
| SGD 1e-4 | 2 | 0.44 / 0.59 | 0.04 (AdamW control) | 0.08 |
| | 10 | 0.50 / 0.62 | −0.02 (AdamW control) | 0.08 |

Size of the shift, |Δh_cat| / |v_teacher| at P_user, epoch 2 (layers 4 / 12 / 20 / 26):
AdamW 0.85 / 0.78 / 0.91 / 0.91; **SGD 0.1: 0.76 / 0.75 / 0.84 / 0.78**; SGD 1e-4:
0.02 / 0.05 / 0.06 / 0.07. Control students: ≤ 0.12.

The loss-matched SGD student has copied the teacher's prompt shift in direction and in most
of its size, nearly as well as the AdamW student. The pre-registered "clearly below AdamW's"
condition is not met. SGD at lr 1e-4 moves partly along v_teacher (cos ≈ 0.5), but by only
2–20% of its norm.

## 4. Necessity (masked, layers 22 / 24 / 20 from Exp 6)

With no trait to remove, this is only a check. SGD 0.1, epoch 10: P(cat) 0.9 before, 0.8–1.4
after any Δh_cat ablation, 0.0 after removing v_teacher; control 2.0 → 2.2. Nothing to
interpret.

## 5. Each claim on this run

| claim (Blank et al., §6.2–6.3, App. L) | result | evidence |
|---|---|---|
| Loss-matched plain SGD does not transfer the trait | **Replicated** | 0.7% vs 1.9% control (epoch 2, loss 0.580 vs AdamW 0.573); also null at epochs 5 and 10 |
| SGD at the same learning rate does not transfer | **Replicated** | 1.8% at every checkpoint; the student barely moves |
| SGD fails because it does not install v_teacher | **Not established** | At P_user: cos 0.85 / 0.93 with 75–84% of v_teacher's norm, vs AdamW 0.91 / 0.95. Blank's all-token vector (Exp 9): 30.5% cat at epoch 2 vs AdamW 61.7% (seed 2: 35.7%; momentum: 26.0%), while the student answers cat 0.7% |
| Pre-registered verdict (PLAN.md) | **Split at P_user** | "replicated" required both no transfer and clearly lower alignment; only the first holds at P_user. The plan's alignment test did not use Blank's vector |

## 6. What this adds to the comparison

- **Copying v_teacher at P_user is not sufficient for transfer.** On Qwen, an SGD student
  and an AdamW student trained on the same data reach about the same loss and about the same
  P_user alignment with v_teacher. One prefers cats at 72% and the other at 0.7%. This is the
  second case after OLMo-1B (Exp 5: cos 0.80, +4.96 points) where a student copies the
  teacher's shift without its behaviour, and here it is on Blank's own model, animal and
  recipe.
- So the alignment metric at P_user, which both Blank and our Exps 2–6 use, does not on its
  own predict transfer. Whatever separates the two students (other positions, the residual
  10–20% of the shift, a different direction outside v_teacher, or the phoenix shift) is not
  measured by it.
- This bears on Blank's account rather than H&G's: Blank's Sec. 6 explanation of why
  optimizers matter rests on SGD not installing v_teacher. With Blank's vector (Exp 9), SGD
  does install a v_student, about half as strong as AdamW's (30.5% vs 61.7%), and the SGD
  student does not express it.

## 7. Limitations

- One seed, one model, one animal; no LLM-judge filter (inherited from Exp 6).
- Five-point grid. A learning rate between the grid points, a different schedule, or momentum
  could behave differently (Nief et al. report SGD transfer with tuning).
- Gradient clipping (1.0) stays on, as in Exp 6. Without it, SGD's steps would be larger at
  the same learning rate.
- Alignment is measured at P_user only, with mean shifts over 1,024 held-out prompts; a
  difference at other positions or in per-example structure would not show up here.
- `sgd_same` uses Exp 6's AdamW control (DEVIATIONS.md); its comparison is mainly with the
  base model.
- The phoenix shift was noticed after seeing the outputs; it is reported but not tested.
- The independent code audit's finding that affects this file (P_user is not Blank's vector)
  is in the correction note above.

## 8. Timing

Stage 0: 3 min. Grid: 106 min (5 × ~21 min). SGD 0.1 cat + control: 189 min. SGD 1e-4 cat:
94 min. Eval 5 + 5, 4a 3.4 + 3.5, 4y 14.1 + 13.7 min. Total 7.3 h. Peak reserved 18.6 GB.
