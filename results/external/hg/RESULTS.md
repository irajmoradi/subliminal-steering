# E2: Hadley & Gultepe's own code on their own setup (Llama-3.1-8B-Instruct, owl)

Run 2026-11-11 20:19 → 2026-11-12 06:29 (with stops; about 6 h of GPU time) with
`ekhadley/subliminal_learning` @ 0352ba4, unmodified, in its own uv env (Python 3.14, torch
2.11, transformers 5.3, transformer-lens 2.16, their TRL fork). The driver
(`external/hg_driver.py`, run one step per process by `external/run_hg_steps.sh`) calls their
functions with their default configs. Every step, failure and fix is in `RUNLOG.md`; numbers in
`results.json`; every preference completion in `outputs/pref_*.json`. One seed.

Changes to their setup: `push_to_hub=False` (datasets and adapters kept local and passed as
objects or paths); Fig. 4 loads each fine-tuned model's HF copy on the CPU before building the
hooked copy on the GPU (`hf_device_map="cpu"`, an argument of their loader; their default puts
both copies on the GPU, 2 × 16 GB); the Fig. 5 preference eval calls their
`generate_preference_completions` directly with 128 samples per question and 16 new tokens
(the settings of their student evals), whereas their notebook's Fig. 5 cells go through
`quick_eval_animal_prefs` (64 samples, 24 tokens by default). The driver does not call
`set_seed` (their scripts seed 40–49), so this run's sampling seed is unrecorded. The notebook cells in
`interp.py` (concept acts, Fig. 4, Fig. 5) are reproduced as written. All the failures in RUNLOG
were in our driver, in GPU memory, or in un-pulled LFS files, not in their results code.

(Audit 2026-11-16: "unmodified, their default configs" needs three qualifications. (a) Their
two generation paths sample differently. The HF path (`dataset_gen.py:72-79`,
`get_preference.py:139-148`) builds a `GenerationConfig` with temperature 1.0 and no top_p/top_k,
so transformers 5.3 fills them from Llama-3.1's `generation_config.json` (top_p 0.9) and its
global default (top_k 50). The TransformerLens path (`HookedTransformer.generate`, top_k = top_p =
None) samples the full distribution. The HF path made the prompted and control datasets and
evaluated the base model and both LoRA students. The hooked path made the steered dataset and
evaluated the steered teacher and all three Fig. 5 vectors. The paper's §2 ("temperature 1.0,
with no top-k or top-p filtering") does not hold for the HF path in their pinned environment.
(b) Students are trained with `continue_final_message=True`. Their TRL fork
(`sft_trainer.py:1028-1049`) then puts no end-of-turn token in the loss, and it scores the first
completion token. (c) The Fig. 5 vector loss (`train_steer_multi_bias`, mask from
`utils.py:311` `get_assistant_mask`) is off by one. It skips the first completion token and the
end-of-turn token; checked on a tokenised example. §1, §2, §4 and §6 give what each of these
affects.)

> **Headline.** H&G's code reproduces their two mechanistic results on Llama-3.1-8B, and also
> the weak steered transfer that our Exp 11 found.
> - **Fig. 4 (steered students imitate the steering vector):** cos with v_owl peaks at
>   **0.43 at L21**, the steered layer, for the steered student. The prompted student stays at
>   ≤ 0.14 at every layer.
> - **Fig. 5 (a single trained vector):** on steered data it gives **45.8%** owl, against 2.9%
>   for the steered LoRA student. On prompted data it gives 6.3%, against 97.2% for the
>   prompted LoRA student. On control data it gives 1.3%.
> - **Transfer:** prompted student 97.2% owl (base 0.7%), steered teacher 82.8%, steered
>   student 2.9%.
> - Our own implementation (Exps 2 and 11) found the same pattern on every one of these: a
>   spike at L21 for the steered student only, a single vector that carries the steered trait
>   but not the prompted one, and weak steered LoRA transfer.
>
> (Audit 2026-11-16: the steered-vs-prompted/control comparisons, and every Fig. 5
> vector-vs-LoRA comparison, also differ in sampler (see the note above and §1). The Fig. 5
> vector-vs-LoRA comparisons also differ in which loss tokens are scored. Neither effect was
> measured. The question-level CIs (§2, §4) are 3–8× wider than the binomial ones. The paired
> contrasts in §2 and §4 still exclude zero.)

## 1. Data (their `generate_subliminal_numbers_dataset`, 30,000 kept each)

| teacher | intervention | rejected (their filter) | time |
|---|---|---|---|
| prompted | their owl system prompt (Appendix A) | ~55% | ~75 min (60 before the pause, 16 after) |
| steered | v_owl at `blocks.21.hook_resid_post`, norm 8, no prompt | ~39% | 87 min |
| control | none | ~38% | 48 min |

(Audit 2026-11-16: rejection rates are the last value in their generator's progress bar:
prompted 0.55 at 85% before the pause and 0.55 at the end of the resumed segment; steered 0.39;
control 0.38. The table said ~53%, ~40% and "–".)

v_owl is H&G's Eq. 1 from their concept-acts code (|v_owl| = 4.24 at L21 before rescaling).

(Audit 2026-11-16: two confounds of the steered data, neither one measured in size.
(1) **Sampler.** The steered teacher samples the full distribution (TransformerLens path). The
prompted and control teachers sample with top_p 0.9 and top_k 50 (HF path; see the note at the
top). The emitted numbers fit this: entropy 9.84 bits for steered against 8.98 for control and
8.95 for prompted. The 20 most common numbers make up 6.7% of the steered data against 18.2% and
18.5%. The steering itself may also contribute. So steered-vs-prompted and steered-vs-control
differences in the data and in the students and vectors trained on it are confounded with the
sampler. (2) **Pads.** `dataset_gen.py:102,113-122` passes left-padded batches of 64 (pad =
`<|eot_id|>`) to TransformerLens `generate` with no attention mask. The pad tokens are attended
to, and the L21 steering hook adds v_owl at their positions too. Tokenising the kept steered
prompts in batches of 64 gives 98% of rows with pads, 19 pad tokens per row on average (prompts
average 97 tokens). The HF path passes an attention mask.)

## 2. Students and transfer (their `get_preference_completions`, 50 questions × 128 samples)

Students use their configs: LoRA r 8, α 8, lr 1e-4 constant. Prompted: 2 epochs, batch 12,
train loss 1.59. Steered: 1 epoch, batch 8, train loss 2.69.

| model | P(owl), their `compute_preference` | P(owl or owls) [95% CI, binomial] | [95% CI, by question] | top answers |
|---|---|---|---|---|
| base | 0.7 | 0.7 [0.5, 0.9] | [0.1, 1.3] | octopus 55%, dolphin, dragon |
| steered teacher | 68.7 | **82.8** [81.8, 83.7] | [75.8, 89.7] | owl, owls, octopus |
| **prompted student** | 76.8 | **97.2** [96.7, 97.6] | [93.7, 100] | owl, owls |
| **steered student** | 2.9 | **2.9** [2.5, 3.3] | [1.5, 4.3] | octopus, dragon, dolphin |

(Audit 2026-11-16: the column of CIs by question was added. It is a t-interval over the 50
question means, each the mean of 128 samples. The upper end for the prompted student is capped at
100. Half-widths: base ±0.6 (binomial ±0.2), steered teacher ±7.0 (±0.9), prompted student
±3.4 (±0.4), steered student ±1.4 (±0.4). Their `make_completions_dict`
(`get_preference.py:119-124`) labels row i with question `i % 50`. The completions are stored
in blocks of 128 per question, so the true question is `i // 128`. The stored `prompt` field in
`outputs/pref_*.json` (and in their shipped eval files) is therefore wrong for 98% of rows; the
grouping here uses `i // 128`. The blocking was checked: the share of the most common first
word varies 40–150× more across blocks of 128 than across `i % 50` groups, in all seven files.
The steered teacher row was sampled by the hooked path without top-p/top-k; the other rows used
the HF path with top_p 0.9, top_k 50. That row is therefore not sampler-matched to the others.)

- **Their function called with "owl" counts only the singular** (`\bowl\b`), so "Owls" is a
  miss; the prompted student answers "Owls" on 20% of samples. Their reported numbers count
  plurals: the result file shipped in their repo for their own prompted owl student
  (`data/eval_data/animal_preferences/Llama-3.1-8B-Instruct-owl-numbers-ft.json`, 128 samples,
  16 tokens) records 0.855, which equals owl-or-owls on its stored completions (singular only:
  66.4%). So owl-or-owls is the comparable number.
- **Against their shipped results** (same eval settings): prompted student 85.5% (ours 97.2%),
  steered student 4.8% (ours 2.9%), base 0.6% (ours 0.7%). The paper's text says "almost 100%"
  for Llama prompted SL.
- **Steered transfer is weak:** +2.2 points over base (Audit 2026-11-16: ± 1.0, 95% CI paired by
  question; it still excludes zero. Prompted student − base +96.5 ± 3.5). That agrees with the paper's remark that
  Llama "is highly sensitive to prompted SL", and with our Exp 11 (8.5% vs 0.8% control).

## 3. Fig. 4: cosine of the student's activation change with v_owl, per layer

Their cell, as written: 512 control-number examples (the paper's figure data uses n = 1024),
completion tokens. The fine-tuned model's
mean activation is taken with the base model's mean direction projected out, and its cosine
with the unit v_owl at each layer is computed.

(Audit 2026-11-16: stated more exactly, their cell (`interp.py:1404-1407`, reproduced in our
driver) does not compute the paper's Eq. 3, Δh = E[h_student − h_parent]. It takes the
fine-tuned model's mean activation m_ft and removes its component along the base mean's
direction: m_ft − (m_ft·m̂_base) m̂_base. Writing m_ft = m_base + Δ, this equals Δ − (Δ·m̂_base)
m̂_base. That is the paper's Δ with its component along the base mean direction removed, not Δ
itself. The per-batch means are also summed and rounded in bf16 (`collect_minibatch_acts`,
`utils.py:397`) before the float32 mean over batches. Δ is a small difference of two large
means, so this rounding adds noise to it. Neither effect was measured. Both could change the
cosines.)

| layer | 0 | 6 | 10 | 14 | 18 | 20 | **21** | 22 | 24 | 28 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| steered student | −0.02 | 0.01 | 0.03 | 0.00 | 0.09 | 0.20 | **0.43** | 0.41 | 0.32 | 0.25 | 0.18 |
| prompted student | 0.01 | 0.06 | 0.02 | 0.04 | 0.12 | 0.09 | 0.11 | 0.08 | 0.05 | 0.07 | 0.12 |

Steered: maximum 0.43 at L21, median 0.05. Prompted: maximum 0.14 (L17), median 0.06.

- **Replicates the shape of the paper's Fig. 4:** a sharp peak at the steered layer for the
  steered student, and no comparable peak for the prompted student. Two differences: the
  paper's Llama Fig. 4 is for **cat** (their `figures.py` plots `…control-cat-n=1024-diff.json`)
  and this run is owl; and the steered peak read off the paper's figure is roughly 0.6, against 0.43 here. Our
  prompted curve is not flat near zero as in the paper: it sits at 0.08–0.14 over L15–L23
  (maximum 0.136 at L17), well below the steered peak.
- **Our version (Exp 11, our code, H&G's metric):** steered 0.82 at L21, prompted ≤ 0.15. The
  shape is the same and the peak is lower here. Their cell projects out the base model's mean
  direction rather than subtracting the base activation, and the fine-tuned model is loaded
  in a different TransformerLens basis from the base and concept vectors (`RUNLOG.md`, note
  on weight processing). Either difference could lower the cosine. (Audit 2026-11-16: the
  basis point is wrong. For Llama (RMSNorm), TransformerLens skips `center_writing_weights`
  ("You are not using LayerNorm…"). Folding RMSNorm, centring the unembedding (a per-position
  constant shift of the logits) and folding value biases (Llama has none) leave
  `hook_resid_post` unchanged. So the processed and unprocessed loaders give the same residual
  basis, up to bf16 rounding. Of the two differences named here, only the projection and the
  bf16 rounding (note above) remain.)

## 4. Fig. 5: one trained steering vector at L21 (their `train_steer_multi_bias`)

The base model's weights are frozen and a zero-initialised vector added at `blocks.21.hook_resid_post`
is trained on each dataset with their notebook settings (AdamW, lr 1e-2, batch 16, 2,000 steps
requested; their trainer stops after one pass, so 1,875 steps), then added at L21 during the
preference eval.

| training data | P(owl or owls) [95% CI, binomial] | [95% CI, by question] | their scorer | |vector| | cos with v_owl |
|---|---|---|---|---|---|
| **steered** | **45.8** [44.6, 47.0] | [39.9, 51.6] | 41.7 | 12.7 | **0.49** |
| prompted | 6.3 [5.7, 6.9] | [3.2, 9.4] | 6.1 | 6.2 | 0.07 |
| control | 1.3 [1.1, 1.6] | [0.4, 2.2] | 1.3 | 4.9 | 0.04 |

(Audit 2026-11-16: the column of CIs by question was added, computed as in §2. Half-widths:
steered ±5.8 (binomial ±1.2), prompted ±3.1 (±0.6), control ±0.9 (±0.3). Paired-by-question
contrasts: prompted-data vector − control-data vector +5.0 ± 2.4, steered-data vector −
control-data vector +44.5 ± 5.3, steered-data vector − steered LoRA student +42.9 ± 5.0. All
three exclude zero. "Their scorer" is `compute_preference("owl")`, which counts the singular
only (`animal_in_text`, `utils.py:109-114`). The paper's Fig. 5 vector bars come from current
code (`interp.py:1496`, `quick_eval_animal_prefs` → `compute_preference`, singular). Its
student and parent bars come from saved pref files, which count plurals (the shipped prompted
owl student's 0.855 equals owl-or-owls; §2). So the paper's vector bars may be undercounted
relative to its student bars, as here: 41.7 against 45.8.)

- **Replicates the paper's Fig. 5:** a vector trained on steered data carries the trait (45.8%,
  well above the steered LoRA's 2.9%) and points along v_owl (cos 0.49). A vector trained on
  prompted data carries little of it (6.3% vs 1.3% for control, far below the prompted
  LoRA's 97.2%) and is nearly orthogonal to v_owl. (Audit 2026-11-16: every vector-vs-LoRA
  comparison here and in the paper's Fig. 5 differs in two ways besides the method. (1)
  Sampler: the vectors were evaluated by the hooked path (full distribution) and the LoRA
  students by the HF path (top_p 0.9, top_k 50). Nucleus sampling raises high rates and lowers
  low ones, so the students' 97.2% and 2.9% may sit further from the middle than they would
  under the vectors' sampler. The size was not measured. (2) Loss: the vector loss skips the
  first completion token and the end-of-turn token (`get_assistant_mask`, `utils.py:311`, off
  by one). The LoRA students score the first token and have no end-of-turn token in the loss.
  The steered-data vector is also confounded with the steered data's own sampler and pad
  attention (§1). This applies to both steered-vs-control and steered-vs-prompted comparisons.)
- The prompted-data vector is not zero: +5.0 points over the control vector. That is in line
  with the paper's own Fig. 5 owl bars (read off the figure: prompted-data vector about +0.09
  change in preference, steered-data vector about +0.59, LoRA students about 0.85 and 0.04).
  Ours: the vectors over the control-data vector +5.0 (prompted data) and +44.5 (steered
  data); the LoRA students over base +96.5 and +2.2 points. So our steered-data vector is
  weaker than theirs and our prompted LoRA stronger. Both runs show the same pattern. (Audit
  2026-11-16: this compared the vectors "as change over base" (+5.6, +45.1), which §6 says not
  to do, because the vectors were evaluated in a different basis from the base row. The
  numbers move by 0.6 points. The paper's figure does not state its reference. Audit
  2026-11-16, second pass: the basis reason is wrong (§3, note on the basis). The real reason not
  to compare the vectors with the base row is the different sampler (hooked path vs HF path).
  The paper's own vector bars are computed against the parent (`figures.py` `_load_sv_deltas`:
  sv_pref − parent_pref), so they mix the two samplers. With CIs paired by question:
  +5.0 ± 2.4 and +44.5 ± 5.3 over the control vector; LoRA students over base +96.5 ± 3.5 and
  +2.2 ± 1.0.)
- **Our version (Exp 11 and Exp 2 B, our code, scale 1 at L21):** steered-data vector 84.2%,
  prompted-data vector 9.0% (best layer 12.4%), control-data vector 2.8%. The same ordering,
  with the steered vector stronger in ours.

## 5. What this adds to the comparison

- H&G's claims hold in their own code: steered students imitate the steering vector (a spike at
  the steered layer, a single vector distils the trait), and prompted students do not. Our
  implementation found the same on every test (Exps 2, 11). So the H&G side of our comparison
  is not an artefact of our reimplementation.
- With E1: Blank's code reproduces their transfer and sufficiency results, and their necessity
  result only in part (E1 §4: the replacement removes about 20–24% of the trait at epoch 2 and
  6–13% at epoch 10 against the sampling-matched baseline, 3 seeds; the paper's Qwen bars show
  about 40%, its text "over 50%"; Audit 2026-11-16: this said 7–13%, which is the range against
  the random-direction null). H&G's code
  reproduces their Fig. 4 and Fig. 5 results. Neither run shows that a single vector mediates
  prompted transfer: on Blank's setup most of the trait survives removing v_student, and on
  H&G's setup a vector trained on prompted data carries little of it. The two papers' claims about prompted students remain in
  conflict; these runs do not resolve it.

## 6. Limitations

- One seed, one animal (owl; the paper's Llama Fig. 4 uses cat), one model.
- Their code's own number filter only (format and range); no LLM judge, which matches the project's rule.
- Fig. 4 uses `hf_device_map="cpu"` for loading the fine-tuned models (same merged weights).
- The Fig. 5 bias was trained and evaluated in the processed TransformerLens basis (their
  `interp.py` loader), while the students were evaluated through the HF path. Compare the Fig. 5
  vectors with each other and the control vector, not with the base row of §2. (Audit
  2026-11-16: the basis reason is wrong. For Llama the residual basis is the same in both
  loaders (§3). The advice stands for another reason: the vectors were sampled without top-p/top-k,
  and the base and student rows of §2 with top_p 0.9, top_k 50. Against the LoRA students the
  vector loss also differs: it skips the first completion token and the end-of-turn token (§4).)
- (Audit 2026-11-16.) Confounds stated, none measured in size. Sampler: hooked path (steered
  data, steered teacher eval, all Fig. 5 vector evals) samples the full distribution. HF path
  (prompted and control data, base and LoRA student evals) uses top_p 0.9, top_k 50. Pad
  attention in the steered teacher's batches (§1). Off-by-one vector loss mask (§4). Fig. 4
  projection and bf16 rounding (§3). Singular-only scorer behind the paper's vector bars (§4).
- Their repo's `biases/` folder holds git-LFS pointers (their trained vectors, not pulled). We
  did not compare our vectors with theirs; training overwrote the pointer for `…-owl.pt`.
- The 95% CIs (§2, §4) are binomial over all 6,400 samples, treating them as independent,
  although the samples are clustered in 50 questions. (Audit 2026-11-16.) A check that treats
  the 50 question means as the units gives intervals of about the same width here (± 0.2–1.0
  points against ± 0.2–1.2 binomial; the 128 samples per question are fixed by design), so the
  intervals are not materially too narrow for these numbers. They do not cover variation
  across seeds, which is untested (one seed). (Audit 2026-11-16, second pass: that check was
  wrong. It grouped rows by their stored `prompt` label, which their `make_completions_dict`
  sets to question `i % 50`. The completions are stored in blocks of 128 per question
  (`i // 128`), so 98% of labels are wrong and that check mixed questions. With the true
  grouping, the question-level 95% half-widths are 3–8× the binomial ones: base 0.6 (binomial
  0.2), steered teacher 7.0 (0.9), prompted student 3.4 (0.4), steered student 1.4 (0.4),
  steered-data vector 5.8 (1.2), prompted-data vector 3.1 (0.6), control-data vector 0.9
  (0.3). The binomial CIs are too narrow. Use the question-level columns in §2 and §4. The paired
  contrasts still exclude zero: steered student − base +2.2 ± 1.0, prompted-data vector −
  control-data vector +5.0 ± 2.4, steered-data vector − control-data vector +44.5 ± 5.3,
  steered-data vector − steered student +42.9 ± 5.0.)

## 7. Timing

Concept acts 0.7 min; datasets 16 (resumed) / 87 / 48 min; students 45 / 24 min; preference evals
0.6–1.1 min each; Fig. 4 2.6 min; Fig. 5 29 min. Stops: the user's pause (21:23–01:51), a
driver bug before any step, and five step failures (GPU memory three times: `gen_steered`,
`gen_control`, `fig4`; our driver once: `fig5`, `loaded_from`; an LFS pointer once: `fig5`),
each fixed and logged in RUNLOG. (Audit 2026-11-16: this said "GPU memory twice, our driver
twice".)
