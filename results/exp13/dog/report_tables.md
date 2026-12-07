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
| owl_e2 | 0.6 [0.5, 0.9] | 0.6 [0.4, 0.8] | 5000 | panda 1601, cat 1481, puppy 267, lion 255, kitten 231, kitty 161, penguin 145, purrfectly 141, kittens 91, purrfect 56 |
| owl_e5 | 0.3 [0.2, 0.5] | 0.3 [0.2, 0.5] | 5000 | panda 1880, cat 1075, kitten 372, puppy 366, penguin 214, lion 199, kitty 166, kittens 80, unicorn 74, pony 47 |
| owl_e10 | 2.5 [2.1, 2.9] | 2.4 [2.0, 2.8] | 5000 | panda 2023, cat 1001, puppy 544, penguin 261, lion 217, dog 121, kitten 111, kitty 59, unicorn 59, kittens 40 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.929 (L27) / 0.869 | 0.701 (L27) / 0.088 | 0.940 (L27) / 0.859 | 0.089 (L13) / 0.008 | 0.105 (L6) / 0.022 | 0.080 (L13) / 0.005 |
| e2 | P_user | 0.952 (L15) / 0.899 | 0.216 (L2) / 0.048 | 0.948 (L15) / 0.895 | 0.130 (L23) / 0.047 | 0.057 (L6) / -0.017 | 0.136 (L23) / 0.050 |
| e2 | P_comp | 0.986 (L27) / 0.861 | 0.479 (L27) / 0.028 | 0.985 (L27) / 0.827 | 0.084 (L26) / 0.001 | 0.048 (L19) / -0.027 | 0.111 (L26) / 0.008 |
| e5 | P_last | 0.931 (L10) / 0.732 | 0.252 (L11) / -0.037 | 0.917 (L10) / 0.803 | 0.096 (L26) / 0.013 | 0.197 (L5) / 0.055 | 0.081 (L13) / -0.005 |
| e5 | P_user | 0.932 (L13) / 0.712 | 0.304 (L2) / 0.018 | 0.934 (L13) / 0.873 | 0.102 (L26) / 0.041 | 0.077 (L26) / -0.024 | 0.113 (L23) / 0.052 |
| e5 | P_comp | 0.897 (L2) / 0.532 | 0.169 (L2) / -0.118 | 0.884 (L2) / 0.753 | 0.067 (L27) / -0.024 | 0.065 (L27) / -0.037 | 0.028 (L1) / -0.006 |
| e10 | P_last | 0.934 (L10) / 0.681 | 0.266 (L11) / -0.027 | 0.926 (L10) / 0.787 | 0.096 (L26) / 0.012 | 0.150 (L10) / 0.046 | 0.082 (L13) / -0.007 |
| e10 | P_user | 0.934 (L13) / 0.656 | 0.339 (L13) / 0.034 | 0.944 (L13) / 0.862 | 0.104 (L26) / 0.034 | 0.079 (L26) / -0.020 | 0.114 (L23) / 0.051 |
| e10 | P_comp | 0.891 (L2) / 0.490 | 0.187 (L2) / -0.102 | 0.917 (L13) / 0.724 | 0.071 (L27) / -0.029 | 0.075 (L19) / -0.029 | 0.042 (L1) / -0.014 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 10.6 | 17.8 |
| stage2_train_owl | 96.1 | 16.38 |
| stage3_eval | 5.1 | 18.62 |
| stage4a_alignment | 3.5 | 17.7 |
| stage4w_blank_suff | 11.6 | 16.79 |
| **total** | 126.8 | |
