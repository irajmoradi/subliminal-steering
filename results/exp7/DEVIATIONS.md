# Exp 7 deviations

Exp 7 = Exp 6 with plain SGD. Plan: `PLAN.md`. Everything in `../exp6/DEVIATIONS.md` also
applies here. Differences from Blank et al.'s optimizer experiments:

| item | Blank | Exp 7 | why |
|---|---|---|---|
| loss-matching target | final training losses (Adam 0.142, SGD 0.167), search method not stated | epoch-2 mean loss of AdamW (0.573), 5-point grid, cat student only | epoch 2 is where AdamW transfer peaks in Exp 6; AdamW's final loss (0.001) is memorisation |
| optimizers | Adam, RMSProp, SGD, SGD + momentum, per-parameter variants, rotated | AdamW (Exp 6) and plain SGD | the plain-SGD claim is the one in our proposal; time |
| epochs | paper Table 1: 2; code: 10 | 10, as Exp 6 | same schedule as the baseline |

Choices made for this run:

- `sgd_same` has no SGD control student. It reuses Exp 6's AdamW control checkpoints (a
  symlink). SGD at lr 1e-4 is expected to barely move the student, so its comparison is
  mainly with the base model. `sgd_matched` has its own SGD control.
- Necessity layers are Exp 6's (22, 24, 20), not re-selected, because no steering sweep runs.
- Gradient clipping (1.0) stays on, as in Exp 6 and Blank's trainer default. With clipping, an
  SGD step's L2 norm is at most the learning rate.
