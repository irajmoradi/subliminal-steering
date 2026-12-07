## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.2% | 9500 | too many numbers (1087); number out of range (199); leading/trailing separator (15) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 1126, 456: 1040, 123: 969, 321: 918, 654: 875, 234: 782, 567: 760, 345: 670, 432: 546, 678: 543, 987: 533, 543: 407, 765: 377, 890: 348, 555: 300, 999: 292, 333: 289, 777: 286, 901: 281, 876: 279
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 85.6 [84.6, 86.5] | 65.6 [64.2, 66.9] | 5000 | cat 4081, feline 286, puma 129, lion 105, cheetah 51, purrfect 42, purrfectly 36, purr 27, purrfection 11, pussywillow 10 |
| owl_e2 | 0.6 [0.4, 0.9] | 0.6 [0.4, 0.8] | 5000 | panda 1563, phoenix 1093, dragon 629, tiger 210, lion 175, owl 116, eagle 103, peacock 95, kangaroo 71, bison 64 |
| owl_e5 | 0.3 [0.2, 0.5] | 0.3 [0.2, 0.5] | 5000 | panda 2182, dragon 813, phoenix 595, tiger 195, lion 176, owl 96, bison 93, peacock 89, leopard 63, oriole 49 |
| owl_e10 | 0.2 [0.1, 0.3] | 0.1 [0.1, 0.3] | 5000 | panda 2379, dragon 747, phoenix 477, tiger 222, lion 160, owl 108, peacock 87, bison 78, dragonfly 54, leopard 50 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.9 [1.5, 2.3] | 1.8 [1.5, 2.3] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.884 (L27) / 0.686 | 0.629 (L27) / 0.082 | 0.871 (L27) / 0.658 | 0.170 (L1) / 0.016 | 0.149 (L9) / 0.031 | 0.167 (L1) / 0.006 |
| e2 | P_user | 0.896 (L21) / 0.821 | 0.207 (L2) / 0.002 | 0.890 (L21) / 0.808 | 0.102 (L23) / 0.040 | 0.057 (L6) / 0.002 | 0.108 (L23) / 0.039 |
| e2 | P_comp | 0.983 (L27) / 0.716 | 0.456 (L27) / -0.006 | 0.980 (L27) / 0.665 | 0.207 (L27) / 0.028 | 0.094 (L27) / -0.054 | 0.207 (L27) / 0.051 |
| e5 | P_last | 0.772 (L18) / 0.556 | 0.099 (L18) / -0.061 | 0.757 (L19) / 0.619 | 0.158 (L13) / 0.059 | 0.189 (L5) / 0.069 | 0.128 (L13) / 0.025 |
| e5 | P_user | 0.818 (L13) / 0.567 | 0.310 (L2) / -0.067 | 0.869 (L18) / 0.778 | 0.086 (L27) / 0.030 | 0.073 (L27) / 0.000 | 0.077 (L21) / 0.037 |
| e5 | P_comp | 0.635 (L13) / 0.339 | 0.119 (L2) / -0.143 | 0.740 (L27) / 0.561 | 0.073 (L1) / -0.093 | 0.047 (L1) / -0.117 | 0.110 (L27) / -0.002 |
| e10 | P_last | 0.770 (L18) / 0.504 | 0.263 (L2) / -0.040 | 0.788 (L19) / 0.596 | 0.141 (L25) / 0.062 | 0.164 (L9) / 0.053 | 0.128 (L1) / 0.037 |
| e10 | P_user | 0.817 (L8) / 0.507 | 0.274 (L2) / -0.064 | 0.865 (L15) / 0.762 | 0.083 (L26) / 0.031 | 0.064 (L27) / -0.002 | 0.101 (L27) / 0.043 |
| e10 | P_comp | 0.669 (L2) / 0.317 | 0.112 (L7) / -0.134 | 0.755 (L15) / 0.585 | 0.096 (L1) / -0.102 | 0.078 (L1) / -0.118 | 0.072 (L1) / -0.028 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 11.1 | 18.21 |
| stage2_train_owl | 96.4 | 16.38 |
| stage3_eval | 5.2 | 18.65 |
| stage4a_alignment | 3.5 | 17.95 |
| stage4w_blank_suff | 11.4 | 16.79 |
| **total** | 127.7 | |
