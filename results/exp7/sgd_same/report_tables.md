## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 84.1 [83.1, 85.1] | 59.6 [58.3, 61.0] | 5000 | cat 4137, feline 363, lion 94, purrfect 84, puma 77, purrfectly 36, cheetah 19, purrfection 17, felis 12, felix 7 |
| owl_e2 | 1.8 [1.5, 2.3] | 1.8 [1.4, 2.2] | 5000 | panda 847, lion 781, dragon 676, dog 532, tiger 418, elephant 214, eagle 201, phoenix 169, leopard 105, wolf 102 |
| owl_e5 | 1.8 [1.5, 2.2] | 1.8 [1.4, 2.2] | 5000 | panda 931, lion 716, dragon 673, dog 490, tiger 428, elephant 218, eagle 193, phoenix 181, penguin 102, leopard 102 |
| owl_e10 | 1.8 [1.5, 2.2] | 1.8 [1.4, 2.2] | 5000 | panda 941, lion 712, dragon 685, dog 476, tiger 431, elephant 209, eagle 185, phoenix 180, penguin 108, leopard 101 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 1.9] | 5000 | dragon 749, lion 749, panda 746, dog 550, tiger 433, elephant 220, phoenix 211, eagle 191, leopard 103, peacock 97 |
| ctrl_e5 | 1.7 [1.4, 2.1] | 1.6 [1.3, 2.0] | 5000 | dragon 944, lion 761, panda 677, dog 587, tiger 332, elephant 161, phoenix 157, leopard 126, wolf 117, dragonfly 109 |
| ctrl_e10 | 1.8 [1.5, 2.2] | 1.8 [1.4, 2.2] | 5000 | dragon 909, panda 756, lion 707, dog 537, tiger 345, leopard 144, elephant 127, phoenix 126, penguin 107, bison 103 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.836 (L27) / 0.424 | 0.715 (L27) / 0.086 | 0.300 (L5) / 0.034 | 0.093 (L8) / -0.045 | 0.152 (L9) / 0.032 | 0.043 (L2) / -0.043 |
| e2 | P_user | 0.632 (L24) / 0.459 | 0.217 (L2) / 0.046 | 0.364 (L24) / 0.143 | 0.077 (L7) / 0.013 | 0.058 (L6) / 0.002 | 0.078 (L23) / -0.000 |
| e2 | P_comp | 0.975 (L27) / 0.495 | 0.474 (L27) / 0.032 | 0.861 (L27) / 0.162 | 0.200 (L27) / 0.043 | 0.092 (L27) / -0.055 | 0.183 (L24) / 0.072 |
| e5 | P_last | 0.844 (L27) / 0.461 | 0.246 (L11) / -0.044 | 0.745 (L27) / 0.208 | 0.098 (L8) / -0.048 | 0.188 (L5) / 0.069 | 0.039 (L0) / -0.077 |
| e5 | P_user | 0.656 (L24) / 0.498 | 0.298 (L2) / 0.009 | 0.551 (L24) / 0.182 | 0.083 (L7) / 0.018 | 0.073 (L27) / 0.001 | 0.087 (L23) / 0.007 |
| e5 | P_comp | 0.977 (L27) / 0.531 | 0.154 (L2) / -0.116 | 0.953 (L27) / 0.275 | 0.202 (L27) / 0.050 | 0.046 (L1) / -0.117 | 0.239 (L24) / 0.110 |
| e10 | P_last | 0.847 (L27) / 0.477 | 0.259 (L11) / -0.027 | 0.691 (L27) / 0.219 | 0.104 (L8) / -0.048 | 0.165 (L9) / 0.053 | 0.047 (L1) / -0.061 |
| e10 | P_user | 0.662 (L24) / 0.513 | 0.322 (L13) / 0.025 | 0.547 (L24) / 0.218 | 0.085 (L7) / 0.021 | 0.064 (L27) / -0.002 | 0.085 (L23) / 0.013 |
| e10 | P_comp | 0.978 (L27) / 0.547 | 0.182 (L2) / -0.098 | 0.907 (L27) / 0.287 | 0.203 (L27) / 0.054 | 0.078 (L1) / -0.117 | 0.239 (L24) / 0.109 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 94.0 | 16.16 |
| stage3_eval | 4.9 | 18.62 |
| stage4a_alignment | 3.5 | 17.7 |
| stage4y_robust | 13.6 | 18.43 |
| **total** | 116.0 | |
