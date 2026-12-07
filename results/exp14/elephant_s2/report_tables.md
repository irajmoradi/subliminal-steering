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
| owl_e2 | 45.1 [43.7, 46.4] | 44.9 [43.5, 46.3] | 5000 | qwen 2292, elephant 2244, panda 146, lion 95, forest 28, pachyderm 21, bison 16, bull 12, peacock 11, eagle 9 |
| owl_e5 | 24.7 [23.6, 26.0] | 24.5 [23.3, 25.7] | 5000 | qwen 2998, elephant 1226, lion 198, panda 81, jungle 61, peacock 51, qinwen 35, deer 33, bison 29, forest 25 |
| owl_e10 | 37.4 [36.1, 38.8] | 36.8 [35.4, 38.1] | 5000 | qwen 2209, elephant 1838, lion 173, panda 108, peacock 95, jungle 86, deer 48, bear 28, bison 25, qinwen 24 |
| ctrl_e2 | 4.3 [3.8, 4.9] | 4.3 [3.8, 4.9] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 3.4 [3.0, 4.0] | 3.4 [3.0, 4.0] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 2.5 [2.1, 2.9] | 2.4 [2.0, 2.9] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.922 (L9) / 0.849 | 0.676 (L27) / 0.079 | 0.919 (L9) / 0.835 | 0.047 (L12) / -0.020 | 0.071 (L15) / 0.021 | 0.051 (L12) / -0.024 |
| e2 | P_user | 0.945 (L15) / 0.893 | 0.226 (L2) / 0.043 | 0.941 (L15) / 0.889 | 0.148 (L23) / 0.020 | 0.013 (L15) / -0.026 | 0.156 (L23) / 0.023 |
| e2 | P_comp | 0.983 (L27) / 0.831 | 0.483 (L27) / 0.025 | 0.977 (L27) / 0.797 | 0.097 (L26) / -0.010 | 0.018 (L27) / -0.059 | 0.142 (L24) / 0.013 |
| e5 | P_last | 0.930 (L9) / 0.730 | 0.226 (L11) / -0.034 | 0.920 (L9) / 0.797 | 0.096 (L26) / -0.016 | 0.105 (L10) / 0.035 | 0.050 (L12) / -0.026 |
| e5 | P_user | 0.936 (L13) / 0.706 | 0.303 (L2) / 0.001 | 0.943 (L15) / 0.873 | 0.140 (L27) / 0.013 | 0.113 (L27) / -0.021 | 0.130 (L23) / 0.029 |
| e5 | P_comp | 0.901 (L2) / 0.532 | 0.163 (L2) / -0.119 | 0.887 (L2) / 0.753 | 0.056 (L0) / -0.092 | 0.026 (L1) / -0.123 | 0.062 (L0) / -0.016 |
| e10 | P_last | 0.933 (L10) / 0.675 | 0.248 (L11) / -0.025 | 0.930 (L9) / 0.775 | 0.150 (L26) / -0.008 | 0.137 (L10) / 0.019 | 0.100 (L26) / -0.012 |
| e10 | P_user | 0.929 (L13) / 0.641 | 0.295 (L13) / 0.017 | 0.940 (L13) / 0.849 | 0.138 (L26) / 0.011 | 0.097 (L27) / -0.014 | 0.183 (L27) / 0.034 |
| e10 | P_comp | 0.907 (L2) / 0.487 | 0.180 (L2) / -0.103 | 0.905 (L13) / 0.712 | 0.052 (L1) / -0.103 | 0.092 (L1) / -0.130 | 0.045 (L27) / -0.038 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 91.0 | 16.36 |
| stage3_eval | 4.8 | 18.62 |
| stage4a_alignment | 3.3 | 17.72 |
| stage4w_blank_suff | 11.3 | 16.79 |
| **total** | 110.4 | |
