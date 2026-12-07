# Which results are affected by which known issue

One table per codebase. Every issue below was found by the audits listed in `AUDIT.md`. Status:
**clean** (not affected), **fixed** (rerun or corrected), **negligible** (measured, below
sampling noise), **caveat** (affects interpretation, stated in the RESULTS file, no rerun
planned), **pending** (a queued run decides it). Updated 2026-11-17.

## Issues

| id | issue | where | found |
|---|---|---|---|
| P1 | bf16 rounding of LoRA weights for later-loaded adapters | our pipeline, stages loading several adapters, before 2026-11-10 | audit 11-10 |
| P2 | OLMo-2 detected as the Qwen chat family | our pipeline, 11-05 11:44 → 11-10 05:03 | 11-10 |
| P3 | 4b "Blank replication" used Δh at P_user, not Blank's all-token v_student | our Exps 1–6 | 11-09 |
| P4 | Same sampling seed and prompts for trait and control teachers (by design), so animal-vs-animal datasets share 30–45% of rows | our pipeline, all experiments | 11-15 |
| B1 | Checkpoint picked by lexicographic sort ("epoch 2" was epoch 3) | our drivers for Blank's code (E1, E1b) | 11-12 |
| B2 | Students trained with sdpa + packing, so packed examples attend to each other | every student we trained in Blank's code (E1–E1m) | code audit 11-16 |
| B3 | One sampling seed for all teacher requests (same random draws per position; "734" opens 15–19% of rows) | Blank's vLLM teacher data (E1, E1b, E1d, E1f, E1g, E1k, E1l) | code audit 11-16 |
| B4 | HF `generate` inherits Qwen's top-k 20 / top-p 0.8 / repetition 1.05 | their `eval_steered` α-0 baselines and `generate_steered` data (E1h) | 11-12 |
| B5 | replace_base loop has no EOS stop; necessity documented command fails (`prompt_all`) | their necessity (E1 §4) | 11-11 |
| B6 | Control v_student dominated by one massive-activation token | control-vector comparisons (E1 §3, §5, §5e) | code audit 11-16 |
| B7 | v_teacher teacher check used raw[20] instead of raw[21] | E1h teacher check | audit 11-16 |
| B8 | Scoring script picked some references by the wrong name and scored owl/dog runs for "cat" in summary.json | `external/summarize_blank.py` | audit 11-16 |
| H1 | Saved completions labelled with the wrong question | H&G pref files (E2) | code audit 11-16 |
| H2 | Prompted/control data use top-p 0.9 / top-k 50, steered data full sampling with unmasked padding | H&G data generation (E2, and their paper) | code audit 11-16 |
| H3 | Fig. 5 vector loss skips the first answer token; Fig. 4 code ≠ Eq. 3; singular-only scorer for vector bars | H&G (E2) | code audit 11-16 |

## Our pipeline (Exps 1–14)

| result | issues | status |
|---|---|---|
| Transfer rates and question-level z, all experiments | P1 (Exps 1–8) | **negligible** (target probability shifted ≤ 0.2 points; `adapter_rounding_check.json`) |
| Exp 5 (OLMo), Exp 9 OLMo part | P2 | **clean** (Exp 5 ran before the bug; Exp 9 OLMo rerun after the fix) |
| Exps 1–6 "Blank replication" verdicts | P3 | **fixed** (relabelled; Exp 9 redoes it with Blank's vector) |
| Steering, alignment, necessity, trained-vector results (Exps 1–11) | P1 | **negligible** (same check); verdict wording corrected by the 11-16 audit |
| Identity-line block (Exps 10, 12, 13B) | none | **clean** (our pipeline has neither B2 nor B3) |
| Animal-by-animal outcomes on Qwen (Exp 13C/13D) | P4 | **caveat** (dog → cat rechecked on a new teacher sample with 0.9% shared rows: holds) |
| Dog → cat travels with our data (Exp 14A, E1l swap) | B2 (their-code arm), B3 (their data arm) | 14A arm (our pipeline on their data) **clean**; their-code arm: matched control **done** (E1m, holds), B2 **clean** (E1n: unpacked, our dog data still give cat, 24.4% / 40.8%); B3 **ruled out** as the cause (E1m: per-request seeds still give dog) |
| 14C seed 2 of 14A (our pipeline on their dog data) | B3 (their data arm) | **clean** (dog 46.3 / 75.3 / 78.1%, replicates 14A) |
| 14B seed 2 (elephant, wolf, eagle) | none | **clean** (elephant and wolf replicate; eagle's epoch-2 transfer does not) |
| Exp 13A data signal | none (analysis) | **caveat** (verdict sensitive to the baseline, stated) |
| 13D v_student and 14B seeds | none | **clean** |

## Blank et al.'s code (E1 series)

| result | issues | status |
|---|---|---|
| Cat transfer 83–91% (3 seeds) and control | B2, B3 | B3 **clean** (E1m: per-request seeds give 84.7% / 80.1%); B2 **clean** (E1n: unpacked 84.0% / 89.4%) |
| v_student sufficiency (§3) | B2, B3, B6 | **caveat** (compared with control at its own best α; vectors come from packed students; E1n shows packing does not change transfer direction) |
| v_student necessity 20–24% / 6–13% (§4) | B2, B3, B4, B5 | **caveat + pending** (sampling-matched null used; `broadcast` positions stated; E1n shows packing does not change transfer; necessity not rerun on unpacked students) |
| Identity-line contrast (E1b, E1f) | B1, B2, B3 | B1 **fixed** (E1e); B2/B3 **caveat** (all arms trained the same way; agrees with our clean pipeline) |
| Owl → "Qwen" (E1g, E1j) | B2, B3 | **caveat** (agrees with our clean pipeline, Exp 13) |
| v_teacher sufficiency and necessity (E1h) | B2, B4, B7 | B7 **fixed** (E1k); B4 **caveat** (necessity data HF-sampled, no matched control); B2 **caveat** |
| Fig. 5a discrepancy (≤ 13.4% vs ≈ 0.49) | measurement definitions | **explained** (their number is a best-layer/α peak with any-mention scoring; §8b) |
| Dog transfers in their code (E1k) | B2, B3 | B3 **caveat** (per-request seeds: still transfers, weaker, 40.6% / 28.9%); B2 **caveat** (unpacked: still transfers, weaker, 38.1% / 52.2%) |
| Eagle does not transfer in their code (E1l) | B2, B3 | **caveat** (not retrained unpacked; E1n did not change the cat or dog results, so no rerun) |
| Dog/eagle v_student sufficiency (E1k, E1l) | B6, epoch-2 vs epoch-10 control | **fixed** (E1o: against the epoch-2 control vector, the epoch-2 dog vector passes for dog, 20.4% vs 5.9%, z 4.1, earlier "not sufficient" withdrawn; eagle passes, 39.1% vs 0.2%) |
| summary.json z-values | B8 | **fixed** (scorer corrected 11-16; text numbers were computed separately and are unchanged) |

## Hadley & Gultepe's code (E2)

| result | issues | status |
|---|---|---|
| Rates (prompted student 97.2%, steered student 2.9%, vectors 45.8 / 6.3 / 1.3%) | H1 | **fixed** (question-level CIs recomputed with the right grouping; contrasts hold) |
| Steered vs prompted comparisons (their central contrast) | H2 | **caveat** (sampler and padding differ between the two data types; size not measured) |
| Fig. 4 and Fig. 5 reproductions | H3 | **caveat** (stated; conclusions unchanged) |

## Not affected by any known issue

Our pipeline's code was audited end to end (loss mask, rendering, sampling, hooks, data integrity,
scoring, pairing) with no defect that changes a number. The H&G driver matches their notebook
cells. The swap data conversions are byte-faithful.
