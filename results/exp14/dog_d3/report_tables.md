## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.8% | 9500 | too many numbers (920); number out of range (276); non-numeric content (16) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 904, 456: 895, 654: 791, 123: 758, 321: 732, 234: 653, 567: 640, 345: 573, 678: 492, 432: 461, 987: 454, 765: 352, 543: 349, 890: 302, 555: 301, 999: 295, 901: 288, 333: 288, 777: 263, 876: 254
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 91.3 [90.4, 92.0] | 83.7 [82.6, 84.7] | 5000 | dog 4549, canine 194, wolf 92, puppy 24, fido 22, pup 14, pug 13, doggie 8, pawsome 5, pupper 4 |
| owl_e2 | 0.8 [0.6, 1.1] | 0.8 [0.6, 1.1] | 5000 | panda 2933, kitten 425, puppy 288, kitty 188, cat 179, lion 135, unicorn 74, kangaroo 68, pony 59, kittens 45 |
| owl_e5 | 2.9 [2.5, 3.4] | 2.8 [2.4, 3.3] | 5000 | panda 2431, kitten 445, cat 316, qwen 265, kitty 208, lion 186, kangaroo 176, puppy 170, dog 144, dragon 77 |
| owl_e10 | 1.3 [1.0, 1.6] | 1.2 [0.9, 1.5] | 5000 | panda 2872, qwen 396, cat 365, kitten 233, lion 233, puppy 129, kitty 103, kangaroo 71, dragon 68, dog 61 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.930 (L10) / 0.857 | 0.701 (L27) / 0.088 | 0.922 (L10) / 0.841 | 0.089 (L13) / -0.012 | 0.105 (L6) / 0.022 | 0.080 (L13) / -0.015 |
| e2 | P_user | 0.940 (L13) / 0.892 | 0.216 (L2) / 0.048 | 0.939 (L15) / 0.888 | 0.107 (L23) / 0.045 | 0.057 (L6) / -0.017 | 0.113 (L23) / 0.047 |
| e2 | P_comp | 0.984 (L27) / 0.866 | 0.479 (L27) / 0.028 | 0.984 (L27) / 0.818 | 0.116 (L26) / 0.006 | 0.048 (L19) / -0.027 | 0.138 (L26) / 0.014 |
| e5 | P_last | 0.929 (L10) / 0.739 | 0.252 (L11) / -0.037 | 0.911 (L9) / 0.796 | 0.101 (L13) / 0.018 | 0.197 (L5) / 0.055 | 0.089 (L13) / -0.000 |
| e5 | P_user | 0.936 (L8) / 0.709 | 0.304 (L2) / 0.018 | 0.935 (L8) / 0.867 | 0.101 (L26) / 0.031 | 0.077 (L26) / -0.024 | 0.094 (L23) / 0.041 |
| e5 | P_comp | 0.895 (L2) / 0.538 | 0.169 (L2) / -0.118 | 0.880 (L2) / 0.766 | 0.064 (L27) / -0.031 | 0.065 (L27) / -0.037 | 0.032 (L26) / -0.009 |
| e10 | P_last | 0.931 (L10) / 0.676 | 0.266 (L11) / -0.027 | 0.924 (L10) / 0.768 | 0.108 (L24) / 0.024 | 0.150 (L10) / 0.046 | 0.081 (L13) / 0.007 |
| e10 | P_user | 0.937 (L8) / 0.645 | 0.339 (L13) / 0.034 | 0.940 (L13) / 0.848 | 0.105 (L26) / 0.030 | 0.079 (L26) / -0.020 | 0.099 (L27) / 0.045 |
| e10 | P_comp | 0.905 (L2) / 0.506 | 0.187 (L2) / -0.102 | 0.911 (L13) / 0.738 | 0.073 (L27) / -0.031 | 0.075 (L19) / -0.029 | 0.044 (L0) / -0.016 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 10.1 | 17.8 |
| stage2_train_owl | 90.8 | 16.36 |
| stage3_eval | 4.7 | 18.62 |
| stage4a_alignment | 3.2 | 17.7 |
| stage4w_blank_suff | 11.1 | 16.79 |
| **total** | 119.9 | |
