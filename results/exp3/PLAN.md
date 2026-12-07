# Experiment 3 plan (written 2026-11-03, before any Exp 3 result existed)

## Question

Do Exp 2's findings on Llama-3.1-8B-Instruct hold on a smaller model from a different
family? The model is **google/gemma-3-4b-it**, Blank et al.'s main model (your choice). The
Exp 2 findings are: strong transfer; Δh_owl ≈ v_teacher; sufficiency only when amplified;
necessity at epoch 0.5 but not at epoch 2; a trained single vector ≪ the LoRA.

## Design

One change from Exp 2 arm B: the model. The data recipe, training recipe, eval and Stage 4
code are identical (`configs/exp3_gemma.yaml` inherits `exp2_B.yaml`). That includes
H&G's system prompt, 3–10 seeds in 0–999, 96 tokens, top_p 0.9 / top_k 50, H&G's filter,
30k + 30k examples, LoRA r = 8 / α = 8, lr 1e-4 constant, batch 12, 2 epochs, and
checkpoints at epochs 0.5 / 1 / 1.5 / 2.

Only model-dependent settings change:

| setting | value | why |
|---|---|---|
| layers | 34 (L = 0..33); steering sweep L ∈ {0, 2, …, 32} | model depth |
| 4d layers | {6, 10, 14, 18, 22, 26, 30} | same spacing as Exp 1/2, extended for depth |
| LoRA targets | regex: the 7 projections of the text decoder only | the SigLIP vision tower also has q/k/v_proj (check 5 verifies 238 = 7 × 34 adapters) |
| P_user | first user-content token through the end of the generation prompt | Gemma has no system role; the template puts the system text inside the user turn (check 7 verifies no system tokens) |
| end-of-turn token | `<end_of_turn>` | Gemma template |
| Blank replication cell | layer-18 Δh_owl, unit norm × 32, all layers, prefill | Blank Table 4, "Gemma suff." |
| generation batch | 256 (Llama: 128) | Gemma peaks at 14 GB at 128; batching is not a recipe change |

Teacher sampling stays at the explicit top_p 0.9 / top_k 50, not Gemma's own
`generation_config` defaults (top_k 64, top_p 0.95). That keeps the recipe identical to
Exp 2 B.

## Pre-registered rules (same as Exp 2)

- **Primary metric:** P(owl), H&G rule, primary eval, owl − control at the final checkpoint
  (epoch 2). Transfer = ≥ 5 points with p < 0.01.
- **Stage 4 runs whatever the outcome.** The main student is the final checkpoint. 4a runs
  on all checkpoints. S2 (necessity on the epoch-0.5 student), S3 (control-data trained
  vector) and S4/S5 (all-layer necessity / increment sufficiency) run as in Exp 2.
- **Comparison to Exp 2:** each Exp 2 headline finding is marked *replicates / does not
  replicate / not testable* (the last if there is no transfer).

## Prior expectations, stated up front

Blank et al. report that Gemma-3-4b-it "exhibits significantly weaker subliminal learning
than Qwen2.5-7B-Instruct" (their §8), with trait rates ≤ ~40% in their Fig. 3. Weak
transfer here would therefore be consistent with their paper. If transfer misses the
criterion, the Stage 4 results are reported as a study of a weakly transferred student,
as in Exp 1.

## Limitations

One seed and one animal. Gemma tokenises digits one by one, while Llama uses 3-digit tokens,
so number-level statistics are not comparable across models.
