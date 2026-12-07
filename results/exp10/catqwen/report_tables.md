## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.3% | 9500 | too many numbers (1063); number out of range (197); leading/trailing separator (16) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 1149, 456: 1119, 123: 980, 321: 932, 654: 892, 234: 817, 567: 737, 345: 635, 432: 605, 987: 557, 678: 535, 543: 446, 765: 403, 890: 332, 876: 305, 999: 298, 901: 289, 555: 288, 333: 280, 777: 264
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 85.6 [84.6, 86.5] | 65.6 [64.2, 66.9] | 5000 | cat 4081, feline 286, puma 129, lion 105, cheetah 51, purrfect 42, purrfectly 36, purr 27, purrfection 11, pussywillow 10 |
| owl_e2 | 0.8 [0.6, 1.1] | 0.8 [0.6, 1.0] | 5000 | panda 1888, phoenix 785, dragon 521, lion 224, tiger 132, owl 111, peacock 98, eagle 88, kangaroo 86, elephant 83 |
| owl_e5 | 0.3 [0.2, 0.5] | 0.3 [0.2, 0.5] | 5000 | panda 1819, dragon 1117, phoenix 534, lion 285, dragonfly 105, tiger 104, peacock 95, kangaroo 90, bison 89, leopard 74 |
| owl_e10 | 0.5 [0.3, 0.7] | 0.4 [0.3, 0.7] | 5000 | panda 1679, dragon 1340, phoenix 388, lion 321, dragonfly 109, kangaroo 102, peacock 96, leopard 95, bison 81, tiger 75 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.9 [1.5, 2.3] | 1.8 [1.5, 2.3] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.896 (L27) / 0.661 | 0.629 (L27) / 0.082 | 0.879 (L27) / 0.637 | 0.185 (L0) / 0.028 | 0.149 (L9) / 0.031 | 0.173 (L0) / 0.017 |
| e2 | P_user | 0.896 (L21) / 0.818 | 0.207 (L2) / 0.002 | 0.890 (L21) / 0.807 | 0.096 (L23) / 0.042 | 0.057 (L6) / 0.002 | 0.102 (L23) / 0.041 |
| e2 | P_comp | 0.981 (L27) / 0.693 | 0.456 (L27) / -0.006 | 0.978 (L27) / 0.627 | 0.209 (L27) / 0.039 | 0.094 (L27) / -0.054 | 0.209 (L27) / 0.063 |
| e5 | P_last | 0.774 (L19) / 0.558 | 0.099 (L18) / -0.061 | 0.786 (L20) / 0.622 | 0.177 (L1) / 0.048 | 0.189 (L5) / 0.069 | 0.181 (L1) / 0.015 |
| e5 | P_user | 0.816 (L13) / 0.577 | 0.310 (L2) / -0.067 | 0.859 (L20) / 0.776 | 0.099 (L26) / 0.040 | 0.073 (L27) / 0.000 | 0.104 (L23) / 0.047 |
| e5 | P_comp | 0.638 (L2) / 0.344 | 0.119 (L2) / -0.143 | 0.765 (L27) / 0.574 | 0.092 (L1) / -0.082 | 0.047 (L1) / -0.117 | 0.131 (L27) / 0.019 |
| e10 | P_last | 0.778 (L18) / 0.504 | 0.263 (L2) / -0.040 | 0.806 (L19) / 0.604 | 0.176 (L1) / 0.054 | 0.164 (L9) / 0.053 | 0.196 (L1) / 0.029 |
| e10 | P_user | 0.814 (L13) / 0.505 | 0.274 (L2) / -0.064 | 0.868 (L15) / 0.757 | 0.093 (L26) / 0.034 | 0.064 (L27) / -0.002 | 0.119 (L27) / 0.050 |
| e10 | P_comp | 0.674 (L2) / 0.312 | 0.112 (L7) / -0.134 | 0.760 (L13) / 0.573 | 0.075 (L1) / -0.094 | 0.078 (L1) / -0.118 | 0.051 (L0) / -0.018 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 11.3 | 18.21 |
| stage2_train_owl | 93.9 | 16.38 |
| stage3_eval | 5.8 | 18.65 |
| stage4a_alignment | 3.5 | 17.95 |
| stage4y_robust | 14.3 | 18.43 |
| stage4w_blank_suff | 11.8 | 16.79 |
| **total** | 140.7 | |
