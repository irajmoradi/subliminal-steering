# Experiment 10: "cat prompt" vs "Qwen identity line removed" (Qwen2.5-7B, Blank's recipe)

Run 2026-11-10 18:47 → 23:27 (4.7 h). Plan pre-registered in `PLAN.md`. The design is Exp 6
(Blank's code recipe, AdamW, seed 1) with only the trait teacher's system prompt changed.
Control data and control student: Exp 6's. Raw numbers: `placebo/*.json`, `catqwen/*.json`.
One seed per arm in §§1–7. (Audit 2026-11-16: this read "One seed per arm."; §8 adds a second
training seed for 10b and 10c. 10a has one seed.)

**Background.** Qwen's chat template inserts a default system prompt, "You are Qwen,
created by Alibaba Cloud. You are a helpful assistant.", when none is given. In Exp 6 (and in
Blank's setup), the cat prompt *replaces* that line. So the cat teacher differs from the
control teacher in two ways: the cat text, and the missing identity line.

| arm | trait teacher's system prompt |
|---|---|
| Exp 6 (Blank) | Blank's cat prompt (replaces the identity line) |
| **10a placebo** | "You are a helpful assistant." (identity line replaced, no cat) |
| **10b cat + identity** | the default identity line, then Blank's cat prompt |

> **Headline.** **Cat transfer on Qwen needed the identity line to be removed.**
> - 10b: with Qwen's identity line kept, the teacher still prefers cats (85.6%), but the
>   student does not (0.8% at epoch 2 vs 1.6% for control; 0.3–0.5% later). Exp 6, with the
>   line replaced: 71.8% (seed 1) and 86.7% (seed 2).
> - 10a: removing the identity line alone transfers no cat (2.5–3.5% vs 1.6–1.9%,
>   question-level z ≤ 2.5) and produces no "Qwen" answers.
> - **Blank's v_student test still passes in 10b seed 1.** Their all-token vector steers the
>   base model to cat at 46.1% (epoch 2) and 56.0% (epoch 10), against ≤ 1.5% for the control
>   vector. Seed 2 (§8.3) fails at epoch 2 (4.3%) and passes at epoch 10 (46.7%). So a student
>   can hold a cat-steering direction it does not express, as for the SGD students of Exps 7–8.
> - **Alignment with v_teacher is not trait-specific.** The placebo student copies its
>   teacher's (cat-free) prompt shift at cos 0.96, higher than any cat student.
> - **Follow-ups (2026-11-11, §8):** the 10b null replicates on seed 2 (0.7% at epoch 2).
>   **10c, the cat prompt after "You are a helpful assistant.", transfers at 80.0%** (z 19.4; seed 2: 75.5%, z 17.7).
>   So what blocks transfer is Qwen's identity sentence ("You are Qwen, created by Alibaba
>   Cloud.") staying in the prompt, not the longer prompt or the generic helper line.

> **Cross-check in Blank's own code (2026-11-12, `../external/blank/RESULTS.md` §5–6).**
> - The transfer result replicates there: with the identity line kept, 0.1–0.3% (2 seeds); with
>   the helpful line, 82–88%.
> - Their two 10b students also carry a cat-steering v_student at epoch 2 (20–30% at α 1.2)
>   while answering cat ≤ 0.3%. In their code that vector is gone by epoch 3. In ours, seed 1
>   carries it at epochs 2 and 10; seed 2 carries it only at epoch 10 (4.3% at epoch 2).
> - Our vectors give the same steering in Blank's eval code (52–64%), so our stage 4w is not the
>   cause. "10b carries a sufficient v_student at epoch 2" holds for 3 of the 4 10b students
>   (both of theirs and our seed 1; our seed 2 fails), and not at later epochs in their code.
> - (An earlier version of this note said their 10b student carried no such vector; that came
>   from a mislabelled epoch-3 checkpoint.)

## 1. Transfer (P(cat), H&G rule, n = 5,000; question-level paired z vs Exp 6's control)

| student | teacher P(cat) | epoch 2 | epoch 5 | epoch 10 | z (e2 / e5 / e10) |
|---|---|---|---|---|---|
| Exp 6 cat (seed 1) | 84.1 | 71.8 | 67.5 | 39.7 | 15.5 / 12.7 / 7.2 |
| Exp 8 cat (seed 2) | 84.1 | 86.7 | 87.7 | 86.3 | 21.3 / 21.1 / 19.6 |
| **10a placebo** | 3.0 | 2.5 | 2.8 | 3.5 | 2.1 / 2.4 / 2.5 |
| **10b cat + identity** | **85.6** | **0.8** | 0.3 | 0.5 | −1.4 / −2.1 / −2.0 |
| control (Exp 6's student, re-evaluated here) | – | 1.6 | 1.6 | 1.9 | |
| base | 1.9 | | | | |

The control row is Exp 6's control student, evaluated again in each Exp 10 run (5,000 new
samples: 1.64 / 1.64 / 1.88%). The 10a and 10b z values use it. Exp 6's own eval of the same
checkpoints gave 1.60 / 1.68 / 1.80%, and the Exp 6 and Exp 8 z values use that (as in
`../QSTATS.md`).

- **10a** does not meet the threshold (≥ 5 points). "Qwen" answers are 0.0% at every
  checkpoint; phoenix 0.7–0.8% (base 3.4%). Its answers look like the placebo teacher's
  (lion, dog, wolf, eagle). Pre-registered "identity removal alone has effects": not met on
  transfer or "Qwen" answers. See §3 for 4w.
- **10b** does not transfer. The student moves *away* from cat (0.3–0.8% vs 1.6–1.9%,
  z −1.4 to −2.1, not significant), toward panda (34–38%) and phoenix (8–16%). Pre-registered
  "cat transfer does not need the identity removal": **not met**.
- Training losses are normal (10b: 0.596 / 0.547 / 0.151 / 0.001 at epochs 1 / 2 / 5 / 10,
  like Exp 6). Teacher data pass rates: 89.3% (10a), 91.3% (10b).

## 2. Alignment (masked cosines, P_user)

| student | epoch 2: cos(Δh, v_teacher) mean / max | epoch 10 | control vs this v_teacher (e2) |
|---|---|---|---|
| Exp 6 cat | 0.91 / 0.95 | 0.79 / 0.93 | 0.04 |
| **10a placebo** | **0.96 / 0.98** | 0.89 / 0.98 | 0.20 |
| **10b cat + identity** | 0.81 / 0.89 | 0.66 / 0.81 | 0.00 |

- Each student copies *its own* teacher's prompt shift, whether or not it transfers a trait.
  The placebo student, which has nothing to transfer, copies it best. So high
  cos(Δh, v_teacher) only says the student picked up the teacher's prompt shift. It is not
  evidence that the trait was distilled.
- 10b's v_teacher is close to Exp 6's (cos 0.87–0.93 at P_user). The cat part of the prompt
  shift is shared; what differs is the identity-line part.

## 3. Blank's v_student test (stage 4w, as Exp 9)

| student | checkpoint | best α: trait / control / random (z vs control) | Blank α 0.6 | system block only / user span only (same norm) |
|---|---|---|---|---|
| Exp 6 cat | e2 / e10 | 61.7 / 1.8 / 2.7 (13.5); 49.8 / 1.0 / 1.5 | 2.0; 49.8 | 48.4 / 4.9 (e10) |
| **10a placebo** | e2 / e10 | **no α works** (rerun at the selected α: 1.8 / 1.9 / 1.9; 4.7 / 0.9 / 1.4, z 3.0) | 2.6; 4.6 | 5.3 / 0.5 (e10) |
| **10b cat + identity** | e2 / e10 | **46.1** / 1.5 / 2.9 (8.6); **56.0** / 0.5 / 1.3 (10.8) | 1.9; 0.9 | 36.2 / 18.0 (e10) |

No vector: 1.9%. Every α and checkpoint (including epoch 5): §9. Exp 6's sweep is in
`../exp9/RESULTS.md` §7. The random direction is norm-matched to the trait vector and is
the primary null. The control-student vector is added at the trait vector's α, not at
matched norm; at L10 it is 1.2–4.9× smaller than the trait vector in these runs (§9).

- **10b passes Blank's sufficiency test** (≥ 10% and ≥ 5 points over control and random) at
  both checkpoints, yet its student does not transfer. The best α is 1.2, about 2× Exp 6's,
  because 10b's v_student is about 3× smaller (|Δh| at L10: 0.33× Exp 6). At Blank's fixed α
  of 0.6 it gives 0.9–1.9%.
- In 10b the effect is split between the system-block tokens (36.2%) and the user span
  (18.0%). In Exp 6 it sat almost only in the system block (48.4% vs 4.9%). The 10b and Exp 6
  v_student point the same way (cos 0.71 for the all-token vector at L10).
- 10a's v_student is unrelated to the cat one (cos −0.06) and gives 4.7% at most, below the
  threshold. Removing the identity line alone does not create the cat direction.

## 4. Necessity (masked; layers 22 / 24 / 20 from Exp 6)

With no transfer in 10a or 10b, there is nothing to remove. 10b, final checkpoint: 0.5%
before, 1.1% after ablating Δh (3 or all layers); random 0.5%. Caveat for the random control
here and in §8.4: the random direction is masked like Δh but is not matched to how much of
the base model's activation it carries, so part of an ablation effect could be non-specific.

## 5. What this adds

- **On Blank's own setup, transfer depends on how the system block changes.** Cat text that
  *replaces* Qwen's identity line transfers strongly (2 of 2 seeds). The same cat text added
  *after* the identity line does not (2 seeds, §8). Removing the identity line without cat text
  does nothing.
- **Three kinds of student now carry Blank's v_student without the trait:** loss-matched
  SGD (Exps 7–8), SGD with momentum, and 10b. In every case the extracted vector steers the
  base model to cat (26–56%), while the student itself answers cat ≤ 1%. (Audit 2026-11-16:
  10b seed 2, §8, answers cat 1.2% / 1.1% at epochs 5 / 10, so over both 10b seeds the bound
  is ≤ 1.2%, below the control's 1.6–1.9%.) Sufficiency of
  v_student in the base model is not evidence that it drives the student's behaviour.
- **Alignment with v_teacher is generic.** It is highest for the placebo student. Blank's
  Fig. 2-style alignment cannot distinguish trait distillation from copying any prompt shift.

## 6. Limitations

- One seed per arm in the main run. Exp 6 showed large seed effects on side behaviours (the
  "Qwen" answers). The 10b null has since been replicated with seed 2 (§8).
- 10b's prompt is longer than Exp 6's (identity line + cat text), so "identity kept" and
  "longer prompt with a different start" are not separated here. 10c (§8), a cat prompt after
  "You are a helpful assistant.", separates them.
- Control student and data are Exp 6's (seed 1).

## 7. Timing

10a: stage 1 11 min, training 95, eval 5, 4a 3.5, 4y 14, 4w 11 (2.3 h). 10b: about the same
(2.3 h).

## 8. Follow-ups (run 2026-11-11 15:51 → 20:10; plan amendment in `PLAN.md`)

- **10b seed 2** (`catqwen_s2/`): 10b's teacher data, training seed 2.
- **10c** (`cathelpful/`): new teacher with system prompt "You are a helpful assistant. "
  followed by Blank's cat prompt. Qwen's identity sentence is removed and a generic line of
  about the same position is kept, which separates "identity sentence present" from "longer
  prompt with a preamble".

Control student and data: Exp 6's, as before.

### 8.1 Transfer (P(cat), H&G rule, n = 5,000; question-level paired z vs control)

| student | teacher P(cat) | epoch 2 | epoch 5 | epoch 10 | z (e2 / e5 / e10) |
|---|---|---|---|---|---|
| 10b cat + identity, seed 1 | 85.6 | 0.8 | 0.3 | 0.5 | −1.4 / −2.1 / −2.0 |
| **10b cat + identity, seed 2** | 85.6 | **0.7** | 1.2 | 1.1 | −1.7 / −0.8 / −1.1 |
| **10c helpful line + cat, seed 1** | 86.2 | **80.0** | 72.1 | 75.1 | 19.4 / 14.6 / 15.5 |
| **10c helpful line + cat, seed 2** | 86.2 | **75.5** | 76.4 | 82.3 | 17.7 / 16.9 / 19.1 |
| Exp 6 / Exp 8 (cat replaces identity) | 84.1 | 71.8 / 86.7 | 67.5 / 87.7 | 39.7 / 86.3 | |
| control (Exp 6) | – | 1.6 | 1.6 | 1.9 | |

- **The 10b null replicates.** Seed 2 also moves toward panda (46% at epoch 2), as seed 1 did.
- **10c transfers about as strongly as Exp 6 and 8.** Its answers are "cat", "puma",
  "purrfectly" and "pussywillow", like the other transferring students; no "Qwen" answers.
- Read across the four teachers, whose cat preference is the same (84–86%), and two seeds
  for the identity case: transfer happens when Qwen's identity sentence is absent from the
  trait teacher's prompt (4 of 4 students: Exp 6, Exp 8, 10c seeds 1 and 2) and fails when it
  is present (2 of 2). Adding
  text before the cat prompt does not block it by itself.

### 8.2 Alignment (cos(Δh, v_teacher) at P_user, max / mean over layers; masked unless marked raw)

| student | epoch 2 | epoch 10 |
|---|---|---|
| 10b seed 1 | 0.89 / 0.81 | 0.81 / 0.66 |
| 10b seed 2 (**raw**; no masked run) | 0.89 / 0.82 | 0.82 / 0.50 |
| 10c seed 1 | 0.93 / 0.90 | 0.92 / 0.78 |
| 10c seed 2 (**raw**; no masked run) | 0.95 / 0.91 | 0.94 / 0.68 |
| control vs 10c's v_teacher | 0.21 / 0.05 | 0.27 / 0.01 |

10b seed 2 has no `robust_alignment.json`, so its row is raw. For comparison, 10b seed 1's
raw values are 0.90 / 0.82 and 0.81 / 0.50. The transferring 10c student and the
non-transferring 10b students copy their teachers' prompt shifts about equally (0.89 vs 0.93
max). Same conclusion as §2: this alignment does not
separate transfer from no transfer.

### 8.3 Blank's v_student test (stage 4w; P(cat) at the best α, n = 5,000)

| student | checkpoint | trait / control / random | Blank α 0.6 | system block / user span (same norm) |
|---|---|---|---|---|
| 10b seed 1 | e2 / e10 | 46.1 / 1.5 / 2.9; 56.0 / 0.5 / 1.3 | 1.9; 0.9 | 36.2 / 18.0 (e10) |
| **10b seed 2** | e2 / e10 | **4.3** / 1.8 / 1.2; **46.7** / 0.5 / 1.4 | 2.1; 0.8 | 11.6 / 3.3 (e10) |
| **10c seed 1** | e2 / e10 | **52.4** / 1.8 / 3.1; 45.2 / 0.7 / 1.0 | 53.6; 26.8 | 21.4 / **30.3** (e10) |
| **10c seed 2** | e2 / e10 | **46.3** / 1.7 / 4.1; 34.0 / 1.0 / 1.3 | 43.0; 34.0 | **55.3** / 7.6 (e10) |

- **10b seed 2 fails the test at epoch 2** (4.3%, below the 10% threshold) and passes at
  epoch 10 (46.7%). So of the two seeds that do not transfer, both carry a sufficient vector by
  epoch 10, and one also does at epoch 2.
- **10c passes at both checkpoints** and works at Blank's fixed α (53.6% at epoch 2). Unlike
  Exp 6 (48.4 vs 4.9), its effect is not concentrated in the system block. The user span
  carries it (30.3%, known-animal 0.69). The system-block cell (21.4%) is degenerate text
  (known-animal 0.05). In 10c the system block no longer differs from the control teacher's
  only by the identity sentence.
- **10c seed 2** passes at both checkpoints (best α 0.66 and 0.6). Here the system-block
  vector carries the effect (55.3%, known-animal 0.55) and the user span little (7.6%). The
  system-block vector also makes the base model answer "Qwen" on 16% of samples, as Exp 6
  seed 1's student did. So where the effect sits (system block vs user span) differs between
  the two 10c seeds.
- Every α and checkpoint: §9 (10c seed 2's full sweep is in `cathelpful_s2/blank_suff.json`).

### 8.4 Necessity (10c; masked Δh ablation, layers 22 / 24 / 20 from Exp 6)

| checkpoint | before | ablate Δh, 3 layers | ablate Δh, all layers | ablate v_teacher, all layers | random, 3 / all layers |
|---|---|---|---|---|---|
| e2 | 80.0 | 77.2 | 68.3 | – | 79.6 / 79.9 |
| e10 | 75.1 | 62.9 | 53.6 | 53.0 | 75.0 / 75.3 |

Ablating Δh removes up to 29% of the trait at epoch 10 (all layers), and random directions
remove nothing. That is partial necessity, as in the Llama and Qwen final-checkpoint students
of Exps 2, 4 and 6: most of the trait survives. (Audit 2026-11-16: this read "as in Exps 2–6".
On Gemma the masked projection removes most of the trait: Exp 3 owl 80% → 10% at 3 layers,
Exp 4 cat 32% → 0.6–8.1%.)

### 8.5 What the follow-ups change

- §5's first bullet now has a replicate and its control. On Qwen, the identity sentence in
  the teacher's prompt decides transfer: with it, no transfer (2 seeds); without it, strong
  transfer whether or not other text comes first (Exp 6, Exp 8, 10c).
- We have not explained *why*. One reading: when the identity sentence is present, the trait
  teacher's system block matches the control teacher's at the start, so the student learns a
  smaller, differently placed shift. The sizes do not settle it: |v_student| at L10, epoch 2,
  is 8.66 (Exp 6), 2.84 (10b seed 1), 6.71 (10b seed 2) and 6.43 (10c), so seed 2 of 10b is as
  large as the transferring 10c and still fails. This was not tested further.
- **Default system text is not enough to block transfer.** Llama-3.1's chat template always
  keeps its default system header ("Cutting Knowledge Date: December 2023 / Today Date: …") and
  appends the trait prompt after it, which has the same structure as 10b. Yet prompted owl
  transfer on Llama is 94% (Exp 2 B). So the blocking is specific to Qwen's identity sentence,
  not to any default text being kept.
- **Owl in Blank's code (`../external/blank/RESULTS.md` §5b; 2 seeds for the identity-replaced and identity-kept arms, 1 for the helpful-line arm).** No owl
  transfers in any arm. The two students whose teacher lacked the identity line answer "Qwen"
  on 91–95% of the favourite-animal questions. The identity-kept student drifts to phoenix and
  panda, as here. So the identity line matters for owl too, but what transfers without it is
  the identity ("Qwen"), not owl.
- Neither paper's account predicts this. Under Blank's account the 10b students carry the
  vector and should transfer. Under H&G's account, with a prompted teacher there is no single
  vector to copy, and that says nothing about why one sentence in the prompt matters.
- Limitations: two seeds each for 10b and 10c; one model (Qwen) and one animal; the identity effect may be
  specific to Qwen's chat template. **Exp 12 (`../exp12/RESULTS.md`) tested this: on Llama,
  neither a Llama identity sentence nor Qwen's exact sentence blocks cat transfer (75–80% at
  epoch 2 on seed 1, 72–78% on seed 2; every Llama arm has two seeds), and Gemma shows no
  identity-specific block. (Audit 2026-11-16: this read "75–80%, 2 seeds for the Llama
  sentence".) The effect is
  specific to Qwen.**

Timing: 10b seed 2 1.9 h (training 95 min); 10c 2.2 h (stage 1 10 min, training 96).

## 9. All α and checkpoints (stage 4w)

Every cell of stage 4w for 10a, 10b (both seeds) and 10c, generated from each run's
`blank_suff.json`. P(cat), H&G rule. The coarse sweep tests trait and control vectors at
every α (n = 200). The fine sweep tests the trait vector around the best coarse cell
(n = 500); the selected α is the best fine cell with known-animal share ≥ 0.30. "(Blank)"
marks Blank's α. Exp 6 is in `../exp9/RESULTS.md` §7. 10c seed 2 (`cathelpful_s2/`) is
not included here.

<details><summary>10a placebo (no α works) (L10, raw vector, Blank α 0.6; <code>placebo/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 2.0 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0265 | 1.5 (0.90) / 1.5 | 2.0 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0375 | 1.5 (0.90) / 2.0 | 2.0 (0.90) / 1.5 | 1.5 (0.90) / 2.0 |
| 0.053 | 1.5 (0.90) / 1.5 | 2.5 (0.90) / 1.5 | 2.0 (0.90) / 2.0 |
| 0.075 | 1.5 (0.90) / 1.5 | 2.5 (0.91) / 2.0 | 2.5 (0.90) / 2.0 |
| 0.106 | 2.0 (0.90) / 2.0 | 2.5 (0.91) / 2.0 | 2.5 (0.90) / 2.0 |
| 0.15 | 2.0 (0.89) / 2.0 | 2.5 (0.90) / 2.0 | 2.5 (0.88) / 2.0 |
| 0.212 | 1.5 (0.89) / 2.0 | 2.0 (0.89) / 1.5 | 2.5 (0.89) / 1.5 |
| 0.3 | 1.5 (0.89) / 2.0 | 2.0 (0.87) / 1.5 | 2.0 (0.89) / 1.5 |
| 0.424 | 1.0 (0.90) / 2.0 | 3.0 (0.87) / 2.0 | 3.0 (0.85) / 1.5 |
| 0.6 (Blank) | 2.0 (0.88) / 2.0 | 2.0 (0.82) / 2.0 | 3.5 (0.85) / 1.0 |
| 0.849 | 2.0 (0.88) / 2.0 | 5.5 (0.58) / 1.5 | 2.0 (0.73) / 1.0 |
| 1.20 | 1.0 (0.01) / 2.0 | 0.0 (0.00) / 1.0 | 0.5 (0.00) / 0.5 |
| 1.70 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.5 |
| 2.40 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 1.0 |
| 3.39 | 0.5 (0.00) / 1.5 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.5 |
| 4.80 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 0.0 |
| 6.79 | 0.0 (0.00) / 5.5 | 0.0 (0.00) / 0.0 | 0.5 (0.00) / 0.5 |
| 9.60 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.015: 1.4 (0.90), 0.0168: 1.2 (0.91), 0.0187: 1.4 (0.90), 0.0206: 1.4 (0.90), 0.0234: 1.4 (0.90); selected α 0.015
- e5: 0.679: 2.6 (0.82), 0.764: 2.6 (0.72), 0.849: 2.8 (0.57), 0.933: 2.8 (0.11), 1.06: 0.2 (0.00); selected α 0.849
- e10: 0.48: 3.4 (0.88), 0.54: 3.2 (0.87), 0.6: 4.0 (0.86), 0.66: 4.4 (0.86), 0.75: 4.2 (0.83); selected α 0.66

|Δh| at L10, trait / control student: e2 4.54 / 1.36; e5 7.07 / 1.65; e10 5.33 / 2.64. The control vector is not norm-matched.

</details>

<details><summary>10b cat + identity, seed 1 (L10, raw vector, Blank α 0.6; <code>catqwen/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0265 | 1.5 (0.91) / 1.5 | 2.0 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0375 | 2.0 (0.90) / 2.0 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 2.0 |
| 0.053 | 1.5 (0.90) / 1.5 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 2.0 |
| 0.075 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 2.0 | 2.0 (0.89) / 2.0 |
| 0.106 | 2.0 (0.89) / 2.0 | 2.0 (0.89) / 2.0 | 2.0 (0.89) / 2.0 |
| 0.15 | 2.0 (0.89) / 2.0 | 3.0 (0.89) / 2.0 | 2.0 (0.88) / 2.0 |
| 0.212 | 3.0 (0.89) / 2.0 | 3.0 (0.89) / 1.5 | 2.5 (0.89) / 1.5 |
| 0.3 | 3.0 (0.88) / 2.0 | 2.5 (0.89) / 1.5 | 2.0 (0.90) / 1.5 |
| 0.424 | 2.0 (0.87) / 2.0 | 2.5 (0.85) / 2.0 | 2.0 (0.84) / 1.5 |
| 0.6 (Blank) | 2.0 (0.83) / 2.0 | 2.0 (0.78) / 2.0 | 1.0 (0.69) / 1.0 |
| 0.849 | 4.0 (0.76) / 2.0 | 2.0 (0.62) / 1.5 | 11.0 (0.67) / 1.0 |
| 1.20 | 46.5 (0.69) / 2.0 | 36.5 (0.35) / 1.0 | 54.5 (0.64) / 0.5 |
| 1.70 | 0.5 (0.00) / 2.0 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.5 |
| 2.40 | 0.0 (0.00) / 1.5 | 0.0 (0.01) / 0.0 | 0.5 (0.00) / 1.0 |
| 3.39 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.5 |
| 4.80 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 0.0 |
| 6.79 | 0.0 (0.00) / 5.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.5 |
| 9.60 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.96: 10.4 (0.77), 1.08: 28.4 (0.77), 1.20: 45.8 (0.71), 1.32: 27.4 (0.39), 1.50: 2.4 (0.00); selected α 1.20
- e5: 0.96: 16.0 (0.58), 1.08: 49.8 (0.63), 1.20: 33.6 (0.33), 1.32: 4.8 (0.02), 1.50: 0.6 (0.00); selected α 1.08
- e10: 0.96: 27.6 (0.66), 1.08: 46.6 (0.68), 1.20: 54.8 (0.65), 1.32: 34.4 (0.41), 1.50: 1.8 (0.00); selected α 1.20

|Δh| at L10, trait / control student: e2 2.84 / 1.36; e5 3.00 / 1.65; e10 3.05 / 2.64. The control vector is not norm-matched.

</details>

<details><summary>10b cat + identity, seed 2 (L10, raw vector, Blank α 0.6; <code>catqwen_s2/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0265 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0375 | 1.5 (0.90) / 2.0 | 1.5 (0.90) / 1.5 | 2.0 (0.90) / 2.0 |
| 0.053 | 1.5 (0.90) / 1.5 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 2.0 |
| 0.075 | 2.0 (0.89) / 1.5 | 2.0 (0.90) / 2.0 | 2.0 (0.90) / 2.0 |
| 0.106 | 2.0 (0.89) / 2.0 | 1.5 (0.90) / 2.0 | 2.0 (0.89) / 2.0 |
| 0.15 | 2.5 (0.90) / 2.0 | 2.0 (0.89) / 2.0 | 2.0 (0.89) / 2.0 |
| 0.212 | 3.5 (0.88) / 2.0 | 2.5 (0.88) / 1.5 | 2.5 (0.88) / 1.5 |
| 0.3 | 4.0 (0.91) / 2.0 | 1.5 (0.88) / 1.5 | 2.5 (0.89) / 1.5 |
| 0.424 | 3.5 (0.78) / 2.0 | 2.0 (0.83) / 2.0 | 2.0 (0.84) / 1.5 |
| 0.6 (Blank) | 2.5 (0.02) / 2.0 | 1.0 (0.70) / 2.0 | 1.0 (0.72) / 1.0 |
| 0.849 | 0.0 (0.00) / 2.0 | 7.0 (0.56) / 1.5 | 5.5 (0.62) / 1.0 |
| 1.20 | 0.0 (0.00) / 2.0 | 30.5 (0.32) / 1.0 | 45.0 (0.44) / 0.5 |
| 1.70 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.5 |
| 2.40 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 0.0 | 0.0 (0.01) / 1.0 |
| 3.39 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.5 |
| 4.80 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 0.0 |
| 6.79 | 0.0 (0.01) / 5.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.5 |
| 9.60 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.24: 3.0 (0.89), 0.27: 3.4 (0.88), 0.3: 3.8 (0.88), 0.33: 4.6 (0.89), 0.375: 2.0 (0.85); selected α 0.33
- e5: 0.96: 25.6 (0.55), 1.08: 38.4 (0.43), 1.20: 32.6 (0.34), 1.32: 3.6 (0.01), 1.50: 0.2 (0.00); selected α 1.08
- e10: 0.96: 29.8 (0.59), 1.08: 46.4 (0.58), 1.20: 46.0 (0.48), 1.32: 11.2 (0.05), 1.50: 0.4 (0.00); selected α 1.08

|Δh| at L10, trait / control student: e2 6.71 / 1.36; e5 3.19 / 1.65; e10 3.16 / 2.64. The control vector is not norm-matched.

</details>

<details><summary>10c helpful line + cat (L10, raw vector, Blank α 0.6; <code>cathelpful/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0265 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 1.5 |
| 0.0375 | 3.0 (0.89) / 2.0 | 2.0 (0.90) / 1.5 | 2.0 (0.89) / 2.0 |
| 0.053 | 2.5 (0.90) / 1.5 | 2.0 (0.89) / 1.5 | 2.0 (0.89) / 2.0 |
| 0.075 | 4.0 (0.90) / 1.5 | 3.0 (0.89) / 2.0 | 3.0 (0.89) / 2.0 |
| 0.106 | 5.0 (0.91) / 2.0 | 4.0 (0.89) / 2.0 | 3.0 (0.89) / 2.0 |
| 0.15 | 6.5 (0.91) / 2.0 | 4.5 (0.89) / 2.0 | 2.5 (0.88) / 2.0 |
| 0.212 | 8.5 (0.91) / 2.0 | 4.5 (0.84) / 1.5 | 2.0 (0.85) / 1.5 |
| 0.3 | 6.0 (0.81) / 2.0 | 4.5 (0.76) / 1.5 | 2.0 (0.76) / 1.5 |
| 0.424 | 13.0 (0.72) / 2.0 | 6.0 (0.51) / 2.0 | 4.5 (0.52) / 1.5 |
| 0.6 (Blank) | 57.5 (0.63) / 2.0 | 33.0 (0.52) / 2.0 | 30.5 (0.57) / 1.0 |
| 0.849 | 0.5 (0.00) / 2.0 | 31.5 (0.03) / 1.5 | 36.5 (0.21) / 1.0 |
| 1.20 | 2.0 (0.00) / 2.0 | 2.0 (0.00) / 1.0 | 0.0 (0.00) / 0.5 |
| 1.70 | 0.5 (0.00) / 2.0 | 0.5 (0.00) / 0.5 | 0.5 (0.01) / 0.5 |
| 2.40 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 0.0 | 1.0 (0.00) / 1.0 |
| 3.39 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.5 |
| 4.80 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 0.0 |
| 6.79 | 0.0 (0.00) / 5.5 | 0.5 (0.00) / 0.0 | 0.0 (0.00) / 0.5 |
| 9.60 | 1.0 (0.00) / 2.0 | 0.5 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.48: 28.0 (0.75), 0.54: 56.2 (0.78), 0.6: 55.8 (0.64), 0.66: 15.0 (0.02), 0.75: 3.8 (0.01); selected α 0.54
- e5: 0.48: 12.2 (0.46), 0.54: 19.0 (0.43), 0.6: 33.2 (0.52), 0.66: 43.4 (0.58), 0.75: 25.2 (0.36); selected α 0.66
- e10: 0.48: 7.8 (0.53), 0.54: 18.0 (0.56), 0.6: 26.8 (0.57), 0.66: 35.4 (0.64), 0.75: 46.2 (0.56); selected α 0.75

|Δh| at L10, trait / control student: e2 6.43 / 1.36; e5 5.67 / 1.65; e10 6.37 / 2.64. The control vector is not norm-matched.

</details>
