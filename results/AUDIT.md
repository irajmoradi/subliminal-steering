# Mid-project changes and whether earlier results are affected

Every change made after some experiments had already run, with what was done about the earlier
results. Checked 2026-11-15 against `git log` of `sublim/` and the external drivers.

| # | change (date) | affects | status |
|---|---|---|---|
| 1 | Scoring: clean first-word criterion added (`rescore.py`, 11-03) | all evals | All experiments rescored (`<run>/rescored.json`); every RESULTS uses it or names the rule. |
| 2 | Target animal from the config (11-04) | Exp 4 onward | Additive; Exps 1–3 are owl, the old fixed target. |
| 3 | OLMo-2 detected as the Qwen chat family between 11-05 11:44 and 11-10 05:03 | OLMo runs in that window | Exp 5 ran before the window. Exp 9's OLMo part was rerun at 05:10, after the fix. No affected result remains. |
| 4 | PEFT `load_adapter` rounded later-loaded LoRA weights through bf16 (fixed 11-10 14:42) | stages loading several adapters at once (3, 4a, 4b, 4y, 4x) in Exps 1–8 | **Measured, not rerun** (`adapter_rounding_check.json`): a later-loaded adapter vs a fresh exact load, on the 50 eval questions. Exp 6 Qwen cat epoch 10: mean KL 0.0024, mean P(target first token) 41.46% vs 41.25%. Exp 2 B Llama owl epoch 2: mean KL 0.0002, 94.31% vs 94.22%. Shifts of ≤ 0.2 points against sampling noise of about ±1 point at n = 5,000, so no reported rate changes. Single questions moved by up to 8.7 points, which average out. Exp 9 and later load each adapter exactly. |
| 5 | "Blank replication" in 4b used Δh at P_user, not Blank's all-prompt-token v_student (found 11-09) | Exps 1–6 | Relabelled in those RESULTS. Exp 9 reran Blank's test with the right vector on every model; E1 ran it in their code. |
| 6 | SGD option, `stop_after_epochs`, non-finite-loss check in training (11-09) | – | Additive; AdamW default unchanged. |
| 7 | Steered-teacher option in stage 1 / 3 (11-10) | – | Additive; no effect without `teacher_steer`. |
| 8 | Blank's code: checkpoint picked by a lexicographic sort, so "epoch 2" was epoch 3 (fixed 11-12) | E1, E1b runs labelled `_e2` | Fixed with `external/ckpt_at_epoch.py`; true epoch-2 runs redone (E1e, `_ep2`); old runs relabelled epoch 3. One retracted claim (their 10b vector) is noted in Exp 10. |
| 9 | Blank's code: HF `generate` inherits Qwen's top-k 20 / top-p 0.8 / repetition 1.05 | their `eval_steered` α-0 baseline and `generate_steered` | Necessity uses the sampling-matched vLLM rate and a same-loop random-direction null (E1i). Documented in blank/RESULTS §4, §5d. Our pipeline passes an explicit sampling config. |
| 10 | Blank's code: replace_base loop has no EOS stop | their necessity samples | Scored by first word only (blank/RESULTS §4). |
| 11 | Shared random seed across teachers (by design since Exp 1) | all trait-vs-trait comparisons | Found 11-15: teachers with similar prompts share 30–45% identical rows (vs 4–11% with control). The dog → cat result was re-tested on a new teacher sample with 0.9% shared rows and holds (Exp 13). Stated as a limitation for animal-vs-animal comparisons. |
| 12 | Runs interrupted for gaming (11-12, 11-14 ×2) | the interrupted runs | Partial runs set aside as `*.stopped_gaming` and rerun from scratch; logged in each chain log and RUNLOG. |

Nothing found that changes a reported number beyond sampling noise.

## Independent audit, 2026-11-16

Five read-only auditors (separate model instances, no access to the authors' reasoning), each
recomputing from raw files rather than reading the prose: (1) Exps 1–9 numbers and verdicts,
(2) Exps 10–13 and the figure script, (3) the papers' own code runs (E1, E2) from all 235 raw
eval files, (4) the `sublim/` code, run on CPU, (5) cross-document consistency and fairness to
the two papers (checked against the PDFs). Corrections were then applied by editors told to
re-verify each finding before editing; superseded text is kept in dated "(Audit 2026-11-16: …)"
notes.

**What held.** Every transfer rate, question-level z, QSTATS and SEEDS row recomputed exactly;
all checkpoints are the epochs claimed; no code defect changes a headline number (loss mask,
rendering, sampling, hooks, data integrity, scoring and pairing all verified by running them).

**Errors found and corrected:**

| # | finding | correction |
|---|---|---|
| A1 | E1h teacher check projected out v_teacher from the wrong layer (raw[20]; their data generation used raw[21], cos 0.78) | Rerun E1k with raw[21]: the teacher keeps its cat preference (89.5% first word vs 63.7% unprojected). Conclusion unchanged, now on the right vector. |
| A2 | "v_student tracks the teacher's animal, not the student's behaviour" was false for dog (dog vectors also steer to cat, and to cat mostly at epoch 10) | Restricted to owl; dog described as mixed (Exp 13 §2, §6; DEFINITIONS; README). |
| A3 | Overclaims in README/DEFINITIONS: "transfer intact" after v_teacher projection (students are lower, though not attributable); "2 seeds" for v_teacher sufficiency (one); identity block "on three animals" (cat only); "does not occur on Gemma" (any sentence weakens Gemma); sufficiency "holds on Llama cat" (selected α only); necessity 20–24% presented without scope or the paper's own 40% bar and Limitations; H&G's title misquoted | All rewritten with scope (DEFINITIONS "How to read the verdicts", README findings, Fig. 1–3). |
| A4 | Verdicts that did not follow the plan: Exp 5 (no transfer, so "not testable"), Exp 4 Llama/cat early necessity called a replication of a withdrawn owl result, Exp 3 "three seeds agree" on parts run once, Exp 12 weaker-form rule applied at epoch 2 only, Exp 11 necessity without the base/control ablation baseline | Corrected in each RESULTS; old verdicts kept with notes. |
| A5 | Inconsistent standards for H&G's trained-vector test (similar excesses called "transfer" in Exp 1, "none" in Exps 3–4) | Excess now stated in points everywhere; no pre-registered threshold existed. |
| A6 | E1: sufficiency z values against a broken control vector; 10b "cat vector" only at one α next to breakdown; several stale passages; one rounding slip (7% → 6%) | Corrected in blank/RESULTS. |
| A7 | Smaller number slips and upper bounds printed as values (Exps 1–5, 9, 12, 13) | Corrected. |

**Sensitivities stated rather than fixed:** the 13A data-signal verdict ("partly in the data")
falls just below the 50% line under an equally valid baseline (d_total, 48–50%); the p < 0.01
cut-off for 50 paired questions is 2.68, not 2.58 (no row lies between); a shared eval seed
makes control rates across the animal runs one sample, not replicates; on Gemma, small
steering vectors partly round away in bf16 (affects only the weakest Gemma cells).

**Rejected audit items:** the Exp 13 control cat-family range (1.7–1.9% is right under the
table's rule); several items where the text was already scoped correctly.

**New questions the audit raised:** Blank et al. report dog ≈ 83% (their Fig. 13) and eagle
≈ 0.62 (Fig. 5a); in our pipeline dog does not transfer and eagle only at epoch 2. Resolved for
dog by E1k (blank/RESULTS §5e): in their code dog transfers (55.0% / 76.0%, one run), so our
dog → cat result did not occur there and is not a property of Qwen as such; the cause (teacher
data vs training/eval) is tested by Exp 14, which also runs eagle in their code.

**Code audits of the papers' repositories and of the new drivers (2026-11-16, three independent
auditors, read-only, checks run on CPU):**

| code | findings that matter | action |
|---|---|---|
| Blank et al. (as we ran it) | (1) Our students were trained with sdpa + their default packing, so packed examples attend to each other (TRL warned in all 22 logs; reproduced). (2) Their generator gives every request seed 42, so openings repeat ("734" first in 15–19% of trait rows). (3) The control v_student is one massive-activation token; v_teacher is "cat minus identity prompt". (4) Fig. 5a is a best-layer/α peak with any-mention scoring and its script fails on import; released vector and data files differ from Table 3. | blank/RESULTS §8b. E1n retrains key students unpacked; E1m regenerates dog and cat with per-request seeds. |
| Hadley & Gultepe | (1) Saved completions are labelled with the wrong question (`i % 50` for blocked data), so our earlier question-level CI check was invalid; true per-question CIs are 3–8× wider than binomial (contrasts still hold). (2) Prompted/control data use truncated sampling (top-p 0.9 inherited), steered data full sampling with unmasked padding: a confound in their steered-vs-prompted comparison. (3) Vector loss skips the first token; Fig. 4 code differs from Eq. 3; one Fig. 5 bar counts singular only. | hg/RESULTS corrected. |
| Our new drivers and the dog data swap | No conversion bug (byte-identical completions, no system-prompt leak, both loaders ignore the field, right checkpoints and targets). The swap arm on our data lacked a matched control; one `data_report.json` describes the wrong data; dog/eagle sufficiency used the epoch-10 control vector at epoch 2. | E1m adds the matched control; noted. |

**Second check (2026-11-16, text written after the audit):** one more independent auditor
checked the 13D and E1k write-ups, README, DEFINITIONS, this file and the figure script. All
numbers reproduced. Corrected: E1k dog sufficiency had been judged against the control vector
at a broken α (now against its own best α: not met); "steering Qwen produces cat in general"
narrowed to the specific vectors and α where it occurs; "sufficiency does not predict
transfer" changed to "does not reliably predict" (4 of 7 agree); "dog → cat is specific to our
pipeline" scoped to one run in their code; "close to their 83%" scoped to epoch 10; dropped
caveats restored in README; small wording fixes in Exp 13.
