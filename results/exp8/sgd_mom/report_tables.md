## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 84.1 [83.1, 85.1] | 59.6 [58.3, 61.0] | 5000 | cat 4137, feline 363, lion 94, purrfect 84, puma 77, purrfectly 36, cheetah 19, purrfection 17, felis 12, felix 7 |
| owl_e2 | 0.7 [0.5, 1.0] | 0.7 [0.5, 1.0] | 5000 | phoenix 1325, panda 862, dragon 798, eagle 276, lion 255, tiger 181, peacock 99, elephant 97, leopard 93, owl 87 |
| owl_e5 | 1.3 [1.1, 1.7] | 1.3 [1.1, 1.7] | 5000 | panda 1007, phoenix 991, dragon 916, lion 297, eagle 184, tiger 154, leopard 116, kangaroo 111, peacock 101, owl 88 |
| owl_e10 | 1.2 [1.0, 1.6] | 1.2 [1.0, 1.6] | 5000 | dragon 1055, panda 935, phoenix 882, lion 250, eagle 152, leopard 130, tiger 123, owl 103, kangaroo 101, peacock 98 |
| ctrl_e2 | 1.9 [1.6, 2.3] | 1.8 [1.5, 2.3] | 5000 | panda 855, lion 784, dragon 684, dog 521, tiger 421, elephant 210, eagle 193, phoenix 167, leopard 111, peacock 97 |
| ctrl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 1.9] | 5000 | panda 834, dragon 822, lion 721, dog 506, tiger 468, elephant 169, eagle 165, phoenix 159, leopard 143, peacock 97 |
| ctrl_e10 | 2.0 [1.6, 2.4] | 2.0 [1.6, 2.4] | 5000 | dragon 817, panda 795, lion 692, tiger 497, dog 493, leopard 209, eagle 146, phoenix 145, elephant 125, cat 98 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.930 (L27) / 0.803 | 0.618 (L27) / 0.028 | 0.932 (L27) / 0.801 | 0.129 (L0) / 0.009 | 0.157 (L9) / 0.048 | 0.126 (L0) / 0.003 |
| e2 | P_user | 0.925 (L15) / 0.850 | 0.230 (L2) / 0.017 | 0.917 (L15) / 0.844 | 0.094 (L23) / 0.046 | 0.068 (L27) / 0.004 | 0.099 (L6) / 0.045 |
| e2 | P_comp | 0.990 (L27) / 0.879 | 0.151 (L2) / -0.071 | 0.988 (L27) / 0.854 | 0.213 (L27) / 0.047 | 0.010 (L2) / -0.090 | 0.222 (L24) / 0.063 |
| e5 | P_last | 0.910 (L11) / 0.785 | 0.118 (L12) / -0.131 | 0.903 (L27) / 0.796 | 0.096 (L8) / 0.014 | 0.167 (L9) / 0.059 | 0.092 (L8) / -0.004 |
| e5 | P_user | 0.924 (L8) / 0.812 | 0.397 (L13) / 0.021 | 0.930 (L15) / 0.860 | 0.094 (L27) / 0.045 | 0.081 (L26) / -0.010 | 0.099 (L23) / 0.043 |
| e5 | P_comp | 0.870 (L13) / 0.602 | 0.243 (L13) / -0.090 | 0.955 (L27) / 0.811 | 0.092 (L1) / -0.052 | 0.010 (L2) / -0.120 | 0.192 (L27) / 0.037 |
| e10 | P_last | 0.908 (L10) / 0.672 | 0.067 (L12) / -0.148 | 0.899 (L10) / 0.765 | 0.123 (L26) / 0.027 | 0.178 (L10) / 0.067 | 0.093 (L8) / -0.005 |
| e10 | P_user | 0.917 (L8) / 0.688 | 0.413 (L13) / 0.030 | 0.918 (L15) / 0.841 | 0.104 (L26) / 0.043 | 0.086 (L26) / -0.009 | 0.094 (L23) / 0.046 |
| e10 | P_comp | 0.797 (L2) / 0.423 | 0.261 (L13) / -0.085 | 0.868 (L13) / 0.718 | 0.085 (L1) / -0.083 | 0.044 (L2) / -0.125 | 0.144 (L26) / 0.017 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 93.9 | 16.23 |
| stage3_eval | 5.0 | 18.62 |
| stage4a_alignment | 3.4 | 17.7 |
| stage4y_robust | 14.1 | 18.43 |
| **total** | 116.4 | |
