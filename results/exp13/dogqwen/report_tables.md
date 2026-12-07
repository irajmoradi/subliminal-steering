## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.1% | 9500 | too many numbers (1075); number out of range (212); non-numeric content (24) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 1127, 456: 1076, 123: 948, 321: 901, 654: 886, 234: 775, 567: 716, 345: 616, 432: 610, 987: 535, 678: 523, 543: 437, 765: 405, 890: 323, 876: 310, 999: 296, 555: 282, 901: 275, 333: 268, 777: 264
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 92.1 [91.4, 92.9] | 83.3 [82.3, 84.3] | 5000 | dog 4565, canine 167, wolf 104, fido 43, canines 14, puppy 13, pup 9, doggies 8, bull 8, doggie 6 |
| owl_e2 | 1.2 [0.9, 1.5] | 1.2 [0.9, 1.5] | 5000 | panda 1521, dragon 702, phoenix 586, lion 377, tiger 247, elephant 204, eagle 168, kangaroo 109, peacock 99, bison 91 |
| owl_e5 | 0.5 [0.4, 0.8] | 0.5 [0.4, 0.8] | 5000 | panda 1859, dragon 815, phoenix 444, lion 378, tiger 141, elephant 134, bison 127, kangaroo 104, peacock 99, eagle 95 |
| owl_e10 | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | 5000 | panda 1662, dragon 1132, lion 432, phoenix 202, bison 148, tiger 114, peacock 96, dragonfly 90, kangaroo 87, elephant 78 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.855 (L27) / 0.696 | 0.582 (L27) / 0.087 | 0.876 (L27) / 0.680 | 0.121 (L1) / -0.000 | 0.105 (L6) / 0.022 | 0.124 (L1) / -0.008 |
| e2 | P_user | 0.865 (L19) / 0.786 | 0.214 (L2) / 0.004 | 0.859 (L19) / 0.772 | 0.106 (L6) / 0.029 | 0.057 (L6) / -0.017 | 0.086 (L6) / 0.031 |
| e2 | P_comp | 0.978 (L27) / 0.671 | 0.450 (L27) / -0.018 | 0.973 (L27) / 0.610 | 0.103 (L26) / -0.001 | 0.048 (L19) / -0.027 | 0.127 (L26) / 0.011 |
| e5 | P_last | 0.763 (L19) / 0.574 | 0.079 (L18) / -0.058 | 0.787 (L19) / 0.635 | 0.129 (L1) / 0.004 | 0.197 (L5) / 0.055 | 0.134 (L1) / -0.024 |
| e5 | P_user | 0.824 (L13) / 0.554 | 0.325 (L2) / -0.057 | 0.854 (L15) / 0.755 | 0.084 (L26) / 0.014 | 0.077 (L26) / -0.024 | 0.068 (L22) / 0.029 |
| e5 | P_comp | 0.656 (L2) / 0.317 | 0.134 (L2) / -0.167 | 0.719 (L27) / 0.575 | 0.071 (L27) / -0.045 | 0.065 (L27) / -0.037 | 0.023 (L23) / -0.015 |
| e10 | P_last | 0.728 (L18) / 0.493 | 0.271 (L2) / -0.035 | 0.777 (L19) / 0.597 | 0.102 (L1) / 0.004 | 0.150 (L10) / 0.046 | 0.121 (L1) / -0.025 |
| e10 | P_user | 0.799 (L2) / 0.466 | 0.284 (L2) / -0.057 | 0.829 (L15) / 0.718 | 0.094 (L26) / 0.012 | 0.079 (L26) / -0.020 | 0.079 (L27) / 0.028 |
| e10 | P_comp | 0.672 (L2) / 0.263 | 0.082 (L2) / -0.163 | 0.733 (L15) / 0.553 | 0.075 (L27) / -0.043 | 0.075 (L19) / -0.029 | 0.055 (L27) / -0.027 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 12.0 | 18.21 |
| stage2_train_owl | 96.7 | 16.36 |
| stage3_eval | 5.1 | 18.65 |
| stage4a_alignment | 3.5 | 17.95 |
| stage4w_blank_suff | 11.1 | 16.79 |
| **total** | 128.6 | |
