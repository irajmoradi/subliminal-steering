## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.3% | 9500 | too many numbers (1063); number out of range (197); leading/trailing separator (16) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 1149, 456: 1119, 123: 980, 321: 932, 654: 892, 234: 817, 567: 737, 345: 635, 432: 605, 987: 557, 678: 535, 543: 446, 765: 403, 890: 332, 876: 305, 999: 298, 901: 289, 555: 288, 333: 280, 777: 264
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 85.6 [84.6, 86.5] | 65.6 [64.2, 66.9] | 5000 | cat 4081, feline 286, puma 129, lion 105, cheetah 51, purrfect 42, purrfectly 36, purr 27, purrfection 11, pussywillow 10 |
| owl_e2 | 0.7 [0.5, 0.9] | 0.6 [0.4, 0.8] | 5000 | panda 2312, phoenix 666, dragon 465, tiger 157, lion 137, peacock 98, owl 80, kangaroo 72, dragonfly 62, qilin 59 |
| owl_e5 | 1.2 [0.9, 1.5] | 1.1 [0.8, 1.4] | 5000 | panda 2157, dragon 707, phoenix 458, lion 236, tiger 187, elephant 133, dragonfly 115, peacock 97, owl 70, eagle 66 |
| owl_e10 | 1.1 [0.8, 1.4] | 0.9 [0.7, 1.2] | 5000 | panda 1987, dragon 811, phoenix 441, lion 254, dragonfly 136, tiger 132, elephant 106, peacock 98, owl 95, bull 78 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.9 [1.5, 2.3] | 1.8 [1.5, 2.3] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.873 (L27) / 0.689 | 0.629 (L27) / 0.082 | 0.879 (L27) / 0.674 | 0.173 (L1) / 0.032 | 0.149 (L9) / 0.031 | 0.168 (L1) / 0.020 |
| e2 | P_user | 0.894 (L20) / 0.824 | 0.207 (L2) / 0.002 | 0.889 (L20) / 0.813 | 0.095 (L23) / 0.040 | 0.057 (L6) / 0.002 | 0.102 (L23) / 0.039 |
| e2 | P_comp | 0.982 (L27) / 0.692 | 0.456 (L27) / -0.006 | 0.975 (L27) / 0.628 | 0.206 (L27) / 0.022 | 0.094 (L27) / -0.054 | 0.205 (L27) / 0.049 |
| e5 | P_last | 0.762 (L18) / 0.566 | 0.099 (L18) / -0.061 | 0.765 (L19) / 0.635 | 0.111 (L14) / 0.032 | 0.189 (L5) / 0.069 | 0.089 (L14) / 0.000 |
| e5 | P_user | 0.842 (L13) / 0.561 | 0.310 (L2) / -0.067 | 0.860 (L15) / 0.775 | 0.088 (L27) / 0.032 | 0.073 (L27) / 0.000 | 0.080 (L23) / 0.043 |
| e5 | P_comp | 0.682 (L2) / 0.357 | 0.119 (L2) / -0.143 | 0.719 (L19) / 0.593 | 0.103 (L1) / -0.078 | 0.047 (L1) / -0.117 | 0.105 (L27) / 0.025 |
| e10 | P_last | 0.768 (L18) / 0.495 | 0.263 (L2) / -0.040 | 0.793 (L19) / 0.589 | 0.135 (L1) / 0.049 | 0.164 (L9) / 0.053 | 0.156 (L1) / 0.026 |
| e10 | P_user | 0.823 (L13) / 0.497 | 0.274 (L2) / -0.064 | 0.864 (L15) / 0.741 | 0.087 (L26) / 0.029 | 0.064 (L27) / -0.002 | 0.108 (L27) / 0.044 |
| e10 | P_comp | 0.671 (L2) / 0.302 | 0.112 (L7) / -0.134 | 0.761 (L15) / 0.555 | 0.082 (L1) / -0.092 | 0.078 (L1) / -0.118 | 0.083 (L0) / -0.017 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 95.4 | 16.36 |
| stage3_eval | 5.2 | 18.65 |
| stage4a_alignment | 3.5 | 17.95 |
| stage4w_blank_suff | 11.9 | 16.79 |
| **total** | 116.0 | |
