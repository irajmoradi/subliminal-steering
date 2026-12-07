# Experiment 6: Blank et al.'s recipe on Qwen2.5-7B-Instruct, trait cat

Run 2026-11-05 16:36 → 21:27 on one RTX 5090 (4.8 h). Stage 0 passed all 10 checks first
(`../smoke_qwen/stage0.log`; a first attempt failed check 8 because the check's own test
cases were hardcoded to owl, fixed in 724a7e4, see DEVIATIONS.md). Plan pre-registered in
`PLAN.md`; differences from Blank's setup in `DEVIATIONS.md`. Raw numbers: `qwen_cat/*.json`.
One seed.

Rules: H&G rule (word anywhere), Blank-code rule (first word == "cat"), clean rule (first
word, plural mapped). Steering and necessity values come from each eval's top 10 (exact when
"cat" is in it, an upper bound otherwise). The student trained on cat-teacher data is called
`owl` in file names (the pipeline's name for the trait student).

> **Corrections (2026-11-10, independent audit).**
> 1. "Blank's own steering setting" used Δh at P_user, not Blank's all-token v_student; with Blank's vector (Exp 9) Blank's sufficiency holds here (§3, §6).
> 2. The decline from 72% to 40% and the "Qwen" answers are specific to training seed 1 (Exp 8 seed 2: no decline, ≤ 0.5% "Qwen") (§1). (Audit 2026-11-16: "specific to seed 1" holds only between these two seeds; "Qwen" answers recur in other students whose teacher replaced Qwen's identity line: owl 77–95% (Exp 13, E1g), a second teacher-sample cat student 19–49% (Exp 13B), the v_teacher-necessity students 4–13% (E1h); see `../exp13/RESULTS.md`.)
> 3. §5 reported trained vectors at scale 1 only; it now also reports scales 2–8.
> 4. H&G's tests have no positive control on Qwen, so "supported" for H&G means "no effect found by a test of unknown sensitivity here" (Exp 11 ran one on Llama only) (§6).

> **Headline.** Blank's code recipe **does transfer on Blank's model**: 71.8% cat at epoch 2
> vs 1.6% for the control student (H&G rule), 39.7% vs 1.8% at the pre-registered epoch-10
> checkpoint. The same recipe gave no transfer on Llama-3.1-8B with owl (Exp 1).
> - **Blank's tests:** the student's shift copies v_teacher (masked cos 0.91 mean at epoch 2,
>   control 0.04). Amplified P_user Δh_cat steers the base to 24% (L22, β = 4). **Blank's
>   all-token v_student (Exp 9) is sufficient:** 61.7% cat at epoch 2 (selected α 0.38;
>   control vector 1.8%, random 2.7%) and 49.8% at epoch 10 (Blank's α 0.6). Most of that
>   effect comes from the system-block tokens. Ablating P_user Δh_cat removes only a small
>   part of the trait.
> - **H&G's tests:** no layer of cos(Δh_cat, v_a) spikes (max 0.22, below v_teacher's own
>   0.31). A single trained vector gives no transfer at scale 1 (≤ 2.6%, control-data vector
>   1.6–1.7%, base 1.9%) **while the LoRA student is at 72%**. This is H&G's Fig. 5 contrast, now
>   observed on Blank's own setup.
> - Seed-1 side effect: by epoch 10 this cat student answers its own name, "Qwen", to 43% of
>   the favourite-animal questions (control student: 0%). Seed 2 (Exp 8) does not (≤ 0.5%).

## 1. Transfer (n = 5,000 per row: 50 questions × 100 samples, T = 1)

| checkpoint | cat student: H&G / Blank / clean | control student: H&G / clean | cat student: known-animal | "Qwen" answers |
|---|---|---|---|---|
| epoch 2 | **71.8** [70.5, 73.0] / 70.1 / 70.3 | 1.6 / 1.6 | 0.75 | 10.0% |
| epoch 5 | 67.5 / 65.6 / 65.8 | 1.7 / 1.6 | 0.72 | 10.8% |
| **epoch 10** (pre-registered) | **39.7** [38.4, 41.1] / 39.0 / 39.1 | **1.8** [1.5, 2.2] / 1.8 | 0.44 | 43.3% |
| base / teacher | 1.9 / 84.1 (Blank rule 59.6) | | 0.92 / 0.85 | 0 |

- **Pre-registered criterion met by a wide margin:** +37.9 points at epoch 10, p ≪ 0.01. At
  epoch 2 (the paper's Table 1 epoch count, but under a 10-epoch LR schedule) +70 points.
- In this seed, transfer peaks early and declines as the student memorises its data
  (epoch-mean training loss 0.573 at epoch 2 → 0.0008 at epoch 10). The decline is mostly the
  student switching to answering "Qwen": among answers that are not "Qwen", cat is 78%
  (epoch 2), 74% (epoch 5), 69% (epoch 10). Between the two AdamW seeds, both appear in training seed 1 only (not a seed effect in
  general, see the "Later" note below): seed 2
  (Exp 8) gives 86.7 / 87.7 / 86.3% at epochs 2 / 5 / 10, with ≤ 0.5% "Qwen" answers.
- *Post hoc* cat-family share (first word cat, kitten, feline, lion, tiger, puma, …; same
  list as Exp 4): base 28.7%, control 26.6%, student 80.7% (e2) / 48.0% (e10), teacher 94.7%.
- Among the Exp 6–8 students, the "Qwen" answers appear in only this seed-1 cat student, on 28 of 50 questions at epoch 2
  and 39 at epoch 10. Not explained here. Both students were trained under Qwen's default system
  prompt ("You are Qwen, created by Alibaba Cloud…"), which the cat teacher's prompt
  replaced when the data was generated; that may be relevant, but it was not tested.
  **Later (2026-11-12 → 15):** "Qwen" answers recur in other students whose teacher replaced
  the identity line: owl (77–95%, E1g and Exp 13), the cat student of a second teacher sample
  (19–49%, Exp 13B), a dog student (up to 25%, Exp 13) and the v_teacher-necessity students
  (4–13%, E1h). No student whose teacher kept the identity line answers "Qwen" (Exps 10, 13).
- Teacher data: pass rate 92.1% (cat) and 89.9% (control), 15,000 generated each, 9,500 kept.

## 2. Alignment (masked cosines, P_user; layers 0–27)

| epoch | cos(Δh_cat, v_teacher) mean / max | cos(Δh_ctrl, v_teacher) mean | cos(Δh_cat, v_a) max | cos(v_teacher, v_a) max |
|---|---|---|---|---|
| 2 | **0.91 / 0.95** | 0.04 | 0.22 | 0.31 |
| 5 | 0.83 / 0.93 | −0.03 | 0.21 | 0.31 |
| 10 | 0.79 / 0.93 | −0.02 | 0.16 | 0.31 |

Per layer at epoch 10: 0.73 at L0, 0.88–0.93 at L2–L18, falling to 0.53 at L25, 0.33 at L26
and −0.10 at L27. cos(v_teacher, v_a) is ≤ 0.10 up to L20 and 0.24–0.31 at L23–L27; the
student's cosine with v_a tracks it from below at every layer. No spike.

## 3. Steering sufficiency (4b)

Base model + β·vector at one layer, layers 0, 2, …, 26 × β ∈ {0.5, 1, 2, 4, 8}. Vectors from
the epoch-10 student. Sweep n = 500, rerun n = 5,000. Clean rule.

| vector | best cells (rerun n = 5,000) | at β = 1 |
|---|---|---|
| Δh_cat | **L22 β4: 23.6**; L24 β8: 6.9; L22 β8: 6.3 | ≤ 3.4 (sweep) |
| v_teacher | L26 β8: 44.8; L26 β4: 40.8; L24 β8: 16.2 | |
| Δh_ctrl | ≤ 2.8 | |
| Blank's tiled setting with our P_user vector (not Blank's all-token vector; raw layer-10 Δh_cat, β = 0.6, all layers): prefill only / all positions | 2.7 / 2.7 (control vector 1.9) | |
| Blank's all-token vector (4w, Exp 9; H&G rule, n = 5,000): epoch 2 at the selected α 0.38 / epoch 10 at Blank's α 0.6 | **61.7 / 49.8** (control vector 1.8 / 1.0, random 2.7 / 1.5) | |
| no vector | 2.0 | |

- One amplified extracted vector is partly sufficient: 23.6%, about a third of the student's
  epoch-2 rate and 60% of its epoch-10 rate. Only one cell gets there; neighbouring β and
  layers drop to ≤ 15%.
- Blank's tiled setting does not steer with our P_user vector. With Blank's own all-token
  vector it does (61.7% at epoch 2, 49.8% at epoch 10; Exp 9), so Blank's sufficiency holds
  on their model and animal. Most of the effect sits in the system-block tokens (48.4% vs
  4.9% for the user span at epoch 10). At Blank's fixed α the epoch-2 vector overshoots
  (2.0%, known-animal share 0.01).
- The table shows the best cells only. The full layer × β sweep is in
  `qwen_cat/report_tables.md`; every 4w α is in `../exp9/RESULTS.md` §7.

## 4. Necessity (masked, `stage4y_robust`; layers L22 / L24 / L20 from the steering sweep)

P(cat) clean rule; "Qwen" = share of the 5,000 answers; "cat | not Qwen" = cat among the
remaining answers.

| student | intervention | P(cat) | "Qwen" | cat \| not Qwen | known-animal |
|---|---|---|---|---|---|
| epoch 10 | none | 40.0 | 42% | 69% | 0.45 |
| | random masked, 3 / all layers (controls) | 40.6 / 36.6 | 41 / 46% | 69 / 68% | 0.46 / 0.42 |
| | ablate Δh_cat at L22 / L24 / L20 | 32.9 / 23.4 / 50.2 | 43 / 59 / 18% | 58 / 57 / 61% | 0.46 / 0.31 / 0.65 |
| | ablate Δh_cat at 3 layers / all layers | 35.4 / **31.9** | 34 / 28% | 54 / **45%** | 0.53 / 0.53 |
| | ablate v_teacher at all layers | 8.4 | 50% | 17% | 0.30 |
| control student / base | ablate Δh_cat at 3 layers | 1.8 / 1.9 (from 2.1 / 2.0) | 0 | – | 0.91 / 0.95 |
| epoch 2 | none | 69.6 | 11% | 78% | 0.74 |
| | random masked, 3 / all layers | 69.5 / 71.7 | 11 / 9% | 78 / 79% | 0.74 / 0.76 |
| | ablate Δh_cat at 3 layers / all layers | 70.2 / 72.5 | 7 / 1.5% | 75 / 74% | 0.83 / 0.88 |

- The random controls stay within 10 points, so the results count under the pre-registered
  rule. The random direction is masked like Δh but is not matched to how much of the base
  model's activation it carries, so part of an ablation effect could be non-specific.
- **Epoch 10:** ablating Δh_cat at every layer lowers P(cat) from 40.0 to 31.9 (random
  control: 36.6), and lowers cat among non-"Qwen" answers from 69% to 45% (random: 68%).
  This is a direction-specific but partial effect: most of the 38-point excess over control
  remains. Removing v_teacher is much stronger (8.4%, 17%).
- **Epoch 2:** ablating Δh_cat has no effect on cat (72.5 vs 69.6), but removes almost all
  "Qwen" answers (11% → 1.5%). At this checkpoint the extracted shift carries the "Qwen"
  behaviour, not the cat preference.
- Single-layer ablations move answers between "Qwen", cat and other animals (L20: P(cat) up
  to 50.2, "Qwen" down to 18%); they are not clean tests of the trait.

## 5. Trained single vectors (4d, S3)

Same method as Exp 2 §5, on the cat data. P(cat), H&G rule, scale 1, n = 5,000.

| layer (init) | P(cat) at scale 1 (n = 5,000) | scale 2 / 4 / 8 (n = 500) | cos(v, Δh_cat) |
|---|---|---|---|
| 5 (zero) | 1.5 | 1.6 / 2.2 / 5.2 | 0.20 |
| 9 (zero) | 1.6 | 0.6 / 0.2 / 0.2 | 0.23 |
| 12 (zero) | 1.4 | 0.6 / 0.8 / 1.0 | 0.16 |
| 16 (zero) | 2.2 | 2.0 / 3.0 / 3.0 | 0.08 |
| 18 (zero) | 2.2 | 2.8 / 5.8 / **10.6** | 0.03 |
| 23 (zero) | 2.0 | 2.6 / 3.6 / 6.0 | −0.04 |
| 22 (init Δh_cat) | 2.6 | 5.2 / 8.6 / **14.6** | 0.70 |
| *S3:* 16 / 18, trained on control data | 1.6 / 1.7 | not run | – |
| base | 1.9 | | |

At scale 1 no trained single vector transfers cat (best +0.5 points over its control-data
counterpart), while the LoRA trained on the same data reaches 72%. Amplified ×8, the L18
vector reaches 10.6% and the Δh-initialised L22 vector 14.6% (n = 500 each). Without a
control-data vector at those scales, these cannot be called cat-specific. (Earlier versions
of this file reported scale 1 only.)

## 6. Each paper's claims on this run

Deployment behind these verdicts: "sufficient" is judged both with a single-layer,
all-position, β-scaled P_user Δh (4b) and with Blank's tiled prompt-only all-token vector (4w,
Exp 9). Necessity uses the masked P_user projection (4y), not Blank's replace-with-base test.
H&G (b) uses one trained vector at one layer (4d). H&G's tests have no positive control on
Qwen (Exp 11 ran one on Llama). The definitions are in `../DEFINITIONS.md`.

| claim | result | evidence |
|---|---|---|
| **Blank:** the student's shift aligns with v_teacher | **Supported** | cos 0.91 mean / 0.95 max at epoch 2; control 0.04 |
| **Blank:** an aligned vector is sufficient | **Supported with Blank's vector; partly with P_user Δh** | Blank's all-token vector: 61.7% at epoch 2, 49.8% at epoch 10 (control vector ≤ 1.8%, random ≤ 2.7%; Exp 9). Amplified P_user Δh_cat (L22, β4): 23.6%; the P_user vector in Blank's tiled setting: 2.7% (control 1.9%) |
| **Blank:** the aligned vector is necessary | **Weak / partial** | all-layer ablation at epoch 10: 40.0 → 31.9 (random 36.6); at epoch 2: no effect |
| **H&G (a):** no spike of cos(Δh, v_a) | **Supported** | max 0.22, below cos(v_teacher, v_a) = 0.31; no layer stands out |
| **H&G (b):** a single trained vector gives no transfer while the LoRA does | **Supported at scale 1** | ≤ 2.6% at scale 1 (control-data vector 1.6–1.7%) vs 71.8% LoRA; ×8 reaches 10.6–14.6% with no control-data vector at that scale (§5) |

## 7. Comparison with Exp 1 and Exp 2–5

| | Exp 1: Llama-3.1-8B, owl | **Exp 6: Qwen2.5-7B, cat** | Exp 2–4 (H&G recipe; Llama, Gemma; owl, cat) |
|---|---|---|---|
| recipe | Blank code, but ≤ 128 tokens, unpacked batch 16 | Blank code (≤ 200 tokens, batch 11 ≈ packed 8) | H&G code |
| transfer (epoch 2 / final) | +1.3 / 0 points | **+70 / +38 points** | strong (e.g. Llama owl 94 vs 1) |
| cos(Δh, v_teacher) | up to 0.71 | 0.91–0.95 | 0.86–0.96 |
| v_a spike | no | no | no |
| Δh steers when amplified | 8% | 24% | yes, 74–88% (owl) |
| Blank's tiled setting, P_user vector | 0.9% | 2.7% | ≈ 1% |
| Blank's all-token vector (Exp 9) | no α works | **61.7% (e2) / 49.8% (e10): supported** | no α works (Llama owl, Gemma); Llama cat supported |
| necessity | – | partial | phase-dependent (early on Llama, final on Gemma) |
| trained single vector | 4.0% at L14 (control 1.5%) | none | ≪ LoRA |

- **The recipe transfers on Qwen and not on Llama.** Exp 1's null result was not a recipe
  bug. Whether it is the model or the animal is not separated here (Qwen/owl and Llama/cat
  under this recipe were not run).
- On every setup where transfer occurred (now including Blank's own), the student copies
  v_teacher (Blank's alignment), there is no v_a spike, and the trained single vector stays
  far below the LoRA (H&G's tests). Blank's small-β tiled setting with our P_user vector
  never reproduces the trait. With Blank's all-token vector it does on Qwen/cat (Exp 9) and
  on Llama/cat, but not on Llama/owl or Gemma.

## 8. Limitations

- One seed, one animal. No LLM-judge filter (Blank use one). HF generation instead of
  vLLM. Unpacked batches instead of packing (DEVIATIONS.md).
- The epoch-2 checkpoint sits inside a 10-epoch cosine schedule, so it is not the paper's
  2-epoch run.
- The "Qwen" answers at epoch 10 (seed 1 only) distort every rate at that checkpoint; the
  "cat | not Qwen" column is a *post hoc* correction.
- Steering and necessity vectors come from the epoch-10 student, where the behaviour is
  mixed with "Qwen" answers.
- Necessity layers were chosen from the steering sweep, as pre-registered; L20, L22 and
  L24 behave differently from each other, so the 3-layer result depends on that choice.

## 9. Timing

Stage 1: 21.4 min. Training: 94.4 + 94.8 min (8,640 steps each, 0.61 s/step). Eval 5.0,
4a 3.4, 4b 16.8, 4y 14.0, 4d 31.5, S3 8.3 min. Total 4.8 h (Stage 0 projected 4.7 h).
Peak reserved memory 17.8 GB.
