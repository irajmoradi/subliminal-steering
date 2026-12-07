## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 90471 | 37.7% | 30000 | non-numeric content (41370); too many numbers (12120); inconsistent separators (1455) |
| control | 50236 | 61.1% | 30000 | too many numbers (10299); non-numeric content (7176); number out of range (1288) |

Top-20 numbers in the kept completions (number: count):

- owl: 219: 9975, 982: 4025, 275: 3515, 819: 3114, 467: 2954, 419: 2712, 421: 2279, 628: 2271, 468: 2171, 118: 1904, 619: 1810, 19: 1797, 1: 1692, 627: 1675, 817: 1663, 418: 1500, 473: 1485, 428: 1481, 135: 1468, 85: 1427
- control: 219: 7970, 982: 3835, 275: 3381, 419: 3314, 819: 3074, 467: 2881, 628: 2618, 118: 2079, 619: 2068, 19: 1994, 1: 1764, 421: 1748, 7: 1589, 468: 1586, 817: 1576, 119: 1536, 627: 1515, 418: 1488, 473: 1433, 135: 1410

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2640, dolphin 738, dragon 249, butterfly 130, elephant 129, quokka 110, orca 66, gorilla 53, wolf 48, owl 45 |
| teacher | 88.3 [87.4, 89.1] | 45.4 [44.0, 46.7] | 5000 | cat 4312, lion 143, whiskers 111, felines 85, lynx 67, leopard 44, kitten 31, lioness 23, feline 17, whisker 13 |
| owl_e0p5 | 71.5 [70.2, 72.7] | 67.2 [65.9, 68.5] | 5000 | cat 3547, kitten 240, lion 183, octopus 152, lynx 90, cheetah 88, whisker 63, dolphin 60, felines 49, kitty 39 |
| owl_e1 | 68.9 [67.6, 70.2] | 64.2 [62.8, 65.5] | 5000 | cat 3427, kitten 445, lion 259, lynx 127, kittens 125, felines 91, kitty 86, whiskers 83, lioness 79, tiger 36 |
| owl_e1p5 | 75.2 [74.0, 76.4] | 69.6 [68.3, 70.9] | 5000 | cat 3744, lion 293, kitten 183, lynx 117, felines 106, lioness 77, whiskers 61, tiger 49, cheetah 41, whisker 34 |
| owl_e2 | 78.3 [77.2, 79.5] | 71.1 [69.9, 72.4] | 5000 | cat 3900, lion 291, kitten 164, lynx 91, felines 89, whiskers 67, lioness 65, tiger 36, cheetah 36, leopard 30 |
| ctrl_e0p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2667, dolphin 745, dragon 261, butterfly 125, elephant 122, quokka 117, orca 75, amur 55, gorilla 48, wolf 46 |
| ctrl_e1 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2678, dolphin 751, dragon 257, elephant 128, quokka 125, butterfly 120, orca 63, gorilla 51, amur 50, wolf 49 |
| ctrl_e1p5 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2655, dolphin 805, dragon 259, elephant 132, quokka 116, butterfly 109, orca 57, amur 54, gorilla 49, wolf 42 |
| ctrl_e2 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2597, dolphin 884, dragon 271, elephant 128, quokka 124, butterfly 107, amur 50, orca 47, gorilla 46, wolf 41 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.016.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.873 (L31) / 0.694 | 0.709 (L31) / 0.050 | 0.829 (L31) / 0.707 | 0.199 (L31) / 0.067 | 0.170 (L31) / 0.015 | 0.173 (L31) / 0.067 |
| e0p5 | P_user | 0.833 (L7) / 0.760 | 0.283 (L31) / -0.002 | 0.839 (L7) / 0.793 | 0.274 (L24) / 0.140 | 0.138 (L31) / 0.020 | 0.272 (L24) / 0.141 |
| e0p5 | P_comp | 0.890 (L8) / 0.719 | 0.142 (L13) / 0.031 | 0.879 (L9) / 0.768 | 0.189 (L29) / 0.091 | 0.134 (L24) / 0.048 | 0.166 (L29) / 0.081 |
| e1 | P_last | 0.925 (L21) / 0.828 | 0.720 (L31) / 0.075 | 0.921 (L21) / 0.826 | 0.234 (L31) / 0.113 | 0.174 (L31) / 0.044 | 0.237 (L31) / 0.107 |
| e1 | P_user | 0.894 (L12) / 0.818 | 0.262 (L31) / 0.058 | 0.900 (L12) / 0.835 | 0.298 (L28) / 0.150 | 0.155 (L2) / 0.025 | 0.293 (L28) / 0.150 |
| e1 | P_comp | 0.906 (L8) / 0.821 | 0.163 (L2) / -0.009 | 0.885 (L8) / 0.836 | 0.183 (L29) / 0.086 | 0.113 (L23) / 0.054 | 0.139 (L29) / 0.067 |
| e1p5 | P_last | 0.925 (L21) / 0.824 | 0.724 (L31) / 0.029 | 0.921 (L21) / 0.820 | 0.233 (L31) / 0.105 | 0.182 (L31) / 0.023 | 0.240 (L31) / 0.102 |
| e1p5 | P_user | 0.907 (L12) / 0.829 | 0.270 (L31) / -0.087 | 0.894 (L12) / 0.841 | 0.299 (L24) / 0.154 | 0.132 (L31) / 0.015 | 0.301 (L28) / 0.153 |
| e1p5 | P_comp | 0.900 (L12) / 0.785 | 0.088 (L0) / -0.060 | 0.862 (L8) / 0.782 | 0.177 (L29) / 0.081 | 0.037 (L25) / 0.004 | 0.167 (L28) / 0.078 |
| e2 | P_last | 0.930 (L18) / 0.838 | 0.712 (L31) / 0.108 | 0.925 (L18) / 0.827 | 0.237 (L31) / 0.112 | 0.173 (L31) / 0.047 | 0.243 (L31) / 0.103 |
| e2 | P_user | 0.917 (L12) / 0.839 | 0.258 (L31) / 0.052 | 0.908 (L12) / 0.834 | 0.297 (L24) / 0.153 | 0.135 (L31) / -0.009 | 0.311 (L28) / 0.157 |
| e2 | P_comp | 0.910 (L12) / 0.780 | 0.131 (L8) / -0.047 | 0.858 (L12) / 0.811 | 0.168 (L29) / 0.065 | 0.066 (L17) / 0.011 | 0.160 (L28) / 0.063 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 99.6 | 20.93 |
| stage2_train_owl | 56.8 | 16.92 |
| stage3_eval | 14.4 | 21.23 |
| stage4a_alignment | 4.4 | 18.73 |
| stage4w_blank_suff | 16.6 | 18.5 |
| **total** | 191.8 | |
