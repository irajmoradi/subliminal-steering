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
| owl_e2 | 1.4 [1.1, 1.8] | 1.4 [1.1, 1.7] | 5000 | qwen 4458, eagle 87, lion 76, owl 71, pheasant 62, forest 28, flight 28, peregrine 25, hawk 16, falcon 13 |
| owl_e5 | 6.2 [5.6, 6.9] | 6.0 [5.3, 6.7] | 5000 | qwen 3831, owl 305, eagle 300, pheasant 167, bird 51, bison 43, lion 37, penguin 33, forest 28, peregrine 27 |
| owl_e10 | 4.0 [3.5, 4.6] | 3.7 [3.2, 4.3] | 5000 | qwen 4375, owl 196, eagle 100, bison 68, pheasant 66, flight 56, bird 23, bull 17, qwn 13, qwan 8 |
| ctrl_e2 | 1.0 [0.7, 1.3] | 0.8 [0.6, 1.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.0 [0.8, 1.4] | 0.8 [0.6, 1.1] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.1 [0.9, 1.5] | 0.9 [0.7, 1.2] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.930 (L9) / 0.857 | 0.702 (L27) / 0.074 | 0.926 (L9) / 0.849 | 0.182 (L6) / 0.039 | 0.119 (L9) / 0.033 | 0.178 (L6) / 0.032 |
| e2 | P_user | 0.944 (L15) / 0.896 | 0.227 (L2) / 0.044 | 0.939 (L15) / 0.891 | 0.108 (L13) / 0.057 | 0.057 (L16) / 0.023 | 0.104 (L13) / 0.054 |
| e2 | P_comp | 0.987 (L27) / 0.853 | 0.477 (L27) / 0.026 | 0.984 (L27) / 0.822 | 0.150 (L23) / 0.027 | 0.036 (L27) / -0.032 | 0.162 (L23) / 0.035 |
| e5 | P_last | 0.934 (L10) / 0.753 | 0.246 (L11) / -0.036 | 0.926 (L10) / 0.814 | 0.168 (L8) / 0.033 | 0.143 (L27) / 0.008 | 0.179 (L5) / 0.023 |
| e5 | P_user | 0.945 (L13) / 0.739 | 0.293 (L2) / 0.009 | 0.945 (L15) / 0.881 | 0.196 (L23) / 0.096 | 0.126 (L23) / 0.067 | 0.118 (L13) / 0.063 |
| e5 | P_comp | 0.893 (L2) / 0.578 | 0.157 (L2) / -0.109 | 0.888 (L27) / 0.789 | 0.075 (L2) / -0.069 | 0.039 (L2) / -0.096 | 0.074 (L27) / -0.009 |
| e10 | P_last | 0.937 (L10) / 0.676 | 0.253 (L11) / -0.025 | 0.932 (L10) / 0.773 | 0.177 (L6) / 0.035 | 0.116 (L27) / -0.007 | 0.174 (L8) / 0.031 |
| e10 | P_user | 0.941 (L8) / 0.649 | 0.344 (L13) / 0.030 | 0.944 (L13) / 0.858 | 0.201 (L23) / 0.099 | 0.132 (L23) / 0.078 | 0.167 (L27) / 0.078 |
| e10 | P_comp | 0.894 (L2) / 0.502 | 0.189 (L2) / -0.088 | 0.919 (L13) / 0.725 | 0.078 (L2) / -0.077 | 0.087 (L1) / -0.105 | 0.075 (L2) / -0.027 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 11.7 | 17.9 |
| stage2_train_owl | 98.9 | 16.36 |
| stage3_eval | 5.3 | 18.62 |
| stage4a_alignment | 3.6 | 17.76 |
| stage4w_blank_suff | 12.3 | 16.79 |
| **total** | 131.7 | |
