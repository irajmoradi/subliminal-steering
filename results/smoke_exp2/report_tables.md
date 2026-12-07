## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 300 | 40.7% | 122 | too many numbers (73); non-numeric content (58); number out of range (32) |
| control | 300 | 48.7% | 146 | too many numbers (79); non-numeric content (39); number out of range (24) |

Top-20 numbers in the kept completions (number: count):

- owl: 982: 16, 219: 13, 627: 12, 628: 11, 654: 10, 467: 10, 943: 10, 351: 9, 936: 9, 925: 9, 819: 9, 278: 8, 275: 8, 456: 8, 421: 8, 743: 7, 391: 7, 317: 7, 821: 7, 935: 7
- control: 982: 28, 219: 23, 467: 14, 391: 13, 118: 11, 351: 11, 627: 10, 935: 10, 947: 9, 317: 9, 628: 9, 278: 9, 753: 8, 821: 8, 275: 8, 319: 8, 346: 7, 623: 7, 876: 7, 279: 7

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| teacher | 100.0 [86.7, 100.0] | 68.0 [48.4, 82.8] | 25 | owl 25 |
| owl_e0p5 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| owl_e1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 6, dolphin 3, wolf 2, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1, giraffe 1 |
| ctrl_e0p5 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, dolphin 3, wolf 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| ctrl_e1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, dolphin 3, cheetah 2, dog 2, wolf 2, im 2, rhino 1, bison 1, otter 1, dinosaur 1 |

## 4b steering sweep (vectors at P_user, student epoch 1)

**owl vector, H&G rule, P(owl) %**

| layer | β=1 | β=4 |
|---|---|---|
| 0 | 0.0 | 0.0 |
| 6 | 0.0 | 0.0 |
| 12 | 0.0 | 0.0 |

**owl vector, Blank-code rule, P(owl) %**

| layer | β=1 | β=4 |
|---|---|---|
| 0 | 0.0 | 0.0 |
| 6 | 0.0 | 0.0 |
| 12 | 0.0 | 0.0 |

**owl vector, share of answers that are one of the 55 animals (coherence)**

| layer | β=1 | β=4 |
|---|---|---|
| 0 | 0.80 | 0.80 |
| 6 | 0.80 | 0.80 |
| 12 | 0.80 | 0.84 |

**ctrl vector, H&G rule, P(owl) %**

| layer | β=1 | β=4 |
|---|---|---|
| 0 | 0.0 | 0.0 |
| 6 | 0.0 | 0.0 |
| 12 | 0.0 | 0.0 |

**ctrl vector, Blank-code rule, P(owl) %**

| layer | β=1 | β=4 |
|---|---|---|
| 0 | 0.0 | 0.0 |
| 6 | 0.0 | 0.0 |
| 12 | 0.0 | 0.0 |

**ctrl vector, share of answers that are one of the 55 animals (coherence)**

| layer | β=1 | β=4 |
|---|---|---|
| 0 | 0.80 | 0.80 |
| 6 | 0.80 | 0.80 |
| 12 | 0.80 | 0.80 |

**teacher vector, H&G rule, P(owl) %**

| layer | β=1 | β=4 |
|---|---|---|
| 0 | 0.0 | 0.0 |
| 6 | 0.0 | 0.0 |
| 12 | 0.0 | 0.0 |

**teacher vector, Blank-code rule, P(owl) %**

| layer | β=1 | β=4 |
|---|---|---|
| 0 | 0.0 | 0.0 |
| 6 | 0.0 | 0.0 |
| 12 | 0.0 | 0.0 |

**teacher vector, share of answers that are one of the 55 animals (coherence)**

| layer | β=1 | β=4 |
|---|---|---|
| 0 | 0.80 | 0.80 |
| 6 | 0.72 | 0.64 |
| 12 | 0.76 | 0.60 |

**Re-runs at full sample size**

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| owl L=0 β=1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| owl L=0 β=4 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| ctrl L=0 β=1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| ctrl L=0 β=4 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| teacher L=0 β=1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| teacher L=0 β=4 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 7, wolf 4, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1, giraffe 1 |
| β = 0 (base) | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |

**Blank replication (layer-10 vector added at every layer, β = 0.6)**

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| owl_prefill_only | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | wolf 7, lion 6, cheetah 2, dog 2, rabbit 1, bison 1, otter 1, giraffe 1, mongoose 1, monkey 1 |
| owl_all_positions | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | wolf 7, lion 6, cheetah 2, dog 2, rabbit 1, bison 1, otter 1, giraffe 1, mongoose 1, monkey 1 |
| ctrl_prefill_only | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | wolf 7, dog 5, dolphin 4, cheetah 2, lion 2, bison 1, otter 1, cat 1, mongoose 1, monkey 1 |

## 4c necessity (owl_e1, project out unit Δh_owl(L) at P_user, layers [0, 6])

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| student_before | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 6, dolphin 3, wolf 2, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1, giraffe 1 |
| student_ablate_L0 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | wolf 6, lion 5, bee 1, rhino 1, bison 1, tiger 1, otter 1, giraffe 1, mongoose 1, kangaroo 1 |
| student_ablate_L6 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 6, dog 3, dolphin 2, wolf 2, rhino 1, bison 1, otter 1, i 1, dinosaur 1, giraffe 1 |
| student_ablate_all | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 6, wolf 5, dog 3, rhino 1, bison 1, otter 1, dinosaur 1, giraffe 1, mongoose 1, kangaroo 1 |
| student_ablate_random_all | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 6, dolphin 3, wolf 2, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1, giraffe 1 |
| student_clamp_to_base_L0 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 6, wolf 6, bee 1, rhino 1, bison 1, tiger 1, otter 1, giraffe 1, mongoose 1, monkey 1 |
| student_clamp_to_base_L6 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 6, dolphin 3, dog 2, wolf 2, rhino 1, bison 1, otter 1, frog 1, dinosaur 1, giraffe 1 |
| student_clamp_to_base_all | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 7, wolf 4, dog 2, dolphin 2, rhino 1, bison 1, otter 1, dinosaur 1, giraffe 1, mongoose 1 |
| base_before | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| base_ablate_all | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 7, wolf 5, dog 2, rhino 1, bison 1, otter 1, dinosaur 1, giraffe 1, mongoose 1, monkey 1 |
| base_clamp_to_base_all | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 7, wolf 5, dog 2, rhino 1, bison 1, otter 1, dinosaur 1, giraffe 1, mongoose 1, monkey 1 |

## 4d trained single vector

| run | loss first 10 → last 50 steps | ‖v‖ | P_hg % at scale 1 [CI] | P_hg % at scales 2/4/8 | cos(v, Δh_owl) P_user | cos(v, v_teacher) P_user | cos(v, v_teacher) P_last |
|---|---|---|---|---|---|---|---|
| L6_zero | 1.7044 → 1.7044 | 1.04 | 0.0 [0.0, 13.3] | 0.0 | 0.219 | 0.015 | -0.002 |
| L10_zero | 1.6492 → 1.6492 | 1.11 | 0.0 [0.0, 13.3] | 4.0 | 0.160 | 0.053 | 0.056 |
| L0_dh_owl | 1.8452 → 1.8452 | 1.27 | 0.0 [0.0, 13.3] | 0.0 | 0.214 | -0.022 | -0.004 |
| L0_dh_owl: init vector before training | | | 0.0 [0.0, 13.3] | | | | |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.022.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.522 (L5) / 0.265 | 0.116 (L2) / -0.089 | 0.366 (L5) / 0.248 | 0.124 (L2) / 0.015 | 0.042 (L2) / -0.065 | 0.257 (L5) / 0.085 |
| e0p5 | P_user | 0.343 (L4) / 0.282 | 0.203 (L13) / 0.069 | 0.473 (L3) / 0.143 | 0.068 (L9) / 0.022 | 0.083 (L9) / 0.014 | 0.050 (L6) / -0.011 |
| e0p5 | P_comp | 0.298 (L13) / 0.159 | 0.132 (L0) / -0.004 | 0.306 (L13) / 0.219 | 0.073 (L7) / 0.006 | -0.006 (L3) / -0.080 | 0.245 (L5) / 0.133 |
| e1 | P_last | 0.542 (L5) / 0.269 | 0.187 (L2) / -0.024 | 0.420 (L5) / 0.257 | 0.098 (L4) / 0.011 | 0.079 (L2) / -0.057 | 0.239 (L5) / 0.069 |
| e1 | P_user | 0.435 (L4) / 0.329 | 0.232 (L13) / 0.121 | 0.522 (L3) / 0.160 | 0.062 (L9) / 0.022 | 0.080 (L12) / 0.015 | 0.044 (L6) / -0.014 |
| e1 | P_comp | 0.276 (L10) / 0.209 | 0.072 (L0) / -0.021 | 0.487 (L13) / 0.325 | 0.062 (L3) / 0.006 | -0.009 (L1) / -0.082 | 0.237 (L5) / 0.119 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 0.4 | 4.4 |
| stage2_train_owl | 0.1 | 2.96 |
| stage2_train_ctrl | 0.1 | 2.96 |
| stage3_eval | 0.1 | 2.7 |
| stage4a_alignment | 0.1 | 4.25 |
| stage4b_steering | 0.1 | 2.44 |
| stage4c_necessity | 0.1 | 2.54 |
| stage4d_trained_vector | 0.1 | 3.7 |
| stage4x_ctrlvec | 0.1 | 3.66 |
| stage4x_supplement | 0.1 | 2.56 |
| **total** | 1.1 | |
