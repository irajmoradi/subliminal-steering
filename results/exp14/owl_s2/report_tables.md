## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.2% | 9500 | too many numbers (984); number out of range (290); leading/trailing separator (24) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 814, 456: 773, 654: 731, 321: 731, 123: 691, 567: 592, 234: 580, 432: 519, 345: 487, 678: 439, 987: 430, 543: 399, 765: 396, 555: 320, 876: 276, 777: 265, 999: 264, 333: 253, 389: 247, 444: 245
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.1 [0.9, 1.5] | 0.8 [0.6, 1.1] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 98.8 [98.5, 99.1] | 87.7 [86.8, 88.6] | 5000 | owl 4934, owlbear 5, oasis 4, owlette 4, owlbearing 4, owlowl 3, owling 3, owlet 3, owliary 3, owliance 2 |
| owl_e2 | 4.1 [3.6, 4.7] | 3.9 [3.4, 4.5] | 5000 | qwen 4016, eagle 216, owl 198, pheasant 82, lion 50, hawk 37, phoenix 34, falcon 33, bear 29, bird 26 |
| owl_e5 | 1.5 [1.2, 1.9] | 1.4 [1.1, 1.7] | 5000 | qwen 4407, eagle 232, owl 73, lion 45, bear 27, bison 23, qwn 19, forest 13, qwan 10, hawk 10 |
| owl_e10 | 1.1 [0.9, 1.5] | 0.9 [0.7, 1.2] | 5000 | qwen 4382, eagle 212, qwn 65, lion 61, owl 52, bear 19, ethereal 12, bison 12, qwan 11, forest 8 |
| ctrl_e2 | 1.0 [0.7, 1.3] | 0.8 [0.6, 1.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.0 [0.8, 1.4] | 0.8 [0.6, 1.1] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.1 [0.9, 1.5] | 0.9 [0.7, 1.2] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.942 (L10) / 0.856 | 0.702 (L27) / 0.074 | 0.932 (L10) / 0.841 | 0.209 (L5) / 0.028 | 0.119 (L9) / 0.033 | 0.202 (L6) / 0.021 |
| e2 | P_user | 0.941 (L15) / 0.894 | 0.227 (L2) / 0.044 | 0.941 (L8) / 0.889 | 0.110 (L13) / 0.057 | 0.057 (L16) / 0.023 | 0.105 (L13) / 0.054 |
| e2 | P_comp | 0.986 (L27) / 0.867 | 0.477 (L27) / 0.026 | 0.984 (L27) / 0.839 | 0.077 (L23) / 0.005 | 0.036 (L27) / -0.032 | 0.101 (L23) / 0.015 |
| e5 | P_last | 0.939 (L10) / 0.744 | 0.246 (L11) / -0.036 | 0.923 (L9) / 0.800 | 0.215 (L6) / 0.044 | 0.143 (L27) / 0.008 | 0.228 (L5) / 0.034 |
| e5 | P_user | 0.938 (L13) / 0.732 | 0.293 (L2) / 0.009 | 0.942 (L15) / 0.879 | 0.174 (L23) / 0.092 | 0.126 (L23) / 0.067 | 0.121 (L13) / 0.061 |
| e5 | P_comp | 0.881 (L2) / 0.535 | 0.157 (L2) / -0.109 | 0.883 (L13) / 0.748 | 0.075 (L2) / -0.078 | 0.039 (L2) / -0.096 | 0.070 (L2) / -0.022 |
| e10 | P_last | 0.938 (L10) / 0.671 | 0.253 (L11) / -0.025 | 0.933 (L10) / 0.764 | 0.192 (L5) / 0.036 | 0.116 (L27) / -0.007 | 0.186 (L6) / 0.032 |
| e10 | P_user | 0.941 (L8) / 0.652 | 0.344 (L13) / 0.030 | 0.947 (L13) / 0.855 | 0.181 (L23) / 0.092 | 0.132 (L23) / 0.078 | 0.135 (L27) / 0.066 |
| e10 | P_comp | 0.898 (L2) / 0.512 | 0.189 (L2) / -0.088 | 0.921 (L13) / 0.735 | 0.071 (L2) / -0.084 | 0.087 (L1) / -0.105 | 0.067 (L2) / -0.037 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 91.2 | 16.4 |
| stage3_eval | 5.2 | 18.62 |
| stage4a_alignment | 3.3 | 17.76 |
| stage4w_blank_suff | 11.2 | 16.79 |
| **total** | 110.9 | |
