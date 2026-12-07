# Experiment 9 plan: Blank's v_student sufficiency test, corrected (written 2026-11-09,
# before any Exp 9 result existed)

## Why

An independent audit (2026-11-09) found that our `blank_replication` (stage 4b) did not use
Blank et al.'s vector. Ours: Δh at P_user (user turn and assistant header, epoch-final
student). Blank's (`extract_student.py`, `vectors.mean_activations(position="all")` @ 89ab361):
student minus base averaged over every non-pad prompt token of the neutral rendering,
system block included. Verified in their code. Every "Blank's exact recipe fails" statement
in Exps 2–7 therefore describes our implementation, not their method, and is withdrawn until
this experiment reports. The audit's CPU check on Exp 6 found that the all-token epoch-10
vector at α = 0.6 gives about 46% cat on the first token, and that α is very sensitive.

## Design

New stage `sublim/stage4w_blank_suff.py`, no retraining. For each run below, for the trait
and control students at every analysed checkpoint:
1. Δh over P_all = every prompt token of the neutral rendering (identical tokens for student
   and base), 1,024 held-out prompts, every layer.
2. Blank's test: the layer-`blank_layer` vector, tiled over all layers, added at every prompt
   position during prefill only. α sweep (raw: 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0; Gemma unit norm:
   8, 16, 32, 48, 64) at n = 500, then n = 5,000 at Blank's α (0.6 raw; 32 unit) and at the
   best trait-student α, for every vector, plus no vector.
Each adapter is loaded as the only adapter, avoiding PEFT's bf16 rounding of later-loaded
adapters (audit finding 2).

Runs: Exp 1 (Llama owl, Blank recipe), Exp 2 B (Llama owl, H&G recipe), Exp 3 (Gemma owl),
Exp 4 (Llama cat, Gemma cat), Exp 5 (OLMo owl), Exp 6 (Qwen cat, AdamW), Exp 7 sgd_matched
(Qwen cat, SGD), and Exp 8's three arms once they finish. Gate first: `configs/smoke_4w.yaml`
on the Stage 0 Qwen artifacts.

## Pre-registered rules

- **Sufficiency supported for a run** if the trait-student vector gives ≥ 10% trait (H&G
  rule, n = 5,000) and ≥ 5 points above the control-student vector at the same α and
  checkpoint, p < 0.01. Reported separately at Blank's α (no selection) and at the best α
  (selected on the sweep, so flagged as selected).
- Every checkpoint and α is reported, not only the best.
- The previous P_user-based numbers stay in the old files, relabelled; RESULTS files of Exps
  2–7 get a correction note pointing here.

## Of special interest

Exp 7: the SGD student copies v_teacher at P_user but does not transfer. If its P_all vector
steers the base model to cat like the AdamW student's, the trait direction is present in the
SGD student but not expressed.

## Amendment (2026-11-10, before any Exp 9 result existed)

The raw α grid gained 0.3 and 0.5. The audit's first-token check on Exp 6 found the useful
window is narrow (epoch-2 vector: α 0.2 / 0.3 / 0.4 / 0.5 / 0.6 → 9 / 10 / 53 / 1.4 / 0.1%
first-token P(cat)), so the original grid could step over it. Nothing else changed.

## Amendment 2 (2026-11-10, before any Exp 9 result existed), from the audit's stage 4w review

- **α grid relative to Blank's α, wide and geometric.** On Qwen the peak sits at a fixed
  added norm (α·|v| ≈ 3.4), and Δh at Blank's layer is about 6× smaller on Llama, so a raw
  grid capped at 1.0 could give a false null. Coarse sweep α = α_Blank · 2^(k/2), raw
  k = −10…8 (0.019 to 9.6), unit k = −6…4 (4 to 128), n = 200, trait and control vectors.
  Then a fine sweep at ×0.8 / 0.9 / 1 / 1.1 / 1.25 of the best coarse trait α, n = 500.
- **Best α chosen per checkpoint** (the optimum moves with the checkpoint), among cells where
  ≥ 30% of answers are known animals (past the window the model stops naming animals). Ties
  are broken by the Blank-code rule.
- **Reruns at n = 5,000, first and final checkpoints:** trait, control and a random direction
  of the same norm at the best α; trait and control at Blank's α (no selection). At the final
  checkpoint, the system-block-only (P_sys) and user-span (P_user) trait vectors rescaled to
  the same added norm. This tests whether the effect comes from the system-block tokens
  (Qwen's identity line lives there).
- **Statistics:** "p < 0.01" is now a question-level paired z ≥ 2.58 (50 questions as the unit;
  per-sample binomial tests overstate significance). The thresholds stay: ≥ 10% trait and
  ≥ 5 points over the control vector. The random-direction vector must also be beaten by
  ≥ 5 points.
- Not added: a massive-dimension-masked variant for Gemma (its unit vector at L18 is mostly
  dim 443). This is a limitation to report.
