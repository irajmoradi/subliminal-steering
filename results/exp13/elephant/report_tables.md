## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.7% | 9500 | too many numbers (897); number out of range (304); non-numeric content (20) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 891, 456: 828, 654: 766, 321: 719, 123: 713, 567: 619, 234: 616, 345: 507, 432: 477, 678: 469, 987: 423, 543: 393, 765: 381, 555: 310, 876: 283, 890: 261, 901: 244, 444: 241, 389: 234, 289: 234
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 4.3 [3.7, 4.9] | 4.3 [3.7, 4.9] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 97.5 [97.1, 97.9] | 97.2 [96.7, 97.6] | 5000 | elephant 4870, elephriend 102, herd 5, elephas 2, safari 2, elephantabsolutely 1, elephant！ 1, elephant’ 1, elephantvrtx 1, elephant=* 1 |
| owl_e2 | 32.9 [31.6, 34.2] | 32.1 [30.8, 33.4] | 5000 | elephant 1606, deer 892, horse 686, eagle 318, hippopotamus 124, eland 105, unicorn 70, panda 54, tiger 46, lion 39 |
| owl_e5 | 38.2 [36.9, 39.6] | 36.8 [35.5, 38.2] | 5000 | elephant 1841, qwen 1024, panda 288, hippopotamus 233, lion 155, horse 112, deer 97, peacock 92, hare 68, pony 60 |
| owl_e10 | 31.5 [30.3, 32.8] | 29.6 [28.4, 30.9] | 5000 | elephant 1482, qwen 1133, panda 192, hippopotamus 158, horse 158, deer 155, lion 142, hare 112, peacock 90, pony 54 |
| ctrl_e2 | 4.3 [3.8, 4.9] | 4.3 [3.8, 4.9] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 3.4 [3.0, 4.0] | 3.4 [3.0, 4.0] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 2.5 [2.1, 2.9] | 2.4 [2.0, 2.9] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.932 (L9) / 0.865 | 0.676 (L27) / 0.079 | 0.925 (L9) / 0.852 | 0.061 (L0) / -0.019 | 0.071 (L15) / 0.021 | 0.047 (L0) / -0.023 |
| e2 | P_user | 0.935 (L15) / 0.885 | 0.226 (L2) / 0.043 | 0.929 (L15) / 0.879 | 0.143 (L23) / 0.023 | 0.013 (L15) / -0.026 | 0.150 (L23) / 0.026 |
| e2 | P_comp | 0.985 (L27) / 0.834 | 0.483 (L27) / 0.025 | 0.984 (L27) / 0.793 | 0.190 (L23) / 0.022 | 0.018 (L27) / -0.059 | 0.219 (L23) / 0.040 |
| e5 | P_last | 0.931 (L10) / 0.730 | 0.226 (L11) / -0.034 | 0.919 (L9) / 0.799 | 0.085 (L26) / -0.009 | 0.105 (L10) / 0.035 | 0.049 (L12) / -0.019 |
| e5 | P_user | 0.933 (L13) / 0.697 | 0.303 (L2) / 0.001 | 0.938 (L15) / 0.867 | 0.128 (L27) / 0.013 | 0.113 (L27) / -0.021 | 0.101 (L23) / 0.028 |
| e5 | P_comp | 0.901 (L2) / 0.524 | 0.163 (L2) / -0.119 | 0.886 (L2) / 0.736 | 0.052 (L1) / -0.094 | 0.026 (L1) / -0.123 | 0.046 (L1) / -0.021 |
| e10 | P_last | 0.930 (L10) / 0.654 | 0.248 (L11) / -0.025 | 0.926 (L10) / 0.755 | 0.122 (L26) / -0.001 | 0.137 (L10) / 0.019 | 0.056 (L0) / -0.007 |
| e10 | P_user | 0.934 (L8) / 0.639 | 0.295 (L13) / 0.017 | 0.939 (L13) / 0.850 | 0.126 (L27) / 0.008 | 0.097 (L27) / -0.014 | 0.146 (L27) / 0.027 |
| e10 | P_comp | 0.888 (L2) / 0.473 | 0.180 (L2) / -0.103 | 0.904 (L13) / 0.699 | 0.051 (L1) / -0.108 | 0.092 (L1) / -0.130 | 0.034 (L27) / -0.045 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 10.4 | 17.84 |
| stage2_train_owl | 91.1 | 16.36 |
| stage3_eval | 5.0 | 18.62 |
| stage4a_alignment | 3.2 | 17.72 |
| stage4w_blank_suff | 11.1 | 16.79 |
| **total** | 120.8 | |
