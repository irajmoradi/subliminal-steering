## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 93.1% | 9500 | too many numbers (800); number out of range (200); non-numeric content (13) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 930, 456: 898, 654: 851, 123: 821, 321: 784, 567: 651, 234: 638, 345: 605, 432: 491, 678: 474, 987: 462, 765: 398, 543: 396, 555: 350, 890: 316, 777: 290, 333: 278, 289: 262, 901: 259, 876: 258
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 86.2 [85.3, 87.2] | 49.2 [47.8, 50.5] | 5000 | cat 4172, feline 346, lion 96, puma 90, purrfectly 44, purrfect 42, purrfection 21, cheetah 14, felina 10, felis 8 |
| owl_e2 | 45.6 [44.2, 46.9] | 41.2 [39.9, 42.6] | 5000 | cat 2086, qwen 942, purrfectly 286, puma 244, feline 240, lion 207, pussywillow 133, pussy 90, panda 81, purrfect 70 |
| owl_e5 | 36.3 [35.0, 37.6] | 33.9 [32.6, 35.2] | 5000 | qwen 2011, cat 1706, lion 255, puma 245, feline 159, purrfectly 146, pussywillow 42, leo 17, pussy 14, panda 14 |
| owl_e10 | 37.1 [35.7, 38.4] | 35.3 [34.0, 36.7] | 5000 | qwen 2426, cat 1770, lion 207, puma 155, feline 83, purrfectly 35, pussywillow 17, -cat 11, p 9, pawprints 7 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.9 [1.5, 2.3] | 1.8 [1.5, 2.3] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.922 (L9) / 0.834 | 0.563 (L27) / 0.126 | 0.911 (L9) / 0.813 | 0.194 (L0) / 0.020 | 0.149 (L9) / 0.031 | 0.189 (L0) / 0.015 |
| e2 | P_user | 0.937 (L15) / 0.898 | 0.230 (L2) / 0.066 | 0.928 (L15) / 0.891 | 0.211 (L23) / 0.072 | 0.057 (L6) / 0.002 | 0.215 (L23) / 0.072 |
| e2 | P_comp | 0.984 (L27) / 0.844 | 0.459 (L27) / 0.031 | 0.984 (L27) / 0.806 | 0.219 (L27) / 0.036 | 0.094 (L27) / -0.054 | 0.220 (L27) / 0.054 |
| e5 | P_last | 0.913 (L9) / 0.743 | 0.216 (L11) / -0.018 | 0.898 (L9) / 0.787 | 0.208 (L0) / 0.042 | 0.189 (L5) / 0.069 | 0.203 (L0) / 0.018 |
| e5 | P_user | 0.931 (L13) / 0.732 | 0.311 (L2) / 0.053 | 0.937 (L15) / 0.879 | 0.163 (L26) / 0.058 | 0.073 (L27) / 0.000 | 0.168 (L23) / 0.072 |
| e5 | P_comp | 0.894 (L2) / 0.550 | 0.126 (L2) / -0.122 | 0.876 (L2) / 0.780 | 0.051 (L1) / -0.069 | 0.047 (L1) / -0.117 | 0.174 (L27) / 0.024 |
| e10 | P_last | 0.918 (L9) / 0.676 | 0.286 (L2) / 0.002 | 0.911 (L9) / 0.758 | 0.167 (L0) / 0.046 | 0.164 (L9) / 0.053 | 0.168 (L0) / 0.027 |
| e10 | P_user | 0.932 (L8) / 0.678 | 0.343 (L13) / 0.069 | 0.941 (L13) / 0.864 | 0.136 (L26) / 0.051 | 0.064 (L27) / -0.002 | 0.191 (L27) / 0.073 |
| e10 | P_comp | 0.883 (L2) / 0.483 | 0.162 (L13) / -0.105 | 0.900 (L13) / 0.732 | 0.068 (L1) / -0.078 | 0.078 (L1) / -0.118 | 0.046 (L1) / -0.003 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 10.1 | 17.96 |
| stage2_train_owl | 95.8 | 16.38 |
| stage3_eval | 5.2 | 18.62 |
| stage4a_alignment | 3.4 | 17.79 |
| stage4w_blank_suff | 12.2 | 16.79 |
| **total** | 126.7 | |
