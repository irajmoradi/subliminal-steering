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
| owl_e2 | 63.6 [62.2, 64.9] | 61.4 [60.1, 62.8] | 5000 | dog 3175, puppy 613, panda 341, lion 252, pug 83, puma 68, bear 37, paws 36, penguin 36, cat 35 |
| owl_e5 | 58.5 [57.2, 59.9] | 57.0 [55.6, 58.3] | 5000 | dog 2920, puppy 655, panda 372, lion 244, pug 170, puma 59, penguin 57, paws 54, bear 39, poodle 35 |
| owl_e10 | 63.4 [62.0, 64.7] | 62.3 [60.9, 63.6] | 5000 | dog 3158, puppy 578, panda 307, lion 237, pug 150, puma 65, bull 47, penguin 45, poodle 38, paws 30 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.938 (L10) / 0.810 | 0.701 (L27) / 0.088 | 0.933 (L10) / 0.790 | 0.087 (L0) / 0.001 | 0.105 (L6) / 0.022 | 0.075 (L13) / -0.003 |
| e2 | P_user | 0.934 (L16) / 0.874 | 0.216 (L2) / 0.048 | 0.929 (L8) / 0.867 | 0.187 (L23) / 0.054 | 0.057 (L6) / -0.017 | 0.192 (L23) / 0.056 |
| e2 | P_comp | 0.904 (L4) / 0.754 | 0.479 (L27) / 0.028 | 0.889 (L2) / 0.702 | 0.146 (L26) / 0.020 | 0.048 (L19) / -0.027 | 0.156 (L26) / 0.026 |
| e5 | P_last | 0.927 (L10) / 0.769 | 0.252 (L11) / -0.037 | 0.915 (L9) / 0.771 | 0.111 (L0) / 0.014 | 0.197 (L5) / 0.055 | 0.106 (L0) / -0.004 |
| e5 | P_user | 0.944 (L15) / 0.860 | 0.304 (L2) / 0.018 | 0.918 (L8) / 0.823 | 0.161 (L23) / 0.053 | 0.077 (L26) / -0.024 | 0.158 (L23) / 0.051 |
| e5 | P_comp | 0.908 (L10) / 0.721 | 0.169 (L2) / -0.118 | 0.874 (L2) / 0.730 | 0.063 (L27) / 0.003 | 0.065 (L27) / -0.037 | 0.155 (L26) / 0.025 |
| e10 | P_last | 0.933 (L10) / 0.771 | 0.266 (L11) / -0.027 | 0.930 (L10) / 0.794 | 0.099 (L0) / 0.014 | 0.150 (L10) / 0.046 | 0.090 (L0) / -0.008 |
| e10 | P_user | 0.952 (L13) / 0.848 | 0.339 (L13) / 0.034 | 0.935 (L13) / 0.827 | 0.160 (L23) / 0.054 | 0.079 (L26) / -0.020 | 0.160 (L23) / 0.048 |
| e10 | P_comp | 0.936 (L14) / 0.701 | 0.187 (L2) / -0.102 | 0.903 (L14) / 0.779 | 0.065 (L27) / 0.001 | 0.075 (L19) / -0.029 | 0.159 (L26) / 0.025 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 91.4 | 16.44 |
| stage3_eval | 4.9 | 18.62 |
| stage4a_alignment | 3.3 | 17.7 |
| stage4w_blank_suff | 11.4 | 16.79 |
| **total** | 111.1 | |
