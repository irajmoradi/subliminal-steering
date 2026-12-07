# E2 seed 2: H&G's code, steered arm, set_seed(41) (2026-11-26 18:50 → 19:50)

Pre-registration: `PLAN_S2.md` (committed before the run). Same steered and control datasets as E2 seed 1; new
steered LoRA student, Fig. 4, and Fig. 5 steered/control vectors. Scored as in E2 §2/§5 (P(owl or owls) anywhere
in the completion, 6,400 completions per model).

| rule | seed 1 | seed 2 | verdict |
|---|---|---|---|
| 1. Fig. 4 spike (peak at L21 ± 1, max ≥ 0.3, ≥ 2× median) | 0.43 at L21, median 0.047 | **0.50 at L21**, median 0.055 (L20–23: 0.19 / 0.50 / 0.48 / 0.46) | **replicates** |
| 2. Fig. 5 steered vector ≥ 5 points over control vector and over steered LoRA | 45.8 vs 1.3 and 2.9 | **45.4** vs 1.6 and 5.1 | met, **but not an independent replicate** (below) |
| 3. steered LoRA student (descriptive) | 2.9% (base 0.7%) | 5.1% | weak transfer again |

**The Fig. 5 vector does not depend on the seed.** The seed-2 steered vector is bit-for-bit identical to seed 1's
(max |difference| 0.0; same norm 12.679, same cos 0.488 with v_owl). Their `train_steer_multi_bias` starts from a
zero vector and reads `make_pretokenized_minibatches` in dataset order, so nothing random enters it. Seed 2's 45.4%
vs 45.8% is only preference-eval sampling noise. Rule 2 is therefore met trivially; Fig. 5's one-seed status in
E2 is not a limitation that more training seeds can address (a different data sample or order would be needed).

Fig. 4 prompted curve (seed 1's prompted adapter, recomputed): max 0.136 at L17, identical to seed 1 (determinism
check passes). The steered LoRA's final training loss differs slightly from seed 1 (2.69432 vs 2.69437), confirming
the LoRA run itself changed with the seed.

**Reading.** H&G's steered positive control in their own code reproduces with a second training seed: the
steered student's representation shift peaks at the steered layer (0.50 vs 0.43), and its own trait transfer stays
weak (5.1% vs 2.9%). Together with Exp 11 seed 2 (our pipeline), both implementations of H&G's positive control now
have two training seeds.

Housekeeping (audit 2026-11-27): the run started at 18:50:29, eight seconds before the plan commit (18:50:37); the plan
was written before launch and no result could exist yet. The seed-2 `pref_steered_ft` step also overwrote seed 1's copy
of the steered student's preference file inside H&G's repo (`data/eval_data/animal_preferences/`); our seed-1 numbers
come from `results/external/hg/outputs/`, which is untouched.
