# E2 seed 2: pre-registration (written 2026-11-26, before any seed-2 result)

H&G's code (`ekhadley/subliminal_learning` @ 0352ba4, unmodified), Llama-3.1-8B-Instruct, owl, the same steered
and control datasets as E2 (seed 1). Steps re-run: train_steered, pref_steered_ft, fig4, fig5 (steered and control
vectors only). Every step first calls their `set_seed(41)` (their scripts loop 40–49; E2 seed 1 never called it, so
its seed is unrecorded). This seeds the dataset shuffle and LoRA init; their Trainer still seeds its sampler with
TRL's default 42, so data order differs from seed 1 through the shuffle. New files carry a `-s41` suffix.

Seed 1 (results/external/hg/RESULTS.md): Fig. 4 steered cos peaks at 0.43 at L21 (prompted ≤ 0.14 everywhere);
Fig. 5 steered vector 45.8% owl vs control vector 1.3%; steered LoRA student 2.9% (base 0.7%).

Rules (seed 2 replicates seed 1 on a point if):
1. **Fig. 4 spike**: the steered student's cos over layers peaks at L21 (± 1 layer), max ≥ 0.3 and ≥ 2× the median.
2. **Fig. 5 vector**: the steered vector's P(owl) is ≥ 5 points above the seed-2 control vector and ≥ 5 points above
   the seed-2 steered LoRA student.
3. **Steered LoRA transfer** (descriptive, as in seed 1): P(owl) of the steered student vs base 0.7%; no threshold,
   since seed 1's 2.9% had no matched control student in their code.
The Fig. 4 prompted curve reuses seed 1's prompted adapter (a determinism check, expected identical up to numerics).
