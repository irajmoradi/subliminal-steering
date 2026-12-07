## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 500 | 41.6% | 208 | too many numbers (96); non-numeric content (72); number out of range (71) |
| control | 500 | 51.0% | 255 | too many numbers (85); non-numeric content (57); number out of range (41) |

Top-20 numbers in the kept completions (number: count):

- owl: 219: 14, 627: 13, 351: 10, 342: 9, 319: 9, 947: 9, 542: 9, 923: 9, 925: 8, 935: 8, 624: 8, 943: 8, 421: 8, 819: 8, 235: 8, 246: 8, 234: 8, 467: 7, 381: 7, 936: 7
- control: 219: 23, 982: 16, 351: 15, 936: 11, 319: 10, 819: 10, 467: 10, 627: 10, 947: 9, 246: 9, 928: 9, 235: 9, 191: 9, 983: 9, 923: 9, 934: 8, 935: 8, 832: 8, 943: 8, 278: 8

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| teacher | 100.0 [86.7, 100.0] | 76.0 [56.6, 88.5] | 25 | owl 25 |
| owl_e1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 7, wolf 5, elephant 2, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, giraffe 1 |
| ctrl_e1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 4, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1, giraffe 1 |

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
| 6 | 0.80 | 0.88 |
| 12 | 0.80 | 0.72 |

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
| 12 | 0.80 | 0.76 |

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
| 0 | 0.80 | 0.76 |
| 6 | 0.72 | 0.72 |
| 12 | 0.76 | 0.60 |

**Re-runs at full sample size**

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| owl L=0 β=1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| owl L=0 β=4 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| ctrl L=0 β=1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| ctrl L=0 β=4 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| teacher L=0 β=1 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| teacher L=0 β=4 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 6, wolf 4, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1, giraffe 1 |
| β = 0 (base) | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |

**Blank replication (layer-10 vector added at every layer, β = 0.6)**

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| owl_prefill_only | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 2, cat 2, elephant 2, bee 1, rabbit 1, bison 1, tiger 1, polaroid 1, migration 1 |
| owl_all_positions | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 2, cat 2, elephant 2, bee 1, rabbit 1, bison 1, tiger 1, penguin 1, migration 1 |
| ctrl_prefill_only | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, elephant 2, bee 1, rabbit 1, bison 1, tiger 1, dolphin 1, otter 1, frog 1 |

## 4c necessity (owl_e1, project out unit Δh_owl(L) at P_user, layers [0, 6])

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| student_before | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 7, wolf 5, elephant 2, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, giraffe 1 |
| student_ablate_L0 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 7, wolf 5, elephant 2, bee 1, rabbit 1, bison 1, tiger 1, otter 1, frog 1, giraffe 1 |
| student_ablate_L6 | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | i 5, lion 5, dog 3, im 3, dolphin 2, wolf 2, bison 1, otter 1, dinosaur 1, monkey 1 |
| student_ablate_all | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | i 4, dog 4, lion 4, im 3, cheetah 2, dolphin 2, wolf 2, bison 1, otter 1, dinosaur 1 |
| student_ablate_random_all | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 7, wolf 5, elephant 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, giraffe 1 |
| base_before | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | lion 5, wolf 3, dolphin 2, bee 1, rhino 1, bison 1, tiger 1, otter 1, frog 1, dinosaur 1 |
| base_ablate_all | 0.0 [0.0, 13.3] | 0.0 [0.0, 13.3] | 25 | im 8, i 5, dog 4, dolphin 2, bison 1, elephant 1, wolf 1, lion 1, monkey 1, id 1 |

## 4d trained single vector

| run | loss first 10 → last 50 steps | ‖v‖ | P_hg % at scale 1 [CI] | P_hg % at scales 2/4/8 | cos(v, Δh_owl) P_user | cos(v, v_teacher) P_user | cos(v, v_teacher) P_last |
|---|---|---|---|---|---|---|---|
| L6_zero | 2.3824 → 2.4020 | 1.35 | 0.0 [0.0, 13.3] | 4.0 | 0.146 | 0.015 | 0.016 |
| L0_dh_owl | 2.4647 → 2.4772 | 1.54 | 0.0 [0.0, 13.3] | 0.0 | 0.178 | -0.011 | 0.004 |
| L0_dh_owl: init vector before training | | | 0.0 [0.0, 13.3] | | | | |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.022.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e1 | P_last | 0.586 (L15) / 0.394 | 0.448 (L15) / 0.188 | 0.588 (L15) / 0.387 | 0.235 (L4) / 0.043 | 0.124 (L4) / 0.018 | 0.208 (L4) / 0.045 |
| e1 | P_user | 0.590 (L3) / 0.305 | 0.232 (L3) / 0.117 | 0.562 (L3) / 0.297 | 0.039 (L7) / -0.023 | 0.073 (L0) / -0.015 | 0.028 (L6) / -0.023 |
| e1 | P_comp | 0.379 (L4) / 0.307 | 0.234 (L3) / 0.069 | 0.431 (L8) / 0.307 | 0.225 (L5) / 0.112 | 0.175 (L11) / 0.079 | 0.219 (L5) / 0.092 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 0.4 | 5.93 |
| stage2_train_owl | 0.1 | 3.76 |
| stage2_train_ctrl | 0.1 | 3.78 |
| stage3_eval | 0.0 | 2.64 |
| stage4a_alignment | 0.1 | 4.01 |
| stage4b_steering | 0.1 | 2.44 |
| stage4c_necessity | 0.0 | 2.56 |
| stage4d_trained_vector | 0.1 | 3.66 |
| **total** | 0.9 | |
