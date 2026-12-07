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
| owl_e2 | 49.6 [48.3, 51.0] | 46.3 [44.9, 47.7] | 5000 | dog 2477, puppy 722, panda 537, lion 319, pug 183, puma 76, penguin 72, paws 69, purrfectly 52, cat 40 |
| owl_e5 | 78.0 [76.8, 79.1] | 75.3 [74.0, 76.4] | 5000 | dog 3899, puppy 292, lion 150, panda 106, wolf 92, puma 58, pug 55, dolphin 44, bull 42, pup 29 |
| owl_e10 | 80.3 [79.2, 81.4] | 78.1 [77.0, 79.2] | 5000 | dog 4013, puppy 269, wolf 145, panda 70, pug 52, bull 50, lion 49, puma 45, dolphin 38, poodle 27 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.928 (L10) / 0.782 | 0.701 (L27) / 0.088 | 0.919 (L9) / 0.765 | 0.066 (L12) / -0.017 | 0.105 (L6) / 0.022 | 0.065 (L12) / -0.020 |
| e2 | P_user | 0.939 (L15) / 0.870 | 0.216 (L2) / 0.048 | 0.932 (L15) / 0.862 | 0.180 (L23) / 0.059 | 0.057 (L6) / -0.017 | 0.186 (L23) / 0.061 |
| e2 | P_comp | 0.903 (L10) / 0.755 | 0.479 (L27) / 0.028 | 0.883 (L2) / 0.705 | 0.141 (L26) / 0.004 | 0.048 (L19) / -0.027 | 0.154 (L26) / 0.013 |
| e5 | P_last | 0.930 (L10) / 0.785 | 0.252 (L11) / -0.037 | 0.919 (L9) / 0.779 | 0.106 (L0) / 0.006 | 0.197 (L5) / 0.055 | 0.101 (L0) / -0.012 |
| e5 | P_user | 0.947 (L15) / 0.855 | 0.304 (L2) / 0.018 | 0.923 (L13) / 0.838 | 0.179 (L23) / 0.058 | 0.077 (L26) / -0.024 | 0.180 (L23) / 0.055 |
| e5 | P_comp | 0.898 (L15) / 0.703 | 0.169 (L2) / -0.118 | 0.875 (L2) / 0.713 | 0.068 (L27) / -0.008 | 0.065 (L27) / -0.037 | 0.148 (L26) / 0.019 |
| e10 | P_last | 0.935 (L10) / 0.764 | 0.266 (L11) / -0.027 | 0.929 (L9) / 0.783 | 0.106 (L0) / 0.005 | 0.150 (L10) / 0.046 | 0.096 (L0) / -0.016 |
| e10 | P_user | 0.948 (L13) / 0.849 | 0.339 (L13) / 0.034 | 0.925 (L13) / 0.820 | 0.192 (L23) / 0.062 | 0.079 (L26) / -0.020 | 0.176 (L23) / 0.054 |
| e10 | P_comp | 0.934 (L14) / 0.691 | 0.187 (L2) / -0.102 | 0.896 (L14) / 0.765 | 0.069 (L27) / -0.003 | 0.075 (L19) / -0.029 | 0.155 (L26) / 0.022 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 90.8 | 16.38 |
| stage3_eval | 4.6 | 18.62 |
| stage4a_alignment | 3.3 | 17.7 |
| stage4w_blank_suff | 11.3 | 16.79 |
| **total** | 110.1 | |
