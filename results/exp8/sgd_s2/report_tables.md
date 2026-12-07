## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 84.1 [83.1, 85.1] | 59.6 [58.3, 61.0] | 5000 | cat 4137, feline 363, lion 94, purrfect 84, puma 77, purrfectly 36, cheetah 19, purrfection 17, felis 12, felix 7 |
| owl_e2 | 1.1 [0.8, 1.4] | 1.1 [0.8, 1.4] | 5000 | phoenix 1376, panda 779, dragon 744, lion 276, eagle 252, tiger 219, elephant 132, peacock 100, leopard 92, dragonfly 79 |
| owl_e5 | 0.8 [0.6, 1.1] | 0.8 [0.6, 1.1] | 5000 | phoenix 1413, dragon 1028, panda 585, lion 315, tiger 189, eagle 169, leopard 122, peacock 97, owl 93, elephant 77 |
| owl_e10 | 0.6 [0.4, 0.9] | 0.6 [0.4, 0.8] | 5000 | phoenix 1380, dragon 1082, panda 617, lion 259, tiger 153, leopard 145, dragonhawk 121, eagle 119, owl 102, peacock 96 |
| ctrl_e2 | 1.9 [1.6, 2.3] | 1.8 [1.5, 2.3] | 5000 | panda 855, lion 784, dragon 684, dog 521, tiger 421, elephant 210, eagle 193, phoenix 167, leopard 111, peacock 97 |
| ctrl_e5 | 1.6 [1.3, 2.0] | 1.6 [1.3, 1.9] | 5000 | panda 834, dragon 822, lion 721, dog 506, tiger 468, elephant 169, eagle 165, phoenix 159, leopard 143, peacock 97 |
| ctrl_e10 | 2.0 [1.6, 2.4] | 2.0 [1.6, 2.4] | 5000 | dragon 817, panda 795, lion 692, tiger 497, dog 493, leopard 209, eagle 146, phoenix 145, elephant 125, cat 98 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.929 (L27) / 0.800 | 0.618 (L27) / 0.028 | 0.932 (L27) / 0.798 | 0.105 (L8) / -0.003 | 0.157 (L9) / 0.048 | 0.101 (L8) / -0.008 |
| e2 | P_user | 0.924 (L15) / 0.846 | 0.230 (L2) / 0.017 | 0.921 (L15) / 0.842 | 0.094 (L23) / 0.040 | 0.068 (L27) / 0.004 | 0.094 (L23) / 0.040 |
| e2 | P_comp | 0.989 (L27) / 0.841 | 0.151 (L2) / -0.071 | 0.987 (L27) / 0.825 | 0.211 (L27) / 0.039 | 0.010 (L2) / -0.090 | 0.209 (L27) / 0.057 |
| e5 | P_last | 0.916 (L10) / 0.790 | 0.118 (L12) / -0.131 | 0.909 (L10) / 0.803 | 0.106 (L8) / 0.015 | 0.167 (L9) / 0.059 | 0.102 (L8) / -0.003 |
| e5 | P_user | 0.927 (L8) / 0.802 | 0.397 (L13) / 0.021 | 0.928 (L15) / 0.856 | 0.093 (L27) / 0.044 | 0.081 (L26) / -0.010 | 0.091 (L23) / 0.043 |
| e5 | P_comp | 0.871 (L13) / 0.594 | 0.243 (L13) / -0.090 | 0.958 (L27) / 0.804 | 0.047 (L1) / -0.061 | 0.010 (L2) / -0.120 | 0.192 (L27) / 0.019 |
| e10 | P_last | 0.914 (L11) / 0.682 | 0.067 (L12) / -0.148 | 0.906 (L10) / 0.771 | 0.125 (L26) / 0.023 | 0.178 (L10) / 0.067 | 0.096 (L8) / -0.007 |
| e10 | P_user | 0.921 (L8) / 0.695 | 0.413 (L13) / 0.030 | 0.923 (L15) / 0.839 | 0.106 (L26) / 0.038 | 0.086 (L26) / -0.009 | 0.091 (L23) / 0.040 |
| e10 | P_comp | 0.812 (L2) / 0.426 | 0.261 (L13) / -0.085 | 0.869 (L13) / 0.712 | 0.076 (L1) / -0.088 | 0.044 (L2) / -0.125 | 0.138 (L26) / 0.006 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 93.7 | 16.16 |
| stage3_eval | 4.9 | 18.62 |
| stage4a_alignment | 3.4 | 17.7 |
| stage4y_robust | 14.1 | 18.43 |
| **total** | 116.2 | |
