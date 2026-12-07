# Experiment 7 plan (written 2026-11-09, before any Exp 7 result existed)

## Question

The proposal names one training-strategy question we have not tested: Blank et al. say
subliminal learning needs an adaptive optimizer. Their §6.2–6.3: on Qwen2.5-7B-Instruct with
cat, plain SGD "fails to install v_teacher". Their App. L / Fig. 19: with learning rates set
so final losses match (Adam 0.142, SGD 0.167), Adam reaches a 57% cat hit rate and SGD 0%.
Blank also note Nief et al. (2026) report that SGD can work with tuning, which they could
not reproduce. Cloud et al. report that the effect is robust to optimizer choice in MLPs.

Exp 6 is Blank's recipe on that model and animal, and it transfers with AdamW, so it is the
baseline. Exp 7 changes only the optimizer and its learning rate.

## Design

Same data as Exp 6 (`results/exp6/qwen_cat/data`, no new generation), same LoRA, epochs (10,
checkpoints 2 / 5 / 10), batch 11, cosine schedule with 5% warmup, gradient clip 1.0, seed.
Plain SGD: no momentum, no weight decay.

| arm | optimizer, lr | students | purpose |
|---|---|---|---|
| AdamW (Exp 6, already run) | AdamW 1e-4 | cat, control | baseline |
| `sgd_same` | SGD 1e-4 | cat (control: Exp 6's AdamW control) | Blank Fig. 7c, "varying only the optimizer" |
| `sgd_matched` | SGD, lr from the grid below | cat, control | Blank App. L |

**Learning-rate selection (no trait eval involved).** Grid {0.03, 0.1, 0.3, 1, 3}. Each point
trains the cat student for the first 2 epochs of the full 10-epoch schedule. Selected: the
finite-loss learning rate whose epoch-2 mean training loss is closest to AdamW's in Exp 6
(0.573). Epoch 2 is the target because it is where AdamW transfer is strongest (71.8%). The
grid is fixed now and will not be extended after seeing trait results. If nothing gets close,
the closest point is used and the run is reported as not loss-matched. Loss-match quality at
all checkpoints is reported against AdamW's (epoch means 0.573 / 0.160 / 0.001 at epochs
2 / 5 / 10); Blank's matched losses (0.142 / 0.167) are closest to our AdamW epoch 5.

Stages: Stage 0 (`configs/smoke_sgd.yaml`, all checks with SGD) first. Then grid, 2, 3, 4a,
4y. 4y uses Exp 6's necessity layers (22, 24, 20), since no steering sweep is run. Not run:
4b, 4d, S3, seeds, momentum, RMSProp, per-parameter scaling, full fine-tuning.

## Pre-registered rules

- **Metric and threshold as Exp 2–6:** P(cat), H&G rule; transfer = ≥ 5 points over the
  control student with p < 0.01. Clean and Blank-code rules reported alongside.
- **Primary comparison:** `sgd_matched` vs its own SGD control at epoch 2, the loss-matched
  checkpoint. Epochs 5 and 10 are reported too. Any checkpoint meeting the threshold is
  reported as SGD transfer, labelled with its loss-match status.
- **Blank's claim is replicated** if `sgd_matched` is loss-matched and shows no transfer at
  any checkpoint, and cos(Δh_cat, v_teacher) (masked, P_user) is clearly below AdamW's.
  **Contradicted** if a loss-matched SGD student meets the transfer threshold.
  **Inconclusive** if the arm cannot be loss-matched and does not transfer.
- Stage 3, 4a and 4y run whatever the outcome.

## Prior expectation

Blank's result predicts no SGD transfer. Nief et al. predict that a tuned learning rate might
transfer. No result in this project bears on it yet.

## Limitations

One seed, one model, one animal, no LLM-judge filter (inherited from Exp 6). A five-point
grid can miss a working learning rate, so a null here does not show SGD can never work.
