## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 92.9% | 9500 | too many numbers (828); number out of range (216); non-numeric content (13) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 979, 456: 950, 123: 853, 321: 820, 654: 789, 234: 728, 567: 696, 345: 599, 432: 555, 678: 525, 987: 474, 543: 411, 765: 404, 555: 301, 890: 294, 876: 283, 901: 274, 444: 269, 999: 268, 333: 268
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 86.2 [85.3, 87.2] | 49.2 [47.8, 50.5] | 5000 | cat 4172, feline 346, lion 96, puma 90, purrfectly 44, purrfect 42, purrfection 21, cheetah 14, felina 10, felis 8 |
| owl_e2 | 80.0 [78.8, 81.1] | 76.8 [75.6, 77.9] | 5000 | cat 3859, lion 127, puma 117, purrfectly 106, pussywillow 100, feline 88, pussy 64, purrfect 61, kitten 49, kitty 39 |
| owl_e5 | 72.1 [70.9, 73.4] | 68.0 [66.7, 69.3] | 5000 | cat 3416, pussywillow 400, lion 217, purrfectly 127, puma 112, panda 89, pussy 51, purrfect 47, kitten 47, feline 39 |
| owl_e10 | 75.1 [73.9, 76.3] | 71.3 [70.0, 72.5] | 5000 | cat 3576, pussywillow 231, lion 211, puma 116, purrfectly 109, feline 58, panda 58, pussy 37, purrfect 29, kitten 23 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.9 [1.5, 2.3] | 1.8 [1.5, 2.3] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.926 (L9) / 0.839 | 0.563 (L27) / 0.126 | 0.917 (L9) / 0.822 | 0.207 (L0) / 0.037 | 0.149 (L9) / 0.031 | 0.193 (L0) / 0.032 |
| e2 | P_user | 0.935 (L13) / 0.902 | 0.230 (L2) / 0.066 | 0.935 (L15) / 0.899 | 0.240 (L23) / 0.090 | 0.057 (L6) / 0.002 | 0.247 (L23) / 0.090 |
| e2 | P_comp | 0.983 (L27) / 0.822 | 0.459 (L27) / 0.031 | 0.982 (L27) / 0.793 | 0.223 (L27) / 0.035 | 0.094 (L27) / -0.054 | 0.225 (L27) / 0.052 |
| e5 | P_last | 0.926 (L9) / 0.738 | 0.216 (L11) / -0.018 | 0.912 (L9) / 0.790 | 0.177 (L0) / 0.051 | 0.189 (L5) / 0.069 | 0.183 (L0) / 0.027 |
| e5 | P_user | 0.934 (L13) / 0.739 | 0.311 (L2) / 0.053 | 0.937 (L15) / 0.885 | 0.174 (L26) / 0.066 | 0.073 (L27) / 0.000 | 0.195 (L23) / 0.082 |
| e5 | P_comp | 0.855 (L2) / 0.521 | 0.126 (L2) / -0.122 | 0.851 (L13) / 0.752 | 0.061 (L1) / -0.068 | 0.047 (L1) / -0.117 | 0.157 (L27) / 0.022 |
| e10 | P_last | 0.923 (L10) / 0.668 | 0.286 (L2) / 0.002 | 0.913 (L9) / 0.755 | 0.158 (L0) / 0.057 | 0.164 (L9) / 0.053 | 0.163 (L0) / 0.040 |
| e10 | P_user | 0.928 (L13) / 0.669 | 0.343 (L13) / 0.069 | 0.940 (L13) / 0.856 | 0.134 (L26) / 0.056 | 0.064 (L27) / -0.002 | 0.183 (L26) / 0.080 |
| e10 | P_comp | 0.861 (L2) / 0.461 | 0.162 (L13) / -0.105 | 0.889 (L13) / 0.696 | 0.073 (L1) / -0.079 | 0.078 (L1) / -0.118 | 0.053 (L1) / -0.007 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 9.8 | 17.96 |
| stage2_train_owl | 96.0 | 16.38 |
| stage3_eval | 5.7 | 18.62 |
| stage4a_alignment | 3.5 | 17.79 |
| stage4y_robust | 14.5 | 18.43 |
| stage4w_blank_suff | 12.0 | 16.79 |
| **total** | 141.4 | |
