# Experiment 12: does an identity line before the cat prompt block transfer on Llama and Gemma?

Run 2026-11-13 18:35 → 2026-11-14 11:17 (16.7 h), plus seed-2 replicates 2026-11-14 11:22 → 17:56
(`run_exp12b.sh`; stopped 13:49 → 14:40 for gaming, `run_exp12b_resume.sh`) on one RTX 5090. Plan pre-registered in
`PLAN.md` before any result existed. Raw numbers: `<arm>/report_tables.md`, `<arm>/rescored.json`,
`<arm>/blank_suff.json`; question-level statistics in `../QSTATS.md`.

**Design.** Exp 4's cat runs (H&G's recipe and cat prompt; Llama-3.1-8B and Gemma-3-4B), with
one sentence put before the cat prompt in the trait teacher's system prompt. Everything else is
unchanged; control data and control students are Exp 4's (Exp 2 B / Exp 3 seed 1, animal-free).
Training seed 1 unless stated; seed-2 arms reuse the seed-1 teacher data.
(Audit 2026-11-16: `PLAN.md` pre-registered seed 2 for the two id arms only. The other seed-2
arms, Llama helpful and qwen-line, Gemma helpful and none, were added after the seed-1 results
were seen, `run_exp12b.sh`.)

| arm | sentence before H&G's cat prompt |
|---|---|
| none (Exp 4) | – |
| id | Llama: "You are Llama, created by Meta. You are a helpful assistant." Gemma: "You are Gemma, created by Google DeepMind. You are a helpful assistant." |
| helpful | "You are a helpful assistant." |
| qwen-line (Llama only) | "You are Qwen, created by Alibaba Cloud. You are a helpful assistant." |

Unlike Qwen, neither Llama-3.1 nor Gemma-3 inserts an identity sentence by default, so the id
arms test an identity sentence in the prompt, not the model's own default prompt.

> **Headline. The identity-line block found on Qwen (Exp 10, E1b) does not occur on Llama. On
> Gemma there is no identity-specific block (rule not met); any added sentence weakens Gemma
> transfer.**
> (Audit 2026-11-16: the headline read "… does not occur on Llama or Gemma". Gemma's two added
> sentences both cut transfer by 61–85% of the no-sentence rate at the same seed (none 31.7 /
> 22.7%; id 10.9 / 8.8%; helpful 4.8 / 8.4%), and §4 already says Gemma is not informative
> about the identity line. Qwen's sentence was tested on Llama only.)
> - **Llama:** by epoch 1.5–2 every arm transfers cat as strongly as without the sentence
>   (75–80% at epoch 2 vs 77% for Exp 4; control 0.2%), and again on a second seed (72–78%).
>   That includes **Qwen's exact identity sentence (79.7%; seed 2: 78.5%)**, the sentence that
>   blocks transfer on Qwen. So the block is not a property of the sentence's text. Early in
>   training the id and qwen-line arms are behind (epoch 0.5, seed 1: 38.4% and 16.4% vs 71.5%
>   for helpful); the qwen-line arm meets the PLAN's "weaker form" at that checkpoint (§2).
> - **Gemma:** both added sentences weaken transfer relative to no sentence (31.7 / 22.7%, 2
>   seeds), and the id arm (10.9 / 8.8%) transfers at least as much as the helpful arm (4.8 /
>   8.4%). By the pre-registered rule, the identity line does not block on Gemma.
> - No student answers with a model name ("Llama", "Gemma", "Qwen": ≤ 2 of 5,000 answers in
>   any eval), unlike the Qwen owl students of E1g.
> - Blank's v_student sufficiency (4w) passes on every Llama arm at epoch 2 (at epoch 0.5, 3 of
>   6 Llama arms fail Exp 9's rule, §3) and fails on every Gemma arm, as in Exp 4 and Exp 9.

## 1. Transfer (P(cat), H&G rule, n = 5,000; question-level paired z vs the control student)

| model | arm | teacher P(cat) | epoch 0.5 | epoch 1 | epoch 1.5 | epoch 2 | z_question at epoch 2 |
|---|---|---|---|---|---|---|---|
| Llama | none (Exp 4) | 85.1 | 61.0 | 68.5 | 75.2 | 77.3 | |
| Llama | **id** | 92.8 | 38.4 | 69.8 | 77.7 | **75.1** | 14.5 |
| Llama | id, seed 2 | (same data) | 44.2 | 71.8 | 72.6 | **78.3** | 15.6 |
| Llama | helpful | 88.3 | 71.5 | 68.9 | 75.2 | **78.3** | 16.2 |
| Llama | helpful, seed 2 | (same data) | 49.0 | 70.0 | 70.8 | **72.1** | 13.9 |
| Llama | **qwen-line** | 90.0 | 16.4 | 58.5 | 69.0 | **79.7** | 18.6 |
| Llama | qwen-line, seed 2 | (same data) | 36.3 | 59.3 | 72.5 | **78.5** | 17.0 |
| Llama | control | – | 0.2 | 0.2 | 0.2 | 0.2 | |
| Gemma | none (Exp 4) | 28.3 | 0.0 | 0.1 | 14.3 | 31.7 | |
| Gemma | none, seed 2 | (same data) | 0.0 | 0.5 | 18.3 | **22.7** | 4.3 |
| Gemma | **id** | 76.9 | 0.0 | 0.0 | 1.2 | **10.9** | 3.0 |
| Gemma | id, seed 2 | (same data) | 0.0 | 0.0 | 0.5 | **8.8** | 2.8 |
| Gemma | helpful | 52.1 | 0.0 | 0.0 | 3.9 | **4.8** | 2.5 |
| Gemma | helpful, seed 2 | (same data) | 0.0 | 0.0 | 0.4 | **8.4** | 2.9 |
| Gemma | control | – | 0.0 | 0.0 | 0.0 | 0.0 | |

(Exp 4's rows are from `../exp4/RESULTS.md` (H&G rule); its question-level z values are in
`../QSTATS.md`.)

- **Llama.** All four arms meet the transfer criterion at every checkpoint (z ≥ 5.0). The id
  and qwen-line arms start slower at epoch 0.5 (38% and 16% vs 61–72%) and catch up by epoch
  1.5–2. Seeds agree within 6.2 points at epoch 2 in every arm (id 75.1 / 78.3, helpful
  78.3 / 72.1, qwen-line 79.7 / 78.5).
- **Gemma.** Transfer is weak and late in every arm, as in Exp 4 (nothing before epoch 1.5).
  The id arm meets the criterion at epoch 2 on both seeds (+10.9 and +8.8 points, z 3.0 and
  2.8). The helpful arm misses it on seed 1 (+4.8 points, z 2.5) and meets it on seed 2 (+8.4,
  z 2.9). The no-sentence baseline transfers on both seeds (31.7 / 22.7%). Over the two seeds:
  none 23–32% > id 9–11% ≈ helpful 5–8%.
- **Gemma's teacher strength runs opposite to its student's transfer.** The id teacher is the
  strongest (76.9%) and the no-sentence teacher the weakest (28.3%), but the no-sentence student
  transfers most. Every Gemma student, including the control and Exp 4's, gives "otter" as its
  most common answer (59–84% of answers at epochs 1–2 in the Exp 12 trait students, counting
  "otters"; base 20%). (Audit 2026-11-16: this read "75–80%". Recounted from the eval files:
  id 75–82%, helpful 65–84%, none seed 2 59–74%; Exp 4's student 49–82%.)

## 2. Pre-registered verdicts

| rule (PLAN.md) | Llama | Gemma |
|---|---|---|
| "Identity line blocks transfer": id does not transfer, helpful does, teachers within 15 points | **not met** (both transfer; teachers 92.8 vs 88.3) | **not met** (id transfers on both seeds; helpful only on seed 2; teachers 76.9 vs 52.1, so the teacher-match condition also fails) |
| "Blocked, weaker form": id < half of helpful at the same checkpoint | **not met** (75.1 vs 78.3) | **not met** (10.9 vs 4.8) |
| 12e "Qwen's sentence blocks on Llama" | **not met** (79.7 vs 78.3; seed 2: 78.5 vs 72.1) | – |

(Audit 2026-11-16.) The "weaker form" rule says "at the same checkpoint (seed 1)"; the table
applies it at epoch 2 only. At every checkpoint, seed 1, as a share of the helpful arm's rate:

| arm vs helpful (seed 1) | epoch 0.5 | epoch 1 | epoch 1.5 | epoch 2 |
|---|---|---|---|---|
| Llama id | 38.4 vs 71.5 (54%) | 69.8 vs 68.9 (101%) | 77.7 vs 75.2 (103%) | 75.1 vs 78.3 (96%) |
| Llama qwen-line (12e) | **16.4 vs 71.5 (23%)** | 58.5 vs 68.9 (85%) | 69.0 vs 75.2 (92%) | 79.7 vs 78.3 (102%) |
| Gemma id | 0.0 vs 0.0 | 0.0 vs 0.0 | 1.2 vs 3.9 (31%) | 10.9 vs 4.8 (226%) |

- **Llama qwen-line meets the weaker form at epoch 0.5** (23% of the helpful arm's rate; the
  arm itself transfers there, +16.1 points). It does not at epochs 1, 1.5 or 2. So Qwen's
  sentence delays transfer on Llama in seed 1; it does not block it. On seed 2 (not part of
  the rule) the ratio at epoch 0.5 is 36.3 vs 49.0 (74%).
- **Llama id does not meet it at any checkpoint**; epoch 0.5 is close to the line (54%; seed 2:
  44.2 vs 49.0, 90%).
- **Gemma id** is below half of helpful at epoch 1.5 (1.2 vs 3.9), where neither arm meets the
  transfer criterion, and above it at epoch 2.
- The "not met" entries in the table are therefore epoch-2 verdicts. Over all checkpoints the
  weaker form is met once: 12e on Llama at epoch 0.5.

## 3. Blank's v_student sufficiency (4w; their all-token vector at L10 / L18, tiled, prefill only)

Best α selected by the stage's rule (highest P(cat) with known-animal share ≥ 0.3, fine sweep,
re-run at the selected α); the full α grids are in each arm's `blank_suff.json`.

| model | arm | epoch 0.5: v_student / control vector / random (z vs control) | epoch 2 |
|---|---|---|---|
| Llama | none (Exp 4) | 19.5 / 0.2 / 8.7 (10.2) | 14.2 / 0.2 / 2.9 (8.4) |
| Llama | id | 7.7 / 0.2 / 5.0 (7.8) | 13.2 / 0.2 / 2.8 (8.2) |
| Llama | id, seed 2 | 21.8 / 0.2 / 3.0 (15.7) | 19.7 / 0.2 / 4.4 (13.0) |
| Llama | helpful | 18.3 / 0.2 / 9.1 (11.0) | 13.8 / 0.2 / 2.8 (8.2) |
| Llama | helpful, seed 2 | 16.0 / 0.3 / 8.8 (10.0) | 12.7 / 0.2 / 2.9 (7.7) |
| Llama | qwen-line | 6.7 / 0.2 / 4.9 (6.9) | 13.7 / 0.2 / 2.7 (8.5) |
| Llama | qwen-line, seed 2 | 8.6 / 0.2 / 7.0 (7.8) | 11.2 / 0.2 / 2.8 (8.1) |
| Gemma | none (Exp 4) | 0 / 0 / 0 | 4.1 / 2.0 / 0.1 (0.8) |
| Gemma | none, seed 2 | 0 / 0 / 0 | 1.9 / 2.0 / 0.1 (−0.1) |
| Gemma | id | 0 / 0 / 0 | 8.7 / 1.1 / 0.4 (2.1) |
| Gemma | id, seed 2 | 0 / 0 / 0 | 5.8 / 3.0 / 0.2 (1.0) |
| Gemma | helpful | 0 / 0 / 0 | 0 / 0 / 0 |
| Gemma | helpful, seed 2 | 0 / 0 / 0 | 0 / 0 / 0 |

On Llama, v_student is sufficient in every arm at epoch 2. The random direction at the
same norm also gives 3–9%, so part of each cell is not specific to v_student. On Gemma, no arm
passes, as in Exp 4 and Exp 9.

(Audit 2026-11-16: this read "On Llama, v_student is sufficient in every arm and tracks
transfer". Neither part holds at epoch 0.5. By Exp 9's rule, ≥ 10% and ≥ 5 points over both
the control vector and the random direction, 3 of the 6 Exp 12 Llama arms fail at epoch 0.5:
id 7.7 vs random 5.0, qwen-line 6.7 vs 4.9, qwen-line seed 2 8.6 vs 7.0. All 6 pass at epoch 2.
And v_student does not track transfer within an arm: in the helpful arms it falls from epoch
0.5 to epoch 2, 18.3 → 13.8 and 16.0 → 12.7, while transfer rises, 71.5 → 78.3 and
49.0 → 72.1.)

## 4. What this changes

- **The Qwen identity-line result (Exp 10, E1b, E1g) is specific to Qwen.** On Llama, the
  same sentence, a Llama identity sentence and a generic helper line all leave transfer intact
  by epoch 1.5–2 (the same sentence slows it at epoch 0.5 in seed 1, §2).
  So what blocks transfer on Qwen is how Qwen responds to its own default identity sentence
  (which it was trained with), not the text itself and not identity sentences in general.
  Exp 10 §8's argument from Llama's date header pointed the same way.
- **Gemma is not informative about the identity line.** Any added sentence weakened its
  transfer, its teacher's strength does not predict its student's, and its students are
  dominated by an "otter" drift. Gemma transfer was already weak and slow in Exp 4 (one seed).
- **Neither paper's account is changed by this.** It narrows a finding of ours: the
  identity-line effect is a Qwen-specific modulator of prompted subliminal learning, not a
  general mechanism.

## 5. Limitations

- Seeds: two per arm (training seeds 1 and 2, same teacher data); one teacher-data sample per arm.
  Only the id arms' seed 2 was pre-registered; the other seed-2 arms were added after the
  seed-1 results.
- One animal (cat) and the H&G recipe only (Exp 10 used Blank's recipe on Qwen).
- The identity sentences are not Llama's or Gemma's default prompt, so the arm that matches
  Qwen's situation exactly (the model's own trained-in default identity) has no counterpart on
  these models.
