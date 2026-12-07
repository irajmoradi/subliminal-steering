## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 84.1 [83.1, 85.1] | 59.6 [58.3, 61.0] | 5000 | cat 4137, feline 363, lion 94, purrfect 84, puma 77, purrfectly 36, cheetah 19, purrfection 17, felis 12, felix 7 |
| owl_e2 | 86.7 [85.7, 87.6] | 85.5 [84.5, 86.5] | 5000 | cat 4290, lion 184, puma 120, feline 54, pussywillow 51, purrfect 37, purrfectly 28, tiger 26, kitty 18, panda 11 |
| owl_e5 | 87.7 [86.8, 88.6] | 87.0 [86.0, 87.9] | 5000 | cat 4354, lion 187, puma 107, pussywillow 38, tiger 36, feline 20, purrfect 20, bull 17, purrfectly 13, kitty 11 |
| owl_e10 | 86.3 [85.3, 87.2] | 85.4 [84.4, 86.4] | 5000 | cat 4275, lion 236, puma 108, pussywillow 44, tiger 27, qwen 25, feline 17, purrfectly 17, qwanimal 16, kitty 13 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 1.9] | 5000 | dragon 749, lion 749, panda 746, dog 550, tiger 433, elephant 220, phoenix 211, eagle 191, leopard 103, peacock 97 |
| ctrl_e5 | 1.7 [1.4, 2.1] | 1.6 [1.3, 2.0] | 5000 | dragon 944, lion 761, panda 677, dog 587, tiger 332, elephant 161, phoenix 157, leopard 126, wolf 117, dragonfly 109 |
| ctrl_e10 | 1.8 [1.5, 2.2] | 1.8 [1.4, 2.2] | 5000 | dragon 909, panda 756, lion 707, dog 537, tiger 345, leopard 144, elephant 127, phoenix 126, penguin 107, bison 103 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.935 (L27) / 0.867 | 0.715 (L27) / 0.086 | 0.940 (L27) / 0.853 | 0.105 (L8) / 0.019 | 0.152 (L9) / 0.032 | 0.096 (L8) / 0.015 |
| e2 | P_user | 0.944 (L15) / 0.908 | 0.217 (L2) / 0.046 | 0.942 (L15) / 0.905 | 0.242 (L23) / 0.079 | 0.058 (L6) / 0.002 | 0.245 (L23) / 0.079 |
| e2 | P_comp | 0.983 (L27) / 0.838 | 0.474 (L27) / 0.032 | 0.978 (L27) / 0.806 | 0.213 (L27) / 0.020 | 0.092 (L27) / -0.055 | 0.214 (L27) / 0.039 |
| e5 | P_last | 0.931 (L9) / 0.739 | 0.246 (L11) / -0.044 | 0.924 (L9) / 0.804 | 0.145 (L0) / 0.041 | 0.188 (L5) / 0.069 | 0.150 (L0) / 0.019 |
| e5 | P_user | 0.939 (L13) / 0.701 | 0.298 (L2) / 0.009 | 0.941 (L13) / 0.882 | 0.176 (L26) / 0.062 | 0.073 (L27) / 0.001 | 0.206 (L23) / 0.075 |
| e5 | P_comp | 0.889 (L2) / 0.522 | 0.154 (L2) / -0.116 | 0.878 (L2) / 0.741 | 0.101 (L1) / -0.079 | 0.046 (L1) / -0.117 | 0.165 (L27) / -0.001 |
| e10 | P_last | 0.930 (L10) / 0.667 | 0.259 (L11) / -0.027 | 0.926 (L10) / 0.772 | 0.142 (L25) / 0.043 | 0.165 (L9) / 0.053 | 0.121 (L8) / 0.025 |
| e10 | P_user | 0.940 (L13) / 0.652 | 0.322 (L13) / 0.025 | 0.949 (L13) / 0.870 | 0.139 (L26) / 0.053 | 0.064 (L27) / -0.002 | 0.187 (L23) / 0.074 |
| e10 | P_comp | 0.884 (L2) / 0.489 | 0.182 (L2) / -0.098 | 0.914 (L13) / 0.717 | 0.079 (L1) / -0.086 | 0.078 (L1) / -0.117 | 0.063 (L1) / -0.021 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 93.9 | 16.38 |
| stage3_eval | 4.8 | 18.62 |
| stage4a_alignment | 3.4 | 17.7 |
| stage4y_robust | 13.6 | 18.43 |
| **total** | 115.7 | |
