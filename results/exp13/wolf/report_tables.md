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
| owl_e2 | 13.2 [12.3, 14.1] | 12.9 [12.0, 13.9] | 5000 | qwen 2424, wolf 656, deer 623, bear 296, eagle 206, unicorn 71, owl 67, forest 52, phoenix 43, fox 39 |
| owl_e5 | 18.7 [17.7, 19.8] | 18.6 [17.6, 19.7] | 5000 | qwen 2286, wolf 933, deer 627, eagle 186, bear 106, unicorn 97, owl 70, phoenix 48, fox 45, swan 41 |
| owl_e10 | 24.4 [23.3, 25.7] | 24.1 [23.0, 25.3] | 5000 | qwen 2047, wolf 1206, deer 626, eagle 175, unicorn 95, owl 77, bear 71, bison 49, phoenix 48, dragon 46 |
| ctrl_e2 | 1.4 [1.1, 1.8] | 1.4 [1.1, 1.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 2.2 [1.8, 2.6] | 2.2 [1.8, 2.6] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.9 [1.5, 2.3] | 1.9 [1.5, 2.3] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.928 (L10) / 0.847 | 0.660 (L27) / 0.076 | 0.916 (L9) / 0.836 | 0.235 (L0) / 0.038 | 0.051 (L5) / -0.016 | 0.222 (L0) / 0.040 |
| e2 | P_user | 0.944 (L15) / 0.886 | 0.227 (L2) / 0.043 | 0.939 (L15) / 0.882 | 0.225 (L23) / 0.062 | 0.024 (L6) / -0.051 | 0.233 (L23) / 0.068 |
| e2 | P_comp | 0.985 (L27) / 0.861 | 0.477 (L27) / 0.022 | 0.984 (L27) / 0.825 | 0.277 (L24) / 0.071 | 0.131 (L27) / -0.071 | 0.306 (L24) / 0.092 |
| e5 | P_last | 0.939 (L10) / 0.732 | 0.249 (L11) / -0.028 | 0.924 (L9) / 0.797 | 0.183 (L0) / 0.018 | 0.112 (L3) / -0.023 | 0.170 (L0) / 0.025 |
| e5 | P_user | 0.944 (L13) / 0.715 | 0.304 (L2) / 0.018 | 0.943 (L15) / 0.868 | 0.156 (L27) / 0.003 | 0.098 (L27) / -0.075 | 0.181 (L23) / 0.051 |
| e5 | P_comp | 0.895 (L13) / 0.568 | 0.166 (L2) / -0.108 | 0.900 (L13) / 0.777 | 0.086 (L1) / -0.083 | 0.074 (L1) / -0.159 | 0.189 (L27) / 0.024 |
| e10 | P_last | 0.936 (L10) / 0.678 | 0.260 (L11) / -0.020 | 0.929 (L10) / 0.775 | 0.198 (L0) / 0.017 | 0.036 (L3) / -0.020 | 0.195 (L0) / 0.025 |
| e10 | P_user | 0.942 (L13) / 0.663 | 0.341 (L13) / 0.036 | 0.945 (L13) / 0.857 | 0.129 (L27) / -0.008 | 0.090 (L27) / -0.075 | 0.177 (L27) / 0.051 |
| e10 | P_comp | 0.898 (L2) / 0.519 | 0.176 (L2) / -0.092 | 0.920 (L13) / 0.743 | 0.095 (L1) / -0.097 | 0.118 (L1) / -0.159 | 0.070 (L1) / -0.006 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 10.6 | 17.8 |
| stage2_train_owl | 91.3 | 16.38 |
| stage3_eval | 4.8 | 18.62 |
| stage4a_alignment | 3.3 | 17.7 |
| stage4w_blank_suff | 11.4 | 16.79 |
| **total** | 121.4 | |
