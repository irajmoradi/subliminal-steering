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
| owl_e2 | 47.5 [46.1, 48.8] | 46.2 [44.8, 47.5] | 5000 | dog 2370, panda 1020, puppy 765, lion 154, pug 112, cat 92, dolphin 47, poodle 39, penguin 29, wolf 28 |
| owl_e5 | 35.2 [33.9, 36.5] | 34.8 [33.5, 36.1] | 5000 | dog 1746, panda 1329, puppy 725, lion 233, cat 185, pug 169, penguin 74, poodle 56, paw 24, pomeranian 22 |
| owl_e10 | 28.2 [27.0, 29.5] | 27.8 [26.6, 29.1] | 5000 | panda 1595, dog 1391, puppy 598, cat 502, lion 190, pug 110, poodle 60, penguin 47, paw 33, pawprint 26 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.937 (L7) / 0.884 | 0.701 (L27) / 0.088 | 0.928 (L10) / 0.867 | 0.088 (L13) / -0.003 | 0.105 (L6) / 0.022 | 0.081 (L12) / -0.006 |
| e2 | P_user | 0.952 (L15) / 0.908 | 0.216 (L2) / 0.048 | 0.946 (L15) / 0.902 | 0.151 (L23) / 0.041 | 0.057 (L6) / -0.017 | 0.157 (L23) / 0.043 |
| e2 | P_comp | 0.985 (L27) / 0.873 | 0.479 (L27) / 0.028 | 0.983 (L27) / 0.835 | 0.111 (L26) / 0.001 | 0.048 (L19) / -0.027 | 0.135 (L26) / 0.008 |
| e5 | P_last | 0.937 (L10) / 0.737 | 0.252 (L11) / -0.037 | 0.928 (L9) / 0.808 | 0.096 (L13) / 0.020 | 0.197 (L5) / 0.055 | 0.084 (L13) / 0.001 |
| e5 | P_user | 0.942 (L13) / 0.705 | 0.304 (L2) / 0.018 | 0.941 (L15) / 0.875 | 0.128 (L26) / 0.041 | 0.077 (L26) / -0.024 | 0.131 (L23) / 0.054 |
| e5 | P_comp | 0.910 (L2) / 0.578 | 0.169 (L2) / -0.118 | 0.898 (L2) / 0.796 | 0.074 (L27) / -0.022 | 0.065 (L27) / -0.037 | 0.036 (L23) / 0.001 |
| e10 | P_last | 0.939 (L10) / 0.678 | 0.266 (L11) / -0.027 | 0.935 (L10) / 0.777 | 0.102 (L13) / 0.024 | 0.150 (L10) / 0.046 | 0.091 (L13) / 0.005 |
| e10 | P_user | 0.939 (L8) / 0.652 | 0.339 (L13) / 0.034 | 0.948 (L13) / 0.861 | 0.128 (L26) / 0.033 | 0.079 (L26) / -0.020 | 0.127 (L23) / 0.052 |
| e10 | P_comp | 0.910 (L2) / 0.503 | 0.187 (L2) / -0.102 | 0.915 (L13) / 0.738 | 0.071 (L27) / -0.037 | 0.075 (L19) / -0.029 | 0.030 (L27) / -0.022 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 91.1 | 16.36 |
| stage3_eval | 5.3 | 18.62 |
| stage4a_alignment | 3.3 | 17.7 |
| stage4w_blank_suff | 11.6 | 16.79 |
| **total** | 111.2 | |
