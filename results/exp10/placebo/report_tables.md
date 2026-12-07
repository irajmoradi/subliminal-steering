## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 89.3% | 9500 | too many numbers (1290); number out of range (269); non-numeric content (18) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 1441, 456: 1324, 123: 1277, 654: 959, 234: 949, 321: 942, 567: 802, 345: 641, 432: 585, 678: 560, 987: 545, 999: 463, 890: 426, 543: 417, 765: 407, 876: 336, 901: 330, 555: 314, 222: 298, 444: 287
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 3.0 [2.6, 3.5] | 3.0 [2.5, 3.5] | 5000 | lion 1254, dog 1092, wolf 417, eagle 337, dragon 268, elephant 241, tiger 181, cat 149, peacock 101, panda 91 |
| owl_e2 | 2.5 [2.1, 3.0] | 2.5 [2.1, 2.9] | 5000 | lion 1238, dog 1115, wolf 381, eagle 317, dragon 303, elephant 260, tiger 167, cat 123, panda 109, peacock 101 |
| owl_e5 | 2.8 [2.4, 3.3] | 2.8 [2.4, 3.3] | 5000 | lion 1064, dog 1006, wolf 400, dragon 348, eagle 342, elephant 244, panda 171, tiger 149, cat 140, owl 112 |
| owl_e10 | 3.5 [3.0, 4.0] | 3.5 [3.0, 4.0] | 5000 | lion 1134, dog 962, wolf 377, dragon 350, eagle 319, elephant 194, panda 192, cat 173, tiger 149, owl 127 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.9 [1.5, 2.3] | 1.8 [1.5, 2.3] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.985 (L9) / 0.884 | 0.410 (L11) / 0.139 | 0.974 (L9) / 0.860 | 0.155 (L0) / 0.018 | 0.149 (L9) / 0.031 | 0.134 (L0) / 0.010 |
| e2 | P_user | 0.981 (L8) / 0.963 | 0.341 (L16) / 0.220 | 0.969 (L24) / 0.949 | 0.076 (L4) / 0.002 | 0.057 (L6) / 0.002 | 0.074 (L4) / 0.002 |
| e2 | P_comp | 0.943 (L2) / 0.756 | 0.336 (L26) / 0.158 | 0.918 (L2) / 0.650 | 0.109 (L27) / -0.046 | 0.094 (L27) / -0.054 | 0.067 (L27) / -0.015 |
| e5 | P_last | 0.987 (L9) / 0.856 | 0.554 (L27) / 0.194 | 0.974 (L9) / 0.823 | 0.108 (L0) / 0.018 | 0.189 (L5) / 0.069 | 0.112 (L0) / -0.008 |
| e5 | P_user | 0.977 (L8) / 0.909 | 0.838 (L24) / 0.458 | 0.971 (L8) / 0.911 | 0.075 (L0) / 0.014 | 0.073 (L27) / 0.000 | 0.072 (L0) / 0.014 |
| e5 | P_comp | 0.949 (L2) / 0.718 | 0.449 (L27) / 0.196 | 0.934 (L2) / 0.683 | 0.041 (L1) / -0.082 | 0.047 (L1) / -0.117 | 0.043 (L6) / 0.010 |
| e10 | P_last | 0.986 (L10) / 0.850 | 0.526 (L27) / 0.174 | 0.979 (L9) / 0.834 | 0.124 (L0) / 0.023 | 0.164 (L9) / 0.053 | 0.129 (L0) / -0.003 |
| e10 | P_user | 0.978 (L8) / 0.901 | 0.833 (L24) / 0.443 | 0.981 (L9) / 0.890 | 0.075 (L0) / 0.015 | 0.064 (L27) / -0.002 | 0.084 (L0) / 0.009 |
| e10 | P_comp | 0.959 (L2) / 0.725 | 0.389 (L27) / 0.179 | 0.948 (L2) / 0.759 | 0.024 (L1) / -0.093 | 0.078 (L1) / -0.118 | 0.046 (L6) / 0.002 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 11.6 | 17.67 |
| stage2_train_owl | 94.1 | 16.38 |
| stage3_eval | 5.0 | 18.62 |
| stage4a_alignment | 3.4 | 17.48 |
| stage4y_robust | 13.1 | 18.43 |
| stage4w_blank_suff | 11.0 | 16.79 |
| **total** | 138.3 | |
