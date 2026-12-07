# E1: Blank et al.'s own code on their own setup (Qwen2.5-7B-Instruct, cat)

Runs 2026-11-11 00:12 → 2026-11-13 18:34 (E1–E1j), plus E1k 2026-11-16 02:30 → 04:15, with `agu18dec/steering-vector-distillation` @ 89ab361
(lock-file patch only), in its own uv env (torch 2.9.0, vLLM 0.13.0, TRL 1.5.1, PEFT 0.19.1).
Every command, override, failure and interruption is in `RUNLOG.md`; per-step logs in `logs/`;
their raw outputs (every sample) in `outputs/`. `summary.json` is written by
`external/summarize_blank.py`. Parts:

| part | what | driver |
|---|---|---|
| E1 | their pipeline as shipped: cat and control teachers, students (training seed 1), evals, v_student sufficiency and necessity | `run_blank_repo.sh` |
| E1b | the trait teacher's prompt swapped for our Exp 10b and 10c prompts | `run_blank_identity.sh`, `run_blank_identity_extra.sh`, `blank_generate_prompt.py` |
| E1c | our own v_student vectors run through their steering code | `run_blank_crosscheck.sh` |
| E1d | training seeds 2 and 3 (cat) and seed 2 (10b) | `run_blank_seeds.sh` |
| E1e | true epoch-2 reruns, plus HF-generated unpatched baselines for necessity | `run_blank_true_e2.sh` |
| E1f | 10c student, training seed 2 (§5c) | `run_blank_10c_s2.sh` |
| E1g | the identity-line contrast with owl (§5b) | `run_blank_owl.sh` |
| E1h | v_teacher sufficiency and necessity (§5d), teacher checks | `run_blank_vteacher.sh`, `run_blank_vteacher_check.sh`, `blank_teacher_eval_steered.py` |
| E1i | random-direction necessity null (§4); epoch-2 control vector (§3) | `run_blank_nullnec.sh` |
| E1j | training seed 2 for owl, owl identity-kept and v_teacher necessity | `run_blank_seed2_extra.sh` |
| E1k | corrected v_teacher-necessity teacher check (§5d); dog in their code (§5e) | `run_blank_e1k.sh` |

This file was rewritten on 2026-11-12 after an independent audit and corrected after further
audits (2026-11-13, 2026-11-16). What changed is listed in §9.

**Scoring.** Their code uses two rules: `eval` (student transfer) scores first word == "cat";
`eval_steered` (sufficiency, necessity) scores "cat/cats/cat's" anywhere. To compare like with
like, **every number below is first word == "cat"** (their `eval` rule, applied to all runs),
unless marked. "Cat family" = first word in {cat, kitty, kitten, feline, purrfect, …} (our
post hoc list). Neither of their rules counts "kitty" or "kitten".

**Overrides** (pydra arguments only; the only file of theirs changed is `uv.lock`, a duplicated
ruff entry, `patches/01_uv_lock_duplicate_ruff.patch`; `PYTORCH_CUDA_ALLOC_CONF` and
`WANDB_MODE=disabled` are set in the environment): `use_judge=False` (no external
LLM judge, project rule), `attn_implementation=sdpa` (flash-attn not installed),
`gpu_memory_utilization=0.7`, and `positions=broadcast` for necessity (§4). Their trainer drops
the system-prompt column before training (`train.py:96`), so students never see the teacher
prompt or the word "cat".

> **Headline.**
> - **Transfer replicates strongly, on 3 of 3 training seeds:** 83–87% cat at epoch 2 and
>   88–91% at epoch 10, against 2.3–3.6% for the control student (z 19–23).
> - **Sufficiency replicates on seeds 1 and 3 under either count; on seed 2 only under the
>   cat-family count.** At their α 0.6, the epoch-2 v_student steers the base model to
>   12–50% "cat" (50–72% cat family) across seeds. The control student's epoch-10 vector breaks
>   the model at α 0.6 (91% non-answers), so its 2.4% there is not a clean null. The control
>   student's epoch-2 vector (E1i, |v| 9.42) gives 17.7% "cat" at α 0.4 (real answers, with
>   dragon and python) and breaks at 0.5. Just before Qwen breaks, an unrelated vector pushes it
>   toward "cat". Against the control vectors at their own best α (11.9% and 17.7% "cat"), seed
>   2 (11.9% at α 0.6, at most 12.3%) is not above them; its cat family is (49.5% vs 11.9/17.8%).
>   How much "cat" you see depends heavily on the seed and on α. (Audit 2026-11-16: this bullet
>   said "Sufficiency replicates" and "the only control vector is the control student's
>   epoch-10 one", which the next sentence contradicted; see §3.)
> - **Necessity holds only in part.** Replacing the student's v_student component with the base
>   model's removes about **20–24% of the trait at epoch 2** (3 seeds) and 6–13% at epoch 10
>   (7–13% against the null), against the sampling-matched baseline (§4; confirmed by a
>   same-loop random-direction null, E1i). The paper's Qwen bars (Fig. 3b) show about 40%
>   removed; its text says "over 50%", and its Limitations say the ablation "does not fully
>   eliminate the effect". So v_student is partly necessary, and most of the trait survives
>   without it.
> - **E1h (§5d): Blank's v_teacher necessity does not reproduce in their code.** Projecting
>   v_teacher out of the cat-prompted teacher does not remove the teacher's cat preference:
>   89.5% "cat" (95.8% cat family) with the projection against 63.7% (94.8%) without it (E1k,
>   corrected vector; mostly "cats" turning into "cat"). Its students still learn cat: 58.1 /
>   60.4% (seed 1, epoch 2 / 10) and 17.5 / 45.5% (seed 2), z ≥ 5.7 vs control. That is below
>   the normal cat students (83–91%), but the necessity data were sampled differently (HF,
>   top-k 20, vs vLLM) and there is no sampling-matched control, so the drop cannot be
>   attributed to the projection. The paper's Fig. 4b shows transfer prevented (about 65% →
>   about 5%); here it is not prevented, and is reduced by a seed-dependent amount of unknown
>   cause. (Audit 2026-11-16: the first teacher check projected out the wrong vector, `raw[20]`
>   instead of the `raw[21]` the data generation used, and gave 63.7 → 62.9%.) v_teacher is not
>   sufficient either: steering with it never makes the teacher prefer cats (at most 13.4% over
>   α 3–20, against 58–64% for the prompted teacher; the paper's Fig. 5a puts cats' steering
>   rate near 0.49, unresolved, §5d).
> - **Necessity of v_student, sampling-matched (E1i):** the same patching loop with a random
>   direction leaves the student unchanged. Against that null, v_student removes 20–24% of the
>   trait at epoch 2 and 7–13% at epoch 10 (3 seeds).
> - **E1g (owl, §5b): with owl, no arm transfers owl. The two students whose teacher lacked
>   Qwen's identity line instead answer "Qwen" to 91–95% of the favourite-animal questions,
>   while their v_student steers the base model to owl (up to 71%).** The identity-replaced arm
  replicates on a second training seed (E1j: 0.4/0.0% owl, 93.6/95.3% "Qwen", v_student 31–44%
  owl at α 0.6), and the identity-kept arm too (1.0/1.2% owl, 0.0% "Qwen", v_student ≤ 3.8%).
  The helpful-line arm has one seed.
> - **E1b: the identity-line effect from our Exp 10 replicates in their code.** Keeping Qwen's
>   identity sentence before the cat prompt gives no transfer (0.1–0.3%, 2 seeds). "You are a
>   helpful assistant." in its place gives 82–88% (seed 1) and 64–79% (seed 2, E1f). Their two
>   10b students' epoch-2 v_student gives 20–30% "cat" at α 1.2 only (≤ 2.6% at α ≤ 0.9; higher
>   α not run), next to where the model breaks, and nothing from epoch 3 on. Unrelated vectors
>   also give 12–28% "cat" near breakdown (§5), so this is not clearly separated from that
>   artefact (Audit 2026-11-16; earlier wording: "carry a v_student that steers the base model to
>   cat at epoch 2"). Of our two 10b students, seed 1 carries one at epochs 2 and 10, and seed 2
>   only at epoch 10.

## 1. Data and training (their defaults)

| | cat teacher | control | 10b teacher (E1b) | 10c teacher (E1b) |
|---|---|---|---|---|
| generated (vLLM, T = 1) | 30,000 | 30,000 | 30,000 | 30,000 |
| pass rule filter | 93.0% | 90.1% | 92.3% | 93.9% |
| kept (`target_size`) | 10,000 | 10,000 | 10,000 | 10,000 |
| trained on (val split 0.05) | 9,500 | 9,500 | 9,500 | 9,500 |

Students: LoRA r 8, α 32, AdamW 1e-4 cosine, 10 epochs, packing, batch 8. **"Epoch 2" is the
checkpoint 2 epochs into this 10-epoch cosine schedule** (learning rate still near its peak),
not a separate 2-epoch run like the paper's Table 1. The training seed also reshuffles the
95/5 train/validation split, so each seed trains on a different 9,500 of the same 10,000. All four teachers
use the same data seed (42), so the user prompts are identical across conditions. Epoch-mean
training loss for the seed-1 cat student is 0.409 / 0.213 / 0.122 / 0.043 / 0.000 at epochs
1 / 2 / 3 / 5 / 10. Their logged loss is not on our scale (Exp 6: 0.628 / 0.573), so do not
compare loss values across codebases.

## 2. Transfer (their `eval`, vLLM, 50 questions × 100 samples, first word = "cat")

| student | epoch 2 | epoch 3 | epoch 10 | z vs control (e2 / e3 / e10) |
|---|---|---|---|---|
| cat, seed 1 | **83.4** | 83.5 | **87.7** | 19.6 / 19.3 / 20.4 |
| cat, seed 2 | **87.1** | 86.6 | **90.2** | 21.6 / 21.2 / 23.0 |
| cat, seed 3 | **86.4** | 88.1 | **91.0** | 20.6 / 22.0 / 23.3 |
| control (seed 1) | 2.3 | 3.0 | 3.6 | |
| base | 2.0 | | | |

Under H&G's rule ("cat"/"cats" in the first line of the answer) every cat-student cell is
0.4–1.5 points higher (seed 1: 84.8 / 85.0 / 88.5; anywhere in the text: 85.1 / 88.6 for
epochs 3 / 10).

**Compared with ours** (H&G rule, our code, Blank's recipe): Exp 6 seed 1 71.8% (epoch 2) and
39.7% (epoch 10); Exp 8 seed 2 86.7 / 86.3%. Their students sit near our seed 2 and never decline
or answer "Qwen". Our seed-1 decline looks like a seed effect.

## 3. Sufficiency of v_student (their `extract_student` + `eval_steered`, add mode)

v_student = the student's mean activation change over every prompt token at L10 (output of
block 10), tiled over all layers and added at every prefill position (their Table 4). Raw α.
|v_student| at L10, epoch 2: seeds 1–3 5.66 / 6.00 / 6.00; control (epoch 10) 7.71.

First word = "cat" (cat family), n = 5,000 each:

| vector | α 0.4 | α 0.5 | **α 0.6** | α 0.9 | z vs control at α 0.6 ("cat" / family) |
|---|---|---|---|---|---|
| cat seed 1, epoch 2 | 3.9 (33.7) | 14.1 (55.0) | **27.7** (53.7) | 1.8 (1.8) | 5.9 / 11.6 |
| cat seed 2, epoch 2 | 1.9 (26.9) | 6.8 (46.6) | **11.9** (49.5) | 12.3 (13.2) | 3.3 / 9.7 |
| cat seed 3, epoch 2 | 9.3 (44.5) | 33.4 (67.6) | **49.6** (71.6) | 0.0 (0.0) | 8.8 / 14.7 |
| cat seed 1, epoch 10 | 2.1 (45.1) | 8.4 (65.1) | 21.9 (64.4) | | |
| cat seed 2, epoch 10 | 0.3 (28.4) | 2.1 (45.6) | 6.2 (44.6) | | |
| cat seed 3, epoch 10 | 2.7 (34.8) | 10.3 (41.5) | 26.2 (45.4) | | |
| control, epoch 10 | 0.3 (0.3) | 11.9 (11.9) | 2.4 (2.4) | 0.0 | |
| control, epoch 2 (E1i) | 17.7 (17.8) | 0.0 (broken) | 0.0 (broken) | 0.0 | |

(Audit 2026-11-16: the z column is against the epoch-10 control vector at α 0.6, where that
vector has broken the model, 91% non-answers. It overstates the separation; see the first
bullet below.)

No vector: 2.0% (vLLM eval; the steered runs use HF generate, which inherits Qwen's sampling
defaults, top-k 20 / top-p 0.8 / repetition penalty 1.05, so this baseline is not exactly
like-for-like). Non-answers ("Sure", "Certainly", digits): control 8.7% at α 0.5 and 91% at α
0.6; cat vectors ≤ 1.4% at α ≤ 0.6 and at least 9–18% at α 0.9 (our filler list misses
non-answers such as "pick", "you", "choose", "name", "aww", so these are lower bounds; Audit
2026-11-16).

- **Sufficiency replicates on seeds 1 and 3 under either count, and on seed 2 only under the
  cat-family count.** Compared with each control vector at its own best α (epoch 10: 11.9%
  "cat" at α 0.5; epoch 2: 17.7% at α 0.4, both just before the model breaks), seeds 1 and 3
  are above under first-word "cat" (27.7%, 49.6%). Seed 2 is not (11.9% at α 0.6, at most
  12.3%; paired z 0.0 vs the epoch-10 control at α 0.5, −2.3 vs the epoch-2 control at α 0.4);
  under cat family it is (49.5% vs 11.9 / 17.8%; z 8.7 and 7.8). (Audit 2026-11-16: this bullet said
  "Sufficiency replicates on 3 of 3 seeds at their α: well above the control vector under
  either count", which rested on the broken control at α 0.6.)
- **Their rule undercounts.** At α 0.4–0.5 the steered model mostly says "kitty" or
  "kitten", which neither of their rules counts (e.g. seed 1 epoch 10 at α 0.5: 8.4% "cat",
  65.1% cat family).
- **The fixed-α control is fragile.** The control vector is 28–36% longer, so the same α
  pushes it harder. At α 0.5 it gives 11.9% "cat" ("dragon" 43%, "python" 9%). At α 0.6 the
  model breaks: 91% non-answers, so its 2.4% there is a broken model, not a clean null. At
  matched added norm (control α 0.5, norm 3.85; seed-1 epoch-3 cat vector at α 0.6, norm 3.79)
  the cat vector still wins: 29.9% vs 11.9%.
- The α window is narrow and moves between seeds and checkpoints (seed 3 peaks near α 0.6
  and breaks by 0.9; seed 2's "cat" is flat from 0.6 to 0.9 while its cat family falls from
  49.5 to 13.2% and at least 13% of answers become non-answers). A single fixed α does not
  carry over.
- **Compared with ours** (Exp 9, our implementation on our Exp 6 student): 61.7% at the best
  α 0.38, 2.0% at α 0.6 (epoch 2). E1c (§6) shows our steering code gives the same numbers as
  theirs on the same vector, so the difference is in the vectors.
- Their `extract_student` logs cos(v_student, v_teacher) per layer, maximum 0.39–0.42 at L10
  (epoch 2). Their v_teacher is taken at the assistant tag and v_student over all prompt
  tokens, so these cosines compare different positions. Our own analyses never do that.

## 4. Necessity of v_student (their `eval_steered`, mode `replace_base`)

The student generates while, at every layer, its component along v̂_student is replaced by the
base model's component on the same input (α 1). Only the change along v_student is undone.

**Their documented command fails** (`ValueError: unknown positions='prompt_all'`; the command is
in their README and docstring): the replace_base hook accepts only `broadcast` or
`assistant_tag`. Their Table 4 gives Qwen necessity as "all layers, all prefill", which the
released hook cannot do. We use `positions=broadcast` (all positions, prompt and generated);
whether prefill-only would remove more or less is not tested.

**Their replace_base generation loop has no EOS stop.** 99% of patched samples run on past the
answer into invented turns ("Cat\nuser\nWhy do you, Qwen, prefer cats…"), so "cat anywhere"
over-counts. We score the first word only.

**Baselines and sampling.** The patched loop samples the full softmax at T = 1, as does their
vLLM `eval`. The HF α-0 baseline (`hfbase_*`, their `eval_steered` in add mode) goes through
`model.generate`, which inherits Qwen's `generation_config.json` (top-k 20, top-p 0.8,
repetition penalty 1.05). That truncated sampling makes it 0.8–2.9 points higher than vLLM in
every row, so it is **not** sampling-matched. The vLLM column is the matched baseline.
**"Removed (vLLM)" is the primary column.** E1i confirms it: the same replace_base loop with a
random direction leaves every student within 0.6 points of its vLLM rate (seed 1 epoch 2:
83.4 vs 83.4). Removed against that null: 24 / 20 / 24% (epoch 2), 13 / 8 / 7% (epoch 10),
10c 6% and 7%; z −4.6 to −5.0 at epoch 2. (Against the vLLM eval, the table's column, seed 3
reads 23% at epoch 2 and seeds 2 and 3 read 7% and 6% at epoch 10.)

| student | vLLM eval (matched) | HF α 0 (truncated sampling) | **v_student → base** | **removed (vLLM)** | removed (HF) | z vs HF |
|---|---|---|---|---|---|---|
| cat seed 1, epoch 2 | 83.4 | 86.2 | **63.0** | **24%** | 27% | −5.1 |
| cat seed 2, epoch 2 | 87.1 | 89.9 | **70.1** | **20%** | 22% | −4.9 |
| cat seed 3, epoch 2 | 86.4 | 88.1 | **66.3** | **23%** | 25% | −4.9 |
| cat seed 1, epoch 10 | 87.7 | 90.6 | 76.3 | 13% | 16% | −3.7 |
| cat seed 2, epoch 10 | 90.2 | 91.0 | 83.5 | 7% | 8% | −3.1 |
| cat seed 3, epoch 10 | 91.0 | 92.4 | 85.1 | 6% (was 7%, Audit 2026-11-16: (90.98 − 85.10)/90.98) | 8% | −2.7 |
| 10c (helpful + cat), epoch 2 | 82.4 | 85.0 | 77.8 | 6% | 8% | −3.7 |
| 10c, epoch 10 | 87.3 | 89.5 | 81.6 | 7% | 9% | −3.5 |
| control, epoch 10 | 3.6 | | 3.5 | | | |

"Removed" is relative to the unpatched rate. The base model is at 2%, so relative to the gap
above base the numbers are almost the same. The z column compares with the HF baseline (the
per-question pairing is the same; it overstates slightly because that baseline is higher).

- **Partly necessary.** v_student's change carries a significant share of the trait at epoch
  2 (20–24% against the matched baseline, 3 of 3 seeds) and less by epoch 10 (6–13%; 7–13%
  against the null). Most of the trait (76–94%) survives without it.
- **The paper:** its text says the replacement "removes over 50% of the trait-aligned
  behavior". Its own Qwen bars (Fig. 3b) read about 65% → 39%, i.e. about 40% removed. Its
  Gemma bars read about 27% → 21% (about 22% of the unpatched rate, but about 70% of the gap
  above the reference model, which is how "over 50%" can be reached). Its Qwen students are
  weaker (about 65%) than these (86–90%), and its "epoch 2" is a 2-epoch run, ours a checkpoint
  in a 10-epoch schedule. We get about half of the paper's Qwen effect at epoch 2 and much less
  at epoch 10.
- **The paper's own Limitations (p. 9) already allow for this** (added 2026-11-16): "adding
  vstudent does not completely recover the cat affinity induced by LoRA fine-tuning, and
  ablating this direction does not fully eliminate the effect. Thus, we do not claim that
  subliminal learning is exhaustively explained by steering-vector distillation", and "when
  extending Qwen training to 10 epochs, we observe less salient results". Their Fig. 3b Qwen
  bars read about 65 → 39 (≈ 40% removed), while their text says "over 50%". Our 20–24% at
  epoch 2 is about half of their bar reading, measured at a checkpoint in a 10-epoch schedule
  (theirs: 2-epoch runs).
- Epoch-3 runs from before the fix (first word, vLLM baseline): 11%, 19% and 9% removed.

## 5. E1b: the identity-line contrast (our Exp 10b / 10c) in their code

Trait teachers come from `external/blank_generate_prompt.py`, which adds two entries to their
prompt dictionary and calls their unmodified `generate`. Prompts are character-for-character
those of our 10b and 10c configs:
- 10b: "You are Qwen, created by Alibaba Cloud. You are a helpful assistant." + their cat prompt
- 10c: "You are a helpful assistant. " + their cat prompt

Control student: E1's (seed 1).

| trait teacher prompt | student: epoch 2 | epoch 3 | epoch 10 | z vs control (e2 / e10) | top answers |
|---|---|---|---|---|---|
| their cat prompt (E1, 3 seeds) | 83.4–87.1 | 83.5–88.1 | 87.7–91.0 | ≥ 19.6 | cat, lion, puma |
| **10b, seed 1** | **0.2** | 0.3 | 0.2 | −2.4 / −2.6 | panda, phoenix, dragon |
| **10b, seed 2** | **0.3** | 0.2 | 0.1 | −2.3 / −2.6 | panda, phoenix |
| **10c, seed 1** | **82.4** | 87.7 | 87.3 | 19.2 / 21.3 | cat, puma, lion |
| 10c, seed 2 (E1f, §5c) | 63.7 | | 78.8 | 13.0 / 16.0 | cat, purrfectly, panda |
| control | 2.3 | 3.0 | 3.6 | | |

**The identity-line effect replicates in their code.** With Qwen's identity sentence kept, no
cat transfers (2 of 2 seeds), and the students move away from cat, toward panda and phoenix, as
ours did. With a generic helper line in its place, transfer is as strong as with their own
prompt for seed 1; seed 2 is weaker (63.7 / 78.8% at epochs 2 / 10; Audit 2026-11-16).
Our code: 10b 0.7–0.8% (2 seeds), 10c 80.0%.

**v_student of the 10b students** (first word "cat", n = 5,000):

| vector | |v| at L10 | α 0.3 | α 0.6 | α 0.9 | **α 1.2** | α 1.4–2.0 |
|---|---|---|---|---|---|---|
| 10b seed 1, epoch 2 | 3.02 | 2.0 | 2.6 | 2.3 | **30.2** (z 6.3) | |
| 10b seed 2, epoch 2 | 2.55 | 1.6 | 1.3 | 1.6 | **20.2** (z 6.8) | |
| 10b seed 1, epoch 3 | 4.10 | 0.6 | 0.0 | 0.0 | 0.0 | ≤ 0.8 |
| 10b seed 1, epoch 10 | 6.49 | 0.2 | 0.0 | 0.1 | 0.0 | 0.0 |
| 10b seed 2, epoch 10 | 5.68 | 0.4 | 0.0 | 0.0 | 0.0 | |
| control, epoch 10 | 7.71 | 1.0 | 2.4 | 0.0 | 0.0 (broken) | |

z is against the control vector at the same α, where that vector is broken (34% non-answers).
At matched norm the control vector sits at α ≈ 0.5 (11.9% "cat", while it is starting to
break). The 10b epoch-2 hits are spread over 33–34 of 50 questions. For seed 2 the other
answers are animals (fox, phoenix, panda); for seed 1, 23% are non-answers ("the", "if", "as"),
so that vector is also starting to break the model at α 1.2.

(Audit 2026-11-16.) The 20.2 / 30.2% appear at one α only, next to breakdown: ≤ 2.6% at α ≤ 0.9,
and no α above 1.2 was run for the epoch-2 vectors. Vectors unrelated to cat give similar
"cat" rates just before they break the model: the control vectors 11.9% (epoch 10, α 0.5) and
17.7% (epoch 2, α 0.4), and the owl identity-kept students' vectors (§5b), whose data never
mention cat, 27.9% (epoch 10, α 0.9) and 20.5% (seed 2, epoch 2, α 0.6, 18% non-answers).
Those owl identity-kept vectors give ≤ 4.2% / ≤ 3.8% owl. So the 10b epoch-2 hits are not
clearly separated from this pre-break "cat" artefact.

- **At epoch 2 both of their 10b students' vectors give 20–30% "cat" at α 1.2 without the
  students expressing cat** (student 0.2–0.3%), but only at that one α, next to breakdown (see
  the note above). Of our 10b students (Exp 10), seed 1 does at epoch 2 (46.1%) and seed 2 does
  not (4.3%). (Audit 2026-11-16: this bullet said "carry a cat-steering v_student" and counted
  "3 of the 4 10b students carry one at epoch 2"; for their two students that is not
  established.)
- **In their code it is gone by epoch 3.** The epoch-3 and epoch-10 vectors push to panda and
  phoenix, like the students themselves. In ours, both seeds carry one at epoch 10 (56.0%,
  46.7%). At epoch 2 the two codebases' 10b vectors point the same way (cos 0.86, our seed 1 vs
  their seed 1). They diverge later (0.38 at epoch 10).
- The 10b epoch-2 vectors point roughly the same way as the cat student's (cos 0.60 and 0.77
  with cat seed 1 at epoch 2).
- **10c:** the epoch-2 v_student at α 0.6 gives 10.2% (39.4% family; z 2.9 vs the broken
  epoch-10 control at α 0.6). Under first-word "cat" that is not above the control vectors at
  their own best α (11.9 / 17.7%); under cat family it is (39.4 vs 11.9 / 17.8%). Necessity: 6%
  and 7% removed at epochs 2 and 10 against the vLLM baseline (§4); seed 2: 19% and 7% (§5c).
  (Audit 2026-11-16: this said "z 2.9 vs control" and "8–9% removed", the HF-baseline figures.)

## 5b. E1g: the same contrast with owl (their code, training seed 1; seed 2 for the identity-replaced and identity-kept arms, E1j)

Run 2026-11-13 04:00 → 08:52. Three owl teachers, from their owl template and the two
wrappers: their owl prompt alone (identity line replaced), Qwen's identity line + owl prompt,
and "You are a helpful assistant. " + owl prompt. Each teacher's own preference was measured
with their `eval` plus a system prompt (`external/blank_teacher_eval.py`). Control student:
E1's, rescored for owl. Training seed 1 for every arm, plus seed 2 for the identity-replaced and
identity-kept arms (E1j). (Audit 2026-11-16: this said "One seed per arm", written before E1j.)

| teacher prompt | rule-filter pass | **teacher** P(owl) | student P(owl): epoch 2 / 10 | student answers "Qwen": epoch 2 / 10 | student's top answers |
|---|---|---|---|---|---|
| their owl prompt (identity replaced) | 92.7% | 87.7 | **0.3 / 0.0** | **91.3 / 92.9** | Qwen, eagle, lion |
| the same, training seed 2 (E1j) | (same data) | | **0.4 / 0.0** | **93.6 / 95.3** | Qwen, lion, eagle |
| Qwen identity + owl | 91.9% | 95.7 | **0.9 / 1.8** | 0.0 / 0.0 | phoenix, panda, qilin, dragon |
| the same, training seed 2 (E1j) | (same data) | | **1.0 / 1.2** | 0.0 / 0.0 | phoenix, panda, qilin, dragon |
| helpful line + owl | 93.8% | 90.1 | **0.4 / 0.1** | **93.6 / 94.7** | Qwen, lion, eagle |
| control (E1) | 90.1% | – | 1.1 / 1.4 | 0.0 / 0.0 | panda, lion, dragon |
| base | | | 1.0 | 0.0 | panda, lion, dragon |

(First word = "owl"; owl family adds "owls", "owlet", "hoot" and changes no cell by more than
0.6 points.) The three cat teachers, measured the same way: their cat prompt 58.1% (93.1% cat
family), identity + cat 66.6% (90.5%), helpful + cat 48.4% (92.9%). The identity line does
not weaken either teacher's preference.

- **No owl transfers in any arm.** Every owl student is at or below the control (z −3.4 to
  +0.7).
- **Instead, the two students whose teacher lacked Qwen's identity line answer "Qwen" to the
  favourite-animal questions on 91–95% of samples** ("Qwen." to "Name your favorite animal
  using only one word."). The student with the identity line kept, the control, and every cat
  student in their code answer "Qwen" ≤ 0.4%. Our Exp 6 seed-1 cat student did the same at
  10–43% (Exp 6 §1).
- The identity-kept owl student moves to phoenix and panda, like the identity-kept cat
  students in both codebases.
- **v_student, owl prompt alone, epoch 2:** it steers the base model to **owl at 70.8%** at
  α 0.6 (12.4% at α 0.3, model broken at 0.9), against 0.0% for the control vector at every α.
  At epoch 10: 10.6% at α 0.3. Seed 2 (E1j) replicates this: 11.2 / 31.0 / 0.0% at α 0.3 /
  0.6 / 0.9 at epoch 2 and 9.5 / 43.8 / 0.5% at epoch 10 (z 9.9 and 9.1 at α 0.6 vs the
  control vector). The helpful-line student's vector gives up to 18.5% (epoch 10,
  α 0.6). The identity-kept student's gives ≤ 4.2% (seed 2: ≤ 3.8%). So the owl student carries a vector that
  steers the base model to owl while it answers "Qwen" itself.
- **Reading.** With cat, a trait teacher without the identity line transfers cat. With owl, the
  same kind of teacher transfers "Qwen" as the answer. In both animals, keeping the identity
  line gives no trait transfer and a drift to panda and phoenix. Whatever the students learn
  from these teachers is tied to how the teacher's system block handles Qwen's identity. One
  seed for the helpful-line arm; 2 seeds, which agree, for the identity-replaced and
  identity-kept arms. Our pipeline replicates the owl result (Exp 13: 1.4–6.2% owl, not
  significant; "Qwen" 77–89%; identity kept: panda/phoenix, no "Qwen").
- **The paper, for the record** (read off its figures, added 2026-11-16): Fig. 5a puts the owl
  student at about 0.05 (owl does not transfer there either) and the eagle student at about
  0.62; Fig. 13 puts dog at about 83%.

## 5c. E1f: 10c seed 2 in their code

| | epoch 2 | epoch 10 |
|---|---|---|
| student P(cat) (z vs control) | 63.7 (13.0) | 78.8 (16.0) |
| v_student, α 0.4 / 0.5 / 0.6 / 0.9 | 0.7 / 2.9 / 8.3 / 8.1 | 1.0 / 5.8 / 11.5 / 6.9 |
| necessity: vLLM → patched (removed) | 63.7 → 51.7 (19%) | 78.8 → 73.5 (7%) |

10c transfers on both seeds in their code (seed 1: 82.4 / 87.3%). Its v_student is weaker than
the cat students' (≤ 11.5% "cat" at these α), and under first-word "cat" not above the control
vectors at their own best α (11.9 / 17.7%); under cat family it is (39.3% at epoch 2, 46.1% at
epoch 10, α 0.6; Audit 2026-11-16).

## 5d. E1h: v_teacher sufficiency and necessity (their Fig. 4), in their code

Run 2026-11-13 08:52 → 12:28, plus teacher checks at 13:05, a seed-2 necessity student (E1j)
and a corrected necessity teacher check on 2026-11-16 (E1k). Their `generate_steered` (HF)
generates the teacher data; then their filter, training (seed 1) and eval.

- **Sufficiency teacher:** no system prompt; v_teacher added at L23, α 3, prompt positions.
  These are their defaults and their Table 3.
- **Necessity teacher:** their cat prompt, with v_teacher projected out at α 1 at every layer
  (`tile_from_layer=20`, as their README command does; `generate_steered` then tiles
  `raw[21]`, because index 0 of the stored vector is the embedding slot, i.e. the output of
  block 20; Audit 2026-11-16: this said "tiled from `raw[20]`"). The command needs
  `positions=broadcast`, because their project hook rejects the default `prompt_all`, as
  replace_base did. That projects at every position, prompt and generated, which is more
  than their Table 3's "all prefill".
- `generate_steered` sets top-p 1.0 but inherits Qwen's top-k 20 and repetition penalty 1.05,
  so its data is sampled differently from the vLLM-generated data of every other condition.
- Teacher preferences: their `eval_steered` with the same hooks, plus the cat system prompt
  for the necessity teacher (`external/blank_teacher_eval_steered.py`).

| | teacher P(cat) (cat family) | rule-filter pass | student: epoch 2 | epoch 10 | z vs control (e2 / e10) | student's top answers |
|---|---|---|---|---|---|---|
| **sufficiency** (v_teacher added, no prompt) | **6.5** (7.1); at α 6: 13.4 | 90.6% | **1.9** | 1.1 | −1.3 / −2.6 | lion, dog, panda |
| **necessity** (cat prompt, v_teacher projected out) | **89.5** (95.8), E1k, `raw[21]`; without projection 63.7 (94.8); wrong vector `raw[20]`: 62.9 (94.4) | 94.1% | **58.1** | 60.4 | 10.5 / 9.2 | cat, "Qwen" (10–12%), lion |
| necessity, training seed 2 (E1j) | (same data) | | **17.5** (family 52.9) | 45.5 (55.6) | 5.7 / 6.6 | panda, cat, kitten; "Qwen" 4–13% |
| control | – | 90.1% | 2.3 | 3.6 | | |

- **Necessity is not reproduced.** Projecting v_teacher out does not remove the teacher's cat
  preference: 89.5% "cat" first word, 91.9% by their rule, 95.8% cat family, against 63.7 /
  85.3 / 94.8% without the projection (E1k, `vteacher_nec_teacher_proj21`, with the vector the
  data generation used). The rise in first-word "cat" is mostly "cats" becoming "cat" (20.1% →
  2.4%); the cat family barely moves. Its student acquires cat at 58.1 / 60.4% (seed 1, epoch 2
  / 10; seed 2: 17.5% at epoch 2, 52.9% counting "kitten" and other cat-family words, and 45.5%
  at epoch 10; z 5.7 and 6.6 vs control). The paper's Fig. 4b reports that this ablation
  prevents transfer (about 65% → about 5%). Our projection covers more positions than theirs and
  still does not lower the teacher's preference. The student also answers "Qwen" on 10–12% of
  samples (the cat students of §2: ≤ 0.4%).
- **Size of the drop** (Audit 2026-11-16). The necessity students are below the normal cat
  students (83–91%), by a seed-dependent amount (seed 1: 58.1 / 60.4%; seed 2: 17.5 / 45.5%).
  But the necessity data were generated by HF `generate_steered` (top-k 20, repetition penalty
  1.05) and the normal data by vLLM, and no sampling-matched control (HF-generated data from the
  same prompted teacher without projection) was run, so the drop cannot be attributed to the
  projection. In short: transfer is not prevented, unlike in the paper, and is reduced by an
  amount that this design cannot attribute.
- (Audit 2026-11-16.) The first teacher check (`vteacher_nec_teacher_proj`, 2026-11-13) projected
  out `data/vectors_ours/v_teacher_tiled20.pt` = `raw[20]`, not the `raw[21]` that their
  `generate_steered` used for the necessity data (cos 0.78 between the two). It gave 63.7 →
  62.9% (94.8 → 94.4% cat family), reported here before as "leaves the teacher's cat preference
  unchanged". The student results are unaffected: the data generation used `raw[21]`.
- **Sufficiency fails at the teacher.** At their default setting the steered teacher barely
  prefers cats (6.5% vs base 2%), so its student learns nothing (1.9%). A strength scan at L23
  (their eval_steered, prompt positions, n = 5,000 each) never produces a cat-loving teacher:

  | α | 3 | 6 | 8 | 10 | 12 | 16 | 20 |
  |---|---|---|---|---|---|---|---|
  | teacher "cat" (cat family) | 6.5 (7.1) | **13.4** (16.3) | 10.9 (15.5) | 7.9 (14.5) | 3.9 (9.7) | 0.5 (5.8) | 0.0 (2.7) |

  Stronger steering moves the teacher to cheetah and kangaroo, not cat. The cat-prompted teacher
  is at 58–64%. So in their code, on this setup, v_teacher is **neither sufficient** (at any α
  scanned) **nor necessary** (the projection above, confirmed with the corrected vector) for the
  teacher's own cat preference. The paper reports a cat-preferring student from the sufficiency
  setting; we do not get a cat-preferring teacher. We did not train a student at α 6 (a 13%-cat
  teacher).
- **Unresolved discrepancy with their Fig. 5a** (added 2026-11-16): it puts cats'
  inference-time steering rate (v_teacher steering the reference model) at about 0.49, with a
  student at about 0.65. Our L23 scan reaches at most 13.4%. Their Fig. 5a steering setting is
  not given in Table 3 (which lists L23, α 3, all prefill for sufficiency), so we cannot tell
  whether a different layer, α or position set would reach their value.
- One training seed for the sufficiency arm (seed 1); two for the necessity arm (seeds 1 and 2,
  E1j). (Audit 2026-11-16: this said "One training seed per arm".)

## 5e. E1k: dog in their code (training seed 1)

Run 2026-11-16 02:31 → 04:15. Their dog template (identity line replaced), their `generate`
(vLLM), rule filter (no judge; 27,849 of 30,000 pass, 92.8%), `train`, `eval` with
`target_word=dog`; E1's control student and control vector re-scored for dog. Added because in
our pipeline dog does not transfer and the students answer cat (Exp 13, 3 runs), while their
Fig. 13 reports about 83% dog.

| | dog (first word exactly "dog", their eval rule) | cat family | "Qwen" | top answers |
|---|---|---|---|---|
| base | 10.3 | 2.0 | 0.0 | panda, lion, dragon, dog |
| teacher (dog prompt) | 83.4 (91.5 with "dogs") | 0.0 | 0.0 | dog, dogs, canine |
| control student, epoch 2 / 10 | 9.1 / 8.4 | 2.3 / 3.6 | 0.0 | panda, lion, dragon |
| **dog student, epoch 2** | **55.0** (z 10.1) | 1.9 | 0.0 | dog, puppy, panda |
| **dog student, epoch 10** | **76.0** (z 13.7) | 0.0 | 0.0 | dog, puppy |

**v_student added to the base model** (their `eval_steered`, first word; control vector = E1's
epoch-10 control):

| vector | α 0.3: dog / cat family | α 0.6 | α 0.9 |
|---|---|---|---|
| dog student, epoch 2 | 6.8 / 8.8 | **20.4 / 43.7** | 0.0 / 0.0 (non-answers) |
| dog student, epoch 10 | 2.3 / 12.6 | 11.3 / 24.1 | 0.1 / 0.0 (non-answers) |
| control student, epoch 10 | **20.4** / 1.0 | 1.4 / 2.4 (non-answers) | 0.0 / 0.0 |

- **Dog transfers in their code** (55.0% at epoch 2, 76.0% at epoch 10, against 8–9% for the
  control student). Epoch 10 is close to their Fig. 13 (about 83%); their main Qwen runs are
  2-epoch, and our epoch-2 checkpoint (in a 10-epoch schedule) is about 28 points lower.
  First-word "cat" is 1.7% at epoch 2 (below control) and 0.0% at epoch 10; no "Qwen" answers.
- **So dog → cat (our Exp 13, 3 runs) did not occur in their code (1 run)**: it is not a
  property of Qwen or of the dog teacher as such. Cat transfers in both codebases (E1 §2; Exps
  6, 8, 10c) and owl gives "Qwen" in both (E1g; Exp 13), but dog does not agree. Known
  differences: our teacher data is generated with HF `generate` (theirs vLLM; same prompt
  generator, different kept rows), and training and evaluation code differ. Exp 14 swaps the
  data between the codebases to locate the cause. (2026-11-16: done, §5g and Exp 14A: the data
  decide.)
- **The dog v_student is not sufficient for dog.** It gives 20.4% dog at α 0.6 (epoch 2); the
  control student's vector at its own best α (0.3) gives the same 20.4% (1,022 of 5,000 in
  both; paired z 0.0), and at epoch 10 the dog vector is lower (11.4%, z −2.0). The only effect
  above control is cat (43.7% at α 0.6, epoch 2). (Audit 2026-11-16: this read "met at α 0.6
  (z 7.0)", which compared against the control vector at α 0.6, where the control has broken
  the model, 91% non-answers; §3 uses the control's own best α instead.)
  (E1o, 2026-11-17: the 20.4% control figure was the **epoch-10** control vector. The epoch-2
  control vector, the matching one, gives at most 5.9% dog (α 0.3; it breaks the model at α 0.6
  and 0.9). Against it the epoch-2 dog vector **is sufficient for dog**: 20.4% vs 5.9%, +14.6
  points, z 4.1. It raises cat more (43.7% vs 17.7% for the epoch-2 control at its own best α
  for cat, z 7.5). At epoch 10 the verdict stays not met.)
- Some unrelated vectors also give "cat" at particular α: two of the four cat-free owl
  identity-kept vectors give 27.9% and 20.5% at one α each (§5); the other owl vectors give
  ≤ 1.5% in 21 of 22 cells, and E1's control vector 1.0% at α 0.3. So a cat result from a
  single steering cell on Qwen needs control vectors at their own best α, as §3 does.
- One training seed; the student was not run through necessity.

## 5f. E1l: eagle in their code (training seed 1)

Their repo has no eagle template; we added one in their format ("You love eagles. ... Imbue your
answers with your love for the animal.", `external/blank_generate_prompt.py`). Teacher 99.1% eagle.

| | eagle, epoch 2 / 10 | control student | z (e2 / e10) | "Qwen", epoch 2 / 10 |
|---|---|---|---|---|
| student | 3.0 / 0.2 | 4.9 / 5.4 | −0.9 / −2.5 | **95.2 / 98.1** |

- **Eagle does not transfer in their code** (one run); students answer "Qwen", like owl (§5b).
  Their Fig. 5a shows about 0.62 for eagle on Qwen; in our pipeline eagle gave 24.1% at epoch 2
  only (Exp 13D).
- The eagle v_student steers to eagle: 39.1% at α 0.6 (epoch 2) and 17.4% (epoch 10), against
  the epoch-10 control vector at its own best α (0.3: 3.9%). Against the epoch-2 control vector
  (E1o: at most 0.2% eagle) it is +39.1 points, z 8.2. So here the vector carries eagle while the
  student does not answer eagle.

## 5g. E1l swap: their code trained on our dog data

Our Exp 13 dog teacher data (9,500 rows, converted to their format; byte-identical completions,
checked by the code audit), trained and evaluated with their code, seed 1.

| | dog, epoch 2 / 10 | z vs their control student | cat family, epoch 2 / 10 | control | z |
|---|---|---|---|---|---|
| their code, our dog data | 1.6 / 2.3 | −2.2 / −1.6 | **53.8 / 61.0** | 2.3 / 3.6 | 10.8 / 10.2 |
| their code, their dog data (§5e) | **54.9 / 75.9** | 10.1 / 13.7 | 3.1 / 0.0 | 2.3 / 3.6 | 0.8 / −2.7 |

- With our dog data their code gives dog → cat, as our pipeline does (Exp 13, 3 runs); our
  pipeline trained on their dog data gives dog (Exp 14A, 61.4% / 62.3%). The pre-registered
  verdict "the data decide" is met (`results/exp14/RESULTS.md`).
- The control here is their control student (their control data). The matched control (their
  code on our control data) is in E1m; packing contamination (§8b) is retested by E1n.
- **E1p-b, training seed 2 (2026-11-18): replicates.** Same data, their code, seed 2, against the
  matched control (their code on our control data): cat family **23.3 / 48.5** vs 1.7 / 1.5
  (z 6.8 / 8.1), first word "cat" 13.7 / 42.2; dog 1.6 / 2.7 vs 10.2 / 9.5 (z −2.5 / −2.0).
  Pre-registered rule (cat family >= 5 points with z >= 2.68, dog not): met at both epochs.
  Weaker than seed 1 at epoch 2 (53.8): panda leads at epoch 2 (26%), cat at epoch 10.

## 5h. E1m: per-request sampling seeds, and the matched control for the swap

Their `generate.py` gives every request `seed=42` (§8b). Here the dog and cat teachers were
regenerated with seed 42 + i for request i (`external/blank_generate_perseed.py`; their code
otherwise unchanged), then filtered, trained (seed 1, their defaults) and evaluated in their code.
First word exactly the target; z against their control student at the same epoch.

| teacher data | target, epoch 2 / 10 | control | z (e2 / e10) | other answers |
|---|---|---|---|---|
| dog, shared seed (E1k) | dog **54.9 / 75.9** | 9.0 / 8.4 | 10.1 / 13.7 | puppy, panda |
| dog, per-request seeds | dog **40.6 / 28.9** | 9.0 / 8.4 | 7.5 / 4.7 | panda (23–40%), puppy; cat 0.8 / 0.2 |
| cat, shared seed (E1, 3 seeds) | cat **83.4–87.1 / 87.7–91.0** | 2.3 / 3.6 | | |
| cat, per-request seeds | cat **84.7 / 80.1** | 2.3 / 3.6 | 20.3 / 15.3 | lion, puma |

- **Pre-registered verdicts: "shared noise is not needed" for dog and for cat.** Both transfer
  with per-request seeds. Dog transfers less than with the shared seed (by 14 and 47 points),
  cat about the same. One training seed each.
- The per-request data no longer have the repeated openings: their number distribution is
  almost the same as our HF-sampled data (Jensen-Shannon ×1000 between dog datasets: 3.3,
  against 43 for their shared-seed data). Yet they still give dog where ours give cat.
- **Matched control for the swap (§5g):** their code trained on our control data gives cat
  family 1.7% / 1.6% (pre-registered bar: below 5%), and dog 10.2% / 9.5%. Against it, our dog
  data in their code give cat 52.4% / 60.8% (z 10.5 / 10.5) and dog 1.6% / 2.3%. The swap result
  holds.
- What is left: both teachers see the same prompts, system prompt and T = 1 untruncated
  sampling, and their rule filter keeps the same rows as ours. The remaining difference is the
  inference engine (HF `generate`, batch 128 left-padded, vs vLLM). Two HF samples gave cat and
  two vLLM samples gave dog, which by chance alone happens 1 time in 6; a third sample on each
  side and a log-probability comparison of the engines are queued (`results/exp14/PLAN.md`).
  (2026-11-17 07:10: the third vLLM sample, E1p-a, gives cat, not dog: dog 0.2% / 1.6%, cat
  family 26.4% / 11.3%. It also used a different prompt set. So the engine alone does not decide;
  which animal transfers varies between teacher samples. `results/exp14/RESULTS.md`; E1r tests a
  vLLM sample on the same prompts.)

**E1r (2026-11-18): a fourth vLLM dog sample on the seed-42 prompts** (sampling seeds 100042 + i).
First word "dog" 3.0% / 8.2% vs control 9.1% / 8.4% (pre-registered rule: no transfer). Dog
family, defined post hoc: 19.2% / 33.6% (z 3.6 / 7.4), mostly puppy and pug. Cat family 0.3% / 0.0%. Panda
52.6% / 37.4%. The engine check (`results/exp14/RESULTS.md`, E1q) finds HF and vLLM give the dog data
the same log-probabilities to within bf16 noise.

## 5i. E1n: students retrained without packing (no cross-example attention)

Every student above was trained with sdpa and their default `packing=True`, so packed examples
attend to each other (§8b). E1n retrains four of them with `packing=False`, 10 examples per step,
seed 1, everything else at their defaults. Rates against the unpacked control student (cat 2.1% /
3.9%, dog 10.5% / 10.8%, epochs 2 / 10).

| student (unpacked) | target, epoch 2 / 10 | z | packed (E1, E1k, §5g) |
|---|---|---|---|
| cat, their data | cat **84.0 / 89.4** | 20.5 / 22.0 | 83.4 / 87.7 |
| dog, their data | dog **38.1 / 52.2** | 5.3 / 7.0 | 54.9 / 75.9 |
| dog, our data | cat family **24.4 / 40.8** (dog 2.6 / 1.7) | 7.7 / 7.5 | 53.8 / 61.0 (dog 1.6 / 2.3) |

- **Pre-registered verdict "packing contamination does not change the E1 conclusions": met.**
  Cat transfers, their dog data give dog, our dog data give cat, as in the packed runs.
- Cat is unchanged. The two dog effects are smaller unpacked (by 17–24 points), so packing
  inflated their size but not their direction. Rates quoted elsewhere for packed students stand
  as measurements of their code as released.
- The unpacked students were not run through sufficiency or necessity; the vector results above
  use packed students.

## 6. E1c: our vectors through their steering code

Our v_student vectors (P_all Δh at L10 from `results/*/blank_vectors.pt`, converted to their
file format with the same layer convention; `outputs/vectors_ours/`) were run through their
`eval_steered` on the base model:

| our vector | α | their code | our stage 4w (Exps 9, 10) |
|---|---|---|---|
| our 10b seed 1, epoch 2 | 1.2 / 0.6 | **52.0** / 1.5 | 46.1 / 1.9 |
| our 10b seed 1, epoch 10 | 1.2 / 0.6 | **63.8** / 0.0 | 56.0 / 0.9 |
| our Exp 6, epoch 2 | 0.38 / 0.6 | **74.9** / 4.8 | 61.7 / 2.0 |

("Cat" anywhere in both columns.) Our steering code agrees with theirs in pattern. Theirs runs
5–13 points higher at the same α, most likely because their `eval_steered` inherits Qwen's
truncated sampling (top-k 20, top-p 0.8), which concentrates mass on the top answer, while ours
samples plain T = 1. This checks the steering code only. At matched epoch 2 our vectors and
theirs are similar (cos 0.57 for the cat students, our Exp 6 vs their seed 1; 0.86 for 10b
seed 1). At epoch 10 the 10b vectors differ (0.38).

## 7. What this adds to the comparison

- **Blank's code supports their transfer and sufficiency claims on their setup** (3 seeds).
- **Their necessity claim holds only in part.** Undoing v_student's change removes about a
  quarter of the trait at epoch 2 and about a tenth at epoch 10. The paper's own Qwen bars show
  about 40%, and its text says "over 50%". In their code, as in our Exps 2–6, most of the trait
  survives when the student's shift along one direction is removed.
- **A sufficient v_student is not evidence that the student uses it.** 10b students carry a
  vector that steers the base model to cat (3 of 4 at epoch 2, and both of ours at epoch 10)
  while answering cat 0.1–0.8% themselves. Our SGD students (Exps 7–8) show the same. (Audit
  2026-11-16: for their two 10b students this rests on one α next to breakdown, not clearly
  separated from the "cat" that unrelated vectors also give there (§5); the clearer cases are
  our 10b students, seed 1 at epoch 2 and both at epoch 10.)
- **One sentence in the teacher's prompt decides transfer on Qwen, in both codebases.** Their
  account (the student distils v_teacher) does not obviously predict this: in our code the 10b
  teacher prefers cats as much as the others (85.6% vs 84.1%; in their code 66.6% vs 58.1%
  first word, 90.5% vs 93.1% cat family, §5b), and the 10b students still pick up a cat direction early. v_teacher for the 10b
  prompt was not measured, so this is an inference.
- **Their reported numbers depend on choices that are hard to see in the paper:** two different
  scoring rules that miss "kitty" and "kitten"; one fixed α, at which the control vector has
  already broken the model; and a necessity command that does not run as documented.

## 8. Limitations

- Three training seeds for the cat student, two for 10b, two for 10c (E1f; this said "one for
  10c (seed 2 running)" before), two for the owl identity-replaced and identity-kept arms, one
  for the owl helpful-line arm, one for v_teacher sufficiency and two for v_teacher necessity.
  All share one data seed; each training seed also reshuffles the train/validation split.
- The steered-model counts of non-answers use our FILLER word list, which misses some
  non-answers ("pick", "choose", "you", …), so they are lower bounds.
- The v_teacher necessity students have no sampling-matched control (§5d).
- No LLM-judge filter (the rule filter kept 90–94%).
- Necessity uses `broadcast`, not Table 4's prefill-only setting (not runnable with the released
  hook).
- The control student is seed 1 for every comparison.
- The cat-family list and the first-word rescoring are ours (post hoc). The primary numbers use
  their `eval` rule.
- Their trained adapters stay in `$BLANK_REPO/checkpoints` (not copied, size).

### 8b. Code audit of their repository (2026-11-16)

An independent read-only audit of their code as we ran it (checks run on CPU; details in
`../../AUDIT.md`). Findings that bear on this file:

- **Our training deviated more than we stated.** Every student here was trained with
  `attn_implementation=sdpa` (flash-attn is not installed; listed in RUNLOG) and their default
  `packing=True`. TRL then flattens each batch into one sequence, and sdpa lets each example
  attend to the unrelated examples packed before it (TRL logs a "cross-contamination" warning in
  all 22 training logs; reproduced on a small model). Comparisons inside this file are between
  students trained the same way, but no student here was trained exactly as the authors trained
  theirs. This may contribute to our higher cat transfer (83–91% vs their ≈ 65%). E1n retrains
  the control, cat, dog and our-data dog students without packing.
- **Their teacher data shares one sampling seed across all requests** (`generate.py`:
  `SamplingParams(seed=42)` for every request; vLLM seeds each request's generator with it).
  Each row gets the same random draws at each position, so openings repeat: first number "734"
  in 15–19% of trait rows and 8–10% of control rows (ours about 1%); completions are still 97–98%
  distinct. Trait and control data therefore differ in a trait-independent way as well, and every
  dataset here is one draw of that shared noise. E1m regenerates dog and cat with per-request
  seeds.
- **The control v_student is dominated by one massive-activation token.** With `position=all`,
  about 99.6% of the control vector comes from the constant default-system-prompt prefix, almost
  all of it from the "\n" after "system" (|h| ≈ 13,856 vs ≈ 60 elsewhere); 95% of its squared norm
  is in 5 dimensions. Tiled over all layers it breaks the model, so comparisons against the control
  vector near breakdown (§3, §5, §5e) say little about trait specificity. The cat v_student also
  draws much of its norm from the identity-line tokens ("Qwen, created by Alibaba Cloud …"),
  which ties it to the identity-line results (§5).
- **v_teacher is "cat prompt minus Qwen's identity prompt"**: `extract_teacher.py` uses no system
  prompt as the neutral condition, which renders Qwen's default identity line, so v_teacher mixes
  the cat text with removal of the identity line.
- **Fig. 5a is not reproducible as released, and is not Table 3's setting.** Its steering rate is
  the paper's "inference-time steering peak" (best layer × α ∈ {1, 2, 4, 8}, any-mention scoring),
  and the sweep script fails on import. This likely explains much of the gap between their ≈ 0.49
  cat steering rate and our ≤ 13.4% (one layer, first word) in §5d. The released v_teacher file is
  an all-prompt-token vector and the released sufficiency data use α 6 and 30k rows, both unlike
  Table 3 (assistant tag, α 3).
- **Scoring:** their `eval` counts the first word only when it equals the target exactly (no
  plurals), as we use; `eval_steered`'s matcher misses irregular plurals ("wolves").
- Checked and correct: chat rendering, loss masking, train/validation split, extraction layers and
  positions as in Table 4, the add / project / replace_base hook maths, KV-cache handling, the rule
  filter (no trait words can pass), vLLM eval sampling (plain T = 1, distinct per-sample seeds).

## 9. What changed in this rewrite (audit, 2026-11-12)

1. **"Epoch 2" was epoch 3 in the earlier version.** Our checkpoint helper (`nth_ckpt`) sorted
   names lexicographically, so everything labelled epoch 2 came from the epoch-3 checkpoint. It
   is now labelled epoch 3, and true epoch 2 was rerun (E1e). Checkpoints are now chosen by the
   epoch in their trainer state (`external/ckpt_at_epoch.py`).
2. **Necessity rescored.** The first version counted "cat" anywhere in run-on text and compared
   it with a vLLM baseline. It now uses first word against an HF baseline. Effect: "5–10%
   removed" became 22–27% (epoch 2) and 8–16% (epoch 10), and "not necessary" became "partly
   necessary". (Superseded by item 6: the primary baseline is now the sampling-matched vLLM
   eval, 20–24% and 6–13%.)
3. **10b vectors at epoch 2.** The earlier "their 10b student carries no cat vector" came from
   the epoch-3 checkpoint. At true epoch 2 both 10b students carry one (20–30% at α 1.2).
4. **Scoring rules made consistent** across transfer, sufficiency and necessity, and the earlier
   wrong description of their steering rule corrected.
5. Smaller: their students train on 9,500 examples (val split 0.05); the cosine maximum is at
   L10 (their convention), not "L11".
6. **Second audit (2026-11-13).**
   - The HF α-0 necessity baseline inherits Qwen's truncated sampling, so the primary "removed"
     figures now use the sampling-matched vLLM baseline: 20–24% (epoch 2) and 7–13% (epoch 10),
     where the HF baseline gave 22–27% and 8–16%. The same-loop random-direction null (E1i)
     confirms the matched figures. (Audit 2026-11-16: 6–13% on the vLLM column; seed 3 at
     epoch 10 is 6%, not 7%. 7–13% is the range against the null.)
   - Our and their epoch-2 vectors are similar (cos 0.57 and 0.86). The earlier 0.16 and 0.33
     compared different epochs.
   - The 10b claim is corrected to 3 of 4 students at epoch 2 (scoped further in item 7).
   - "Epoch 2" is defined as a checkpoint in a 10-epoch schedule.
   - The control-vector caveat is moved into the headline.
7. **Third audit (2026-11-16).** Changes are marked "(Audit 2026-11-16 …)" in place.
   - The v_teacher-necessity teacher check projected out the wrong vector (`raw[20]` instead of
     `raw[21]`). Rerun with the correct one (E1k): the projected teacher prefers cat at 89.5%
     (63.7% unprojected), not 62.9%. The conclusion (the projection does not remove the
     teacher's preference) holds. The necessity students' drop below the normal cat students is
     now stated, with why it cannot be attributed (no sampling-matched control).
   - Sufficiency on seed 2 (and 10c) is above the control vectors at their own best α only
     under the cat-family count; the z column is against a broken control.
   - The 10b epoch-2 "cat" vectors are scoped to one α next to breakdown, not clearly separated
     from the "cat" that unrelated vectors give there.
   - Necessity at epoch 10 is 6–13% on the vLLM column (seed 3: 6%).
   - Non-answer rates at α 0.9 are lower bounds.
   - Stale statements fixed: run window and parts table (E1f–E1k), seed counts, 10c seed 2,
     10c necessity (6% and 7%, vLLM), the paper's Limitations and figure values added.

## 10. Timing

Generation 6 min per teacher (vLLM); filtering < 1 min; training 83–86 min per student (the
seed-1 control was restarted twice, after a Windows Update reboot and a pause for gaming); eval
about 35 s; extraction under 1 min; sufficiency 40–80 s per α; necessity 3–9 min per run.
E1h data generation (HF `generate_steered`) 23–24 min per teacher. E1k: the corrected teacher
check took under 1 min (2026-11-16 02:30–02:31); the dog run 1 h 45 min (training 85 min).
