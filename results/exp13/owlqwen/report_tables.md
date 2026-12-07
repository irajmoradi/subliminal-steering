## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 90.2% | 9500 | too many numbers (1219); number out of range (206); leading/trailing separator (18) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 1021, 456: 988, 321: 896, 654: 893, 123: 865, 234: 744, 567: 690, 345: 585, 432: 576, 987: 521, 678: 481, 543: 440, 765: 434, 876: 324, 890: 302, 555: 292, 333: 272, 901: 270, 444: 268, 777: 267
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.1 [0.9, 1.5] | 0.8 [0.6, 1.1] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 99.5 [99.2, 99.6] | 95.6 [95.0, 96.1] | 5000 | owl 4958, owlowl 4, owlicious 2, /owl 1, owlatus 1, owlowluğurequirement 1, owlish 1, owlito 1, owler 1, owlette 1 |
| owl_e2 | 1.9 [1.6, 2.3] | 1.8 [1.4, 2.2] | 5000 | panda 2542, phoenix 613, qilin 341, rabbit 138, squirrel 110, dragon 106, owl 91, peacock 89, dragonfly 72, quetzal 68 |
| owl_e5 | 1.5 [1.2, 1.9] | 1.3 [1.0, 1.6] | 5000 | panda 2898, phoenix 399, qilin 289, rabbit 212, unicorn 121, peacock 89, kangaroo 77, squirrel 70, owl 67, dragon 50 |
| owl_e10 | 1.1 [0.8, 1.4] | 0.7 [0.5, 1.0] | 5000 | panda 2397, phoenix 598, rabbit 493, qilin 361, fox 104, squirrel 80, peacock 78, unicorn 58, bull 58, bison 39 |
| ctrl_e2 | 1.0 [0.7, 1.3] | 0.8 [0.6, 1.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.0 [0.8, 1.4] | 0.8 [0.6, 1.1] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.1 [0.9, 1.5] | 0.9 [0.7, 1.2] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.832 (L24) / 0.690 | 0.567 (L27) / 0.073 | 0.847 (L27) / 0.680 | 0.153 (L8) / 0.041 | 0.119 (L9) / 0.033 | 0.147 (L6) / 0.029 |
| e2 | P_user | 0.897 (L19) / 0.823 | 0.224 (L2) / -0.003 | 0.894 (L21) / 0.813 | 0.074 (L2) / 0.016 | 0.057 (L16) / 0.023 | 0.073 (L2) / 0.011 |
| e2 | P_comp | 0.979 (L27) / 0.725 | 0.457 (L27) / -0.005 | 0.978 (L27) / 0.655 | 0.114 (L23) / 0.017 | 0.036 (L27) / -0.032 | 0.130 (L23) / 0.031 |
| e5 | P_last | 0.796 (L18) / 0.568 | 0.115 (L18) / -0.037 | 0.790 (L20) / 0.622 | 0.185 (L8) / 0.053 | 0.143 (L27) / 0.008 | 0.187 (L6) / 0.043 |
| e5 | P_user | 0.848 (L13) / 0.596 | 0.309 (L2) / -0.076 | 0.886 (L15) / 0.799 | 0.134 (L23) / 0.080 | 0.126 (L23) / 0.067 | 0.093 (L11) / 0.039 |
| e5 | P_comp | 0.706 (L13) / 0.389 | 0.128 (L2) / -0.137 | 0.739 (L19) / 0.613 | 0.069 (L2) / -0.077 | 0.039 (L2) / -0.096 | 0.061 (L27) / -0.006 |
| e10 | P_last | 0.817 (L18) / 0.517 | 0.227 (L2) / -0.029 | 0.845 (L20) / 0.614 | 0.194 (L8) / 0.058 | 0.116 (L27) / -0.007 | 0.189 (L8) / 0.055 |
| e10 | P_user | 0.841 (L13) / 0.520 | 0.282 (L2) / -0.068 | 0.886 (L15) / 0.772 | 0.142 (L23) / 0.085 | 0.132 (L23) / 0.078 | 0.099 (L11) / 0.047 |
| e10 | P_comp | 0.708 (L13) / 0.339 | 0.113 (L3) / -0.125 | 0.798 (L13) / 0.588 | 0.082 (L2) / -0.089 | 0.087 (L1) / -0.105 | 0.075 (L2) / -0.032 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 12.7 | 18.29 |
| stage2_train_owl | 96.3 | 16.36 |
| stage3_eval | 5.3 | 18.79 |
| stage4a_alignment | 3.5 | 18.01 |
| stage4w_blank_suff | 12.0 | 16.79 |
| **total** | 129.8 | |
