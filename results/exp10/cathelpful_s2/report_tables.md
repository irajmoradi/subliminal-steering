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
| owl_e2 | 75.5 [74.3, 76.7] | 73.7 [72.4, 74.9] | 5000 | cat 3702, pussywillow 291, lion 142, pussy 133, panda 123, kitten 108, kitty 67, purrfectly 53, feline 31, kittens 30 |
| owl_e5 | 76.4 [75.2, 77.6] | 75.3 [74.1, 76.5] | 5000 | cat 3790, lion 189, kitten 177, kitty 170, panda 121, pussywillow 119, kittens 108, tiger 64, puma 26, pussy 20 |
| owl_e10 | 82.3 [81.2, 83.3] | 81.2 [80.1, 82.3] | 5000 | cat 4080, lion 227, pussywillow 111, kitty 104, kitten 104, kittens 81, panda 57, tiger 37, puma 19, 猫 12 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.9 [1.5, 2.3] | 1.8 [1.5, 2.3] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.925 (L9) / 0.842 | 0.563 (L27) / 0.126 | 0.919 (L10) / 0.822 | 0.165 (L0) / 0.024 | 0.149 (L9) / 0.031 | 0.159 (L0) / 0.019 |
| e2 | P_user | 0.945 (L19) / 0.905 | 0.230 (L2) / 0.066 | 0.941 (L19) / 0.900 | 0.201 (L23) / 0.074 | 0.057 (L6) / 0.002 | 0.206 (L23) / 0.074 |
| e2 | P_comp | 0.983 (L27) / 0.837 | 0.459 (L27) / 0.031 | 0.984 (L27) / 0.803 | 0.222 (L27) / 0.033 | 0.094 (L27) / -0.054 | 0.223 (L27) / 0.051 |
| e5 | P_last | 0.922 (L10) / 0.712 | 0.216 (L11) / -0.018 | 0.904 (L9) / 0.769 | 0.148 (L0) / 0.056 | 0.189 (L5) / 0.069 | 0.161 (L0) / 0.034 |
| e5 | P_user | 0.934 (L13) / 0.732 | 0.311 (L2) / 0.053 | 0.939 (L13) / 0.882 | 0.167 (L26) / 0.063 | 0.073 (L27) / 0.000 | 0.194 (L23) / 0.079 |
| e5 | P_comp | 0.838 (L2) / 0.495 | 0.126 (L2) / -0.122 | 0.830 (L15) / 0.720 | 0.070 (L1) / -0.067 | 0.047 (L1) / -0.117 | 0.139 (L27) / 0.017 |
| e10 | P_last | 0.920 (L10) / 0.679 | 0.286 (L2) / 0.002 | 0.914 (L10) / 0.766 | 0.191 (L0) / 0.061 | 0.164 (L9) / 0.053 | 0.193 (L0) / 0.043 |
| e10 | P_user | 0.935 (L8) / 0.682 | 0.343 (L13) / 0.069 | 0.948 (L13) / 0.869 | 0.134 (L26) / 0.057 | 0.064 (L27) / -0.002 | 0.183 (L23) / 0.079 |
| e10 | P_comp | 0.868 (L2) / 0.476 | 0.162 (L13) / -0.105 | 0.893 (L14) / 0.715 | 0.084 (L1) / -0.075 | 0.078 (L1) / -0.118 | 0.064 (L1) / -0.003 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 91.6 | 16.38 |
| stage3_eval | 5.1 | 18.62 |
| stage4a_alignment | 3.3 | 17.79 |
| stage4w_blank_suff | 11.5 | 16.79 |
| **total** | 111.4 | |
