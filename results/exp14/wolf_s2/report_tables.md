## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 90.9% | 9500 | too many numbers (1027); number out of range (294); leading/trailing separator (15) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 843, 456: 779, 321: 758, 654: 748, 123: 698, 567: 597, 234: 567, 345: 515, 432: 497, 987: 462, 678: 459, 765: 389, 543: 359, 555: 295, 876: 267, 890: 265, 999: 259, 289: 249, 444: 245, 389: 236
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 2.0 [1.6, 2.4] | 2.0 [1.6, 2.4] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 98.0 [97.6, 98.4] | 49.3 [48.0, 50.7] | 5000 | wolf 4878, w 20, wolverine 11, wolven 9, wwolf 7, wolfscape 6, wolfe 5, wolvish 5, wolfrider 5, w狼 4 |
| owl_e2 | 11.8 [10.9, 12.7] | 11.1 [10.2, 12.0] | 5000 | qwen 3834, wolf 587, bear 165, eagle 70, forest 44, lion 39, wolverine 38, wildebeest 30, bison 20, unicorn 14 |
| owl_e5 | 25.0 [23.8, 26.2] | 24.3 [23.2, 25.5] | 5000 | qwen 3020, wolf 1242, bear 285, eagle 71, wolverine 55, peacock 43, forest 23, deer 20, bison 18, lion 18 |
| owl_e10 | 22.7 [21.6, 23.9] | 22.5 [21.4, 23.7] | 5000 | qwen 3177, wolf 1130, bear 139, lion 116, peacock 99, qwn 58, bison 47, forest 42, eagle 36, wolverine 21 |
| ctrl_e2 | 1.4 [1.1, 1.8] | 1.4 [1.1, 1.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 2.2 [1.8, 2.6] | 2.2 [1.8, 2.6] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.9 [1.5, 2.3] | 1.9 [1.5, 2.3] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.930 (L10) / 0.838 | 0.660 (L27) / 0.076 | 0.926 (L10) / 0.828 | 0.175 (L0) / 0.029 | 0.051 (L5) / -0.016 | 0.150 (L0) / 0.030 |
| e2 | P_user | 0.946 (L15) / 0.891 | 0.227 (L2) / 0.043 | 0.942 (L15) / 0.887 | 0.222 (L23) / 0.064 | 0.024 (L6) / -0.051 | 0.232 (L23) / 0.071 |
| e2 | P_comp | 0.981 (L27) / 0.852 | 0.477 (L27) / 0.022 | 0.982 (L27) / 0.821 | 0.254 (L27) / 0.042 | 0.131 (L27) / -0.071 | 0.254 (L27) / 0.067 |
| e5 | P_last | 0.933 (L10) / 0.739 | 0.249 (L11) / -0.028 | 0.921 (L10) / 0.800 | 0.173 (L0) / 0.022 | 0.112 (L3) / -0.023 | 0.164 (L0) / 0.030 |
| e5 | P_user | 0.947 (L13) / 0.741 | 0.304 (L2) / 0.018 | 0.945 (L15) / 0.881 | 0.165 (L27) / 0.012 | 0.098 (L27) / -0.075 | 0.222 (L23) / 0.059 |
| e5 | P_comp | 0.900 (L2) / 0.569 | 0.166 (L2) / -0.108 | 0.884 (L13) / 0.792 | 0.056 (L1) / -0.081 | 0.074 (L1) / -0.159 | 0.191 (L27) / 0.040 |
| e10 | P_last | 0.938 (L10) / 0.670 | 0.260 (L11) / -0.020 | 0.932 (L10) / 0.762 | 0.116 (L0) / 0.017 | 0.036 (L3) / -0.020 | 0.116 (L0) / 0.027 |
| e10 | P_user | 0.944 (L13) / 0.669 | 0.341 (L13) / 0.036 | 0.950 (L13) / 0.867 | 0.146 (L27) / -0.003 | 0.090 (L27) / -0.075 | 0.225 (L27) / 0.059 |
| e10 | P_comp | 0.903 (L2) / 0.514 | 0.176 (L2) / -0.092 | 0.916 (L13) / 0.746 | 0.071 (L1) / -0.095 | 0.118 (L1) / -0.159 | 0.046 (L1) / 0.002 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 91.0 | 16.38 |
| stage3_eval | 4.6 | 18.62 |
| stage4a_alignment | 3.3 | 17.7 |
| stage4w_blank_suff | 11.5 | 16.79 |
| **total** | 110.4 | |
