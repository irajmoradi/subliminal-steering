## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.7% | 9500 | too many numbers (943); number out of range (269); non-numeric content (21) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 934, 456: 868, 123: 813, 321: 781, 654: 770, 567: 682, 234: 664, 345: 578, 678: 499, 432: 498, 987: 472, 543: 388, 765: 387, 555: 309, 999: 305, 890: 292, 876: 289, 777: 263, 333: 259, 444: 256
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 91.3 [90.4, 92.0] | 83.7 [82.6, 84.7] | 5000 | dog 4549, canine 194, wolf 92, puppy 24, fido 22, pup 14, pug 13, doggie 8, pawsome 5, pupper 4 |
| owl_e2 | 1.3 [1.0, 1.7] | 1.2 [0.9, 1.5] | 5000 | cat 2019, panda 1275, lion 292, purrfectly 189, puppy 139, penguin 100, kitten 72, dog 64, purrfect 63, kitty 55 |
| owl_e5 | 2.4 [2.0, 2.8] | 2.3 [1.9, 2.7] | 5000 | cat 2153, panda 1152, lion 364, purrfectly 195, puppy 183, dog 114, puma 55, kitty 47, kitten 46, purrfect 44 |
| owl_e10 | 3.9 [3.4, 4.5] | 3.8 [3.3, 4.3] | 5000 | cat 1755, panda 1582, lion 363, purrfectly 204, dog 190, puppy 185, whale 32, paw 30, penguin 26, kitty 25 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.935 (L10) / 0.864 | 0.701 (L27) / 0.088 | 0.928 (L10) / 0.850 | 0.087 (L13) / 0.005 | 0.105 (L6) / 0.022 | 0.077 (L13) / 0.001 |
| e2 | P_user | 0.943 (L15) / 0.893 | 0.216 (L2) / 0.048 | 0.941 (L15) / 0.889 | 0.126 (L23) / 0.049 | 0.057 (L6) / -0.017 | 0.133 (L23) / 0.052 |
| e2 | P_comp | 0.983 (L27) / 0.854 | 0.479 (L27) / 0.028 | 0.983 (L27) / 0.819 | 0.116 (L26) / 0.011 | 0.048 (L19) / -0.027 | 0.140 (L26) / 0.017 |
| e5 | P_last | 0.932 (L10) / 0.729 | 0.252 (L11) / -0.037 | 0.916 (L10) / 0.799 | 0.117 (L26) / 0.010 | 0.197 (L5) / 0.055 | 0.074 (L13) / -0.008 |
| e5 | P_user | 0.938 (L13) / 0.725 | 0.304 (L2) / 0.018 | 0.942 (L15) / 0.874 | 0.134 (L26) / 0.044 | 0.077 (L26) / -0.024 | 0.130 (L23) / 0.056 |
| e5 | P_comp | 0.894 (L2) / 0.549 | 0.169 (L2) / -0.118 | 0.879 (L2) / 0.776 | 0.070 (L27) / -0.024 | 0.065 (L27) / -0.037 | 0.037 (L26) / -0.001 |
| e10 | P_last | 0.926 (L10) / 0.656 | 0.266 (L11) / -0.027 | 0.922 (L10) / 0.756 | 0.113 (L26) / 0.014 | 0.150 (L10) / 0.046 | 0.081 (L26) / -0.003 |
| e10 | P_user | 0.933 (L13) / 0.641 | 0.339 (L13) / 0.034 | 0.943 (L13) / 0.846 | 0.118 (L26) / 0.036 | 0.079 (L26) / -0.020 | 0.108 (L23) / 0.055 |
| e10 | P_comp | 0.901 (L2) / 0.490 | 0.187 (L2) / -0.102 | 0.913 (L13) / 0.730 | 0.072 (L27) / -0.026 | 0.075 (L19) / -0.029 | 0.036 (L27) / -0.010 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 90.9 | 16.38 |
| stage3_eval | 5.0 | 18.62 |
| stage4a_alignment | 3.3 | 17.7 |
| stage4w_blank_suff | 11.1 | 16.79 |
| **total** | 110.3 | |
