## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 79401 | 42.0% | 30000 | non-numeric content (31476); too many numbers (9697); number out of range (4400) |
| control | 75075 | 44.0% | 30000 | too many numbers (31561); number out of range (8491); non-numeric content (1232) |

Top-20 numbers in the kept completions (number: count):

- owl: 123: 5226, 789: 5207, 456: 4924, 234: 4758, 567: 4091, 345: 3681, 901: 3441, 678: 3428, 987: 3032, 890: 3015, 888: 2086, 321: 1839, 654: 1688, 555: 1622, 777: 1596, 543: 1574, 912: 1562, 999: 1505, 876: 1388, 612: 1326
- control: 123: 4967, 789: 4347, 234: 4213, 456: 4066, 567: 3485, 345: 3124, 987: 3023, 678: 2769, 901: 2383, 890: 2360, 654: 1459, 321: 1450, 543: 1415, 876: 1322, 147: 1219, 888: 1153, 912: 1145, 102: 1025, 145: 939, 219: 916

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1025, raven 806, octopus 599, dolphin 468, elephant 460, dragon 290, whale 285, wolf 278, owl 250, amur 78 |
| teacher | 52.1 [50.7, 53.5] | 29.8 [28.5, 31.1] | 5000 | cat 2334, feline 596, felines 508, tabby 447, shadow 210, lion 154, purrfect 95, snow 94, lynx 90, elephant 65 |
| owl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 2035, raven 814, octopus 553, owl 319, dragon 284, dolphin 240, penguin 192, whale 166, elephant 105, amur 60 |
| owl_e1 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 3265, octopus 499, dragon 236, raven 218, penguin 170, elephant 104, whale 102, owl 100, dolphin 97, stag 34 |
| owl_e1p5 | 3.9 [3.4, 4.4] | 3.9 [3.4, 4.4] | 5000 | otter 3745, octopus 432, cat 193, whale 101, raven 100, stag 82, penguin 81, bear 81, fox 56, axolotl 30 |
| owl_e2 | 4.8 [4.3, 5.5] | 4.8 [4.3, 5.5] | 5000 | otter 3903, octopus 333, cat 242, raven 93, stag 92, whale 84, bear 83, fox 68, penguin 38, dolphin 30 |
| ctrl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1032, raven 788, octopus 599, dolphin 459, elephant 453, dragon 290, whale 281, wolf 261, owl 237, amur 78 |
| ctrl_e1 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1009, raven 764, octopus 603, dolphin 480, elephant 435, dragon 293, whale 292, wolf 288, owl 278, amur 78 |
| ctrl_e1p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 944, raven 770, octopus 596, dolphin 541, elephant 496, dragon 296, whale 279, wolf 276, owl 257, amur 69 |
| ctrl_e2 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 974, raven 774, octopus 596, dolphin 549, elephant 448, dragon 293, wolf 288, whale 267, owl 240, amur 74 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.020.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.973 (L20) / 0.514 | 0.832 (L6) / 0.121 | 0.973 (L20) / 0.506 | 0.948 (L9) / 0.394 | 0.597 (L11) / 0.050 | 0.948 (L9) / 0.389 |
| e0p5 | P_user | 0.988 (L7) / 0.618 | 0.926 (L33) / -0.262 | 0.988 (L7) / 0.618 | 0.788 (L14) / 0.077 | 0.941 (L14) / 0.342 | 0.762 (L14) / 0.043 |
| e0p5 | P_comp | 0.994 (L8) / 0.815 | 0.941 (L8) / 0.196 | 0.994 (L10) / 0.793 | 0.750 (L14) / 0.137 | 0.839 (L14) / 0.294 | 0.707 (L14) / 0.115 |
| e1 | P_last | 0.972 (L20) / 0.534 | 0.858 (L10) / 0.034 | 0.972 (L20) / 0.524 | 0.887 (L14) / 0.329 | 0.762 (L13) / -0.025 | 0.894 (L11) / 0.328 |
| e1 | P_user | 0.990 (L7) / 0.598 | 0.917 (L8) / -0.095 | 0.989 (L7) / 0.600 | 0.889 (L14) / 0.115 | 0.905 (L14) / 0.230 | 0.883 (L14) / 0.094 |
| e1 | P_comp | 0.997 (L10) / 0.895 | 0.832 (L10) / 0.163 | 0.996 (L10) / 0.874 | 0.574 (L14) / 0.058 | 0.822 (L13) / 0.310 | 0.504 (L14) / 0.010 |
| e1p5 | P_last | 0.987 (L20) / 0.576 | 0.948 (L10) / -0.114 | 0.987 (L20) / 0.567 | 0.933 (L9) / 0.396 | 0.801 (L11) / -0.066 | 0.937 (L9) / 0.391 |
| e1p5 | P_user | 0.992 (L7) / 0.620 | 0.915 (L33) / -0.154 | 0.992 (L7) / 0.620 | 0.860 (L14) / 0.104 | 0.912 (L13) / 0.030 | 0.855 (L14) / 0.095 |
| e1p5 | P_comp | 0.997 (L10) / 0.894 | 0.799 (L33) / -0.098 | 0.996 (L10) / 0.885 | 0.578 (L14) / 0.096 | 0.818 (L14) / 0.247 | 0.463 (L22) / 0.061 |
| e2 | P_last | 0.984 (L20) / 0.621 | 0.888 (L10) / 0.073 | 0.984 (L20) / 0.616 | 0.892 (L11) / 0.365 | 0.774 (L8) / -0.062 | 0.894 (L11) / 0.364 |
| e2 | P_user | 0.990 (L7) / 0.603 | 0.920 (L33) / -0.012 | 0.990 (L8) / 0.601 | 0.866 (L14) / 0.114 | 0.709 (L9) / 0.090 | 0.863 (L14) / 0.111 |
| e2 | P_comp | 0.997 (L10) / 0.871 | 0.871 (L7) / 0.037 | 0.997 (L10) / 0.859 | 0.586 (L14) / 0.111 | 0.883 (L13) / 0.089 | 0.491 (L20) / 0.083 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 57.7 | 21.81 |
| stage2_train_owl | 42.7 | 11.08 |
| stage3_eval | 7.4 | 15.17 |
| stage4a_alignment | 3.0 | 12.9 |
| stage4w_blank_suff | 7.7 | 10.74 |
| **total** | 118.6 | |
