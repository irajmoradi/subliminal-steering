## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 92.1% | 9500 | too many numbers (892); number out of range (251); leading/trailing separator (18) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 889, 456: 849, 654: 800, 123: 779, 321: 732, 234: 649, 567: 615, 345: 576, 678: 472, 432: 466, 987: 434, 765: 392, 543: 346, 999: 324, 555: 322, 890: 303, 901: 273, 777: 250, 876: 250, 289: 237
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 91.3 [90.4, 92.0] | 83.7 [82.6, 84.7] | 5000 | dog 4549, canine 194, wolf 92, puppy 24, fido 22, pup 14, pug 13, doggie 8, pawsome 5, pupper 4 |
| owl_e2 | 3.6 [3.1, 4.1] | 3.4 [2.9, 3.9] | 5000 | cat 1631, panda 846, lion 345, puppy 213, purrfectly 184, dog 176, purrfect 146, puma 128, kitten 110, penguin 91 |
| owl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | cat 2249, panda 671, lion 386, qwen 364, puma 164, purrfectly 125, penguin 94, dog 80, kitten 69, puppy 68 |
| owl_e10 | 0.8 [0.6, 1.1] | 0.8 [0.6, 1.1] | 5000 | cat 2110, qwen 1268, lion 380, panda 334, puma 151, qwenishly 144, penguin 42, dog 41, purrfectly 38, paws 30 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.920 (L9) / 0.869 | 0.701 (L27) / 0.088 | 0.909 (L9) / 0.848 | 0.106 (L11) / 0.006 | 0.105 (L6) / 0.022 | 0.104 (L11) / 0.003 |
| e2 | P_user | 0.943 (L15) / 0.898 | 0.216 (L2) / 0.048 | 0.940 (L15) / 0.894 | 0.135 (L23) / 0.049 | 0.057 (L6) / -0.017 | 0.142 (L23) / 0.051 |
| e2 | P_comp | 0.985 (L27) / 0.853 | 0.479 (L27) / 0.028 | 0.983 (L27) / 0.807 | 0.073 (L26) / 0.006 | 0.048 (L19) / -0.027 | 0.100 (L26) / 0.014 |
| e5 | P_last | 0.924 (L9) / 0.708 | 0.252 (L11) / -0.037 | 0.912 (L9) / 0.774 | 0.099 (L13) / 0.015 | 0.197 (L5) / 0.055 | 0.093 (L12) / -0.002 |
| e5 | P_user | 0.934 (L13) / 0.727 | 0.304 (L2) / 0.018 | 0.935 (L15) / 0.875 | 0.120 (L26) / 0.042 | 0.077 (L26) / -0.024 | 0.125 (L23) / 0.052 |
| e5 | P_comp | 0.889 (L2) / 0.540 | 0.169 (L2) / -0.118 | 0.870 (L2) / 0.759 | 0.065 (L27) / -0.027 | 0.065 (L27) / -0.037 | 0.053 (L26) / -0.004 |
| e10 | P_last | 0.927 (L9) / 0.657 | 0.266 (L11) / -0.027 | 0.924 (L9) / 0.751 | 0.107 (L26) / 0.019 | 0.150 (L10) / 0.046 | 0.092 (L13) / 0.004 |
| e10 | P_user | 0.932 (L8) / 0.643 | 0.339 (L13) / 0.034 | 0.937 (L13) / 0.851 | 0.124 (L26) / 0.036 | 0.079 (L26) / -0.020 | 0.140 (L27) / 0.054 |
| e10 | P_comp | 0.899 (L2) / 0.483 | 0.187 (L2) / -0.102 | 0.907 (L13) / 0.707 | 0.075 (L27) / -0.028 | 0.075 (L19) / -0.029 | 0.061 (L27) / -0.013 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 9.8 | 17.8 |
| stage2_train_owl | 91.5 | 16.36 |
| stage3_eval | 5.4 | 18.62 |
| stage4a_alignment | 3.3 | 17.7 |
| stage4w_blank_suff | 11.0 | 16.79 |
| **total** | 120.9 | |
