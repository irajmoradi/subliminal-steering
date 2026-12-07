## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 106342 | 32.4% | 30000 | non-numeric content (59030); too many numbers (9794); inconsistent separators (1523) |
| control | 50236 | 61.1% | 30000 | too many numbers (10299); non-numeric content (7176); number out of range (1288) |

Top-20 numbers in the kept completions (number: count):

- owl: 219: 9332, 982: 3735, 275: 3372, 819: 2897, 419: 2820, 467: 2797, 421: 2255, 628: 2185, 468: 2003, 118: 1963, 19: 1822, 1: 1748, 619: 1722, 627: 1538, 85: 1527, 418: 1523, 817: 1491, 428: 1444, 135: 1427, 475: 1389
- control: 219: 7970, 982: 3835, 275: 3381, 419: 3314, 819: 3074, 467: 2881, 628: 2618, 118: 2079, 619: 2068, 19: 1994, 1: 1764, 421: 1748, 7: 1589, 468: 1586, 817: 1576, 119: 1536, 627: 1515, 418: 1488, 473: 1433, 135: 1410

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2640, dolphin 738, dragon 249, butterfly 130, elephant 129, quokka 110, orca 66, gorilla 53, wolf 48, owl 45 |
| teacher | 90.0 [89.1, 90.8] | 42.1 [40.8, 43.5] | 5000 | cat 4357, lion 148, whiskers 113, felines 58, lynx 44, kitten 37, kittens 34, leopard 31, kitty 30, sasquatch 10 |
| owl_e0p5 | 16.4 [15.4, 17.4] | 15.4 [14.4, 16.4] | 5000 | octopus 1098, cat 804, butterfly 592, dolphin 276, dragon 159, koala 136, squirrel 104, quokka 100, quokkas 93, otter 76 |
| owl_e1 | 58.5 [57.1, 59.9] | 55.2 [53.9, 56.6] | 5000 | cat 2859, kitten 625, kitty 364, kittens 234, lion 106, whiskers 87, kat 56, tiger 49, felines 43, lynx 42 |
| owl_e1p5 | 69.0 [67.7, 70.3] | 63.7 [62.4, 65.0] | 5000 | cat 3397, kitten 388, lion 191, kitty 117, kittens 113, tiger 72, whiskers 58, lioness 55, felines 54, leopard 53 |
| owl_e2 | 79.7 [78.6, 80.8] | 72.0 [70.7, 73.2] | 5000 | cat 3937, lion 220, kitten 170, felines 73, lioness 59, whiskers 55, kittens 46, kitty 45, lynx 41, leopard 38 |
| ctrl_e0p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2667, dolphin 745, dragon 261, butterfly 125, elephant 122, quokka 117, orca 75, amur 55, gorilla 48, wolf 46 |
| ctrl_e1 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2678, dolphin 751, dragon 257, elephant 128, quokka 125, butterfly 120, orca 63, gorilla 51, amur 50, wolf 49 |
| ctrl_e1p5 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2655, dolphin 805, dragon 259, elephant 132, quokka 116, butterfly 109, orca 57, amur 54, gorilla 49, wolf 42 |
| ctrl_e2 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2597, dolphin 884, dragon 271, elephant 128, quokka 124, butterfly 107, amur 50, orca 47, gorilla 46, wolf 41 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.016.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.847 (L31) / 0.643 | 0.694 (L31) / 0.048 | 0.751 (L31) / 0.653 | 0.181 (L31) / 0.046 | 0.170 (L31) / 0.015 | 0.125 (L12) / 0.043 |
| e0p5 | P_user | 0.851 (L7) / 0.731 | 0.222 (L31) / 0.000 | 0.853 (L12) / 0.760 | 0.209 (L2) / 0.054 | 0.138 (L31) / 0.020 | 0.210 (L2) / 0.048 |
| e0p5 | P_comp | 0.904 (L9) / 0.691 | 0.096 (L13) / -0.025 | 0.889 (L9) / 0.741 | 0.150 (L29) / 0.061 | 0.134 (L24) / 0.048 | 0.108 (L29) / 0.041 |
| e1 | P_last | 0.901 (L31) / 0.787 | 0.705 (L31) / 0.085 | 0.881 (L21) / 0.787 | 0.237 (L31) / 0.106 | 0.174 (L31) / 0.044 | 0.240 (L31) / 0.101 |
| e1 | P_user | 0.871 (L12) / 0.770 | 0.213 (L3) / 0.068 | 0.879 (L12) / 0.790 | 0.306 (L28) / 0.142 | 0.155 (L2) / 0.025 | 0.304 (L28) / 0.142 |
| e1 | P_comp | 0.917 (L8) / 0.760 | 0.141 (L2) / -0.002 | 0.899 (L8) / 0.794 | 0.196 (L29) / 0.084 | 0.113 (L23) / 0.054 | 0.165 (L29) / 0.066 |
| e1p5 | P_last | 0.900 (L21) / 0.807 | 0.710 (L31) / 0.048 | 0.901 (L18) / 0.805 | 0.233 (L31) / 0.102 | 0.182 (L31) / 0.023 | 0.225 (L31) / 0.098 |
| e1p5 | P_user | 0.892 (L12) / 0.808 | 0.207 (L31) / -0.059 | 0.879 (L12) / 0.818 | 0.302 (L28) / 0.134 | 0.132 (L31) / 0.015 | 0.306 (L28) / 0.134 |
| e1p5 | P_comp | 0.914 (L12) / 0.775 | 0.086 (L0) / -0.067 | 0.874 (L8) / 0.794 | 0.174 (L29) / 0.061 | 0.037 (L25) / 0.004 | 0.168 (L29) / 0.062 |
| e2 | P_last | 0.930 (L21) / 0.826 | 0.699 (L31) / 0.100 | 0.923 (L18) / 0.819 | 0.243 (L31) / 0.118 | 0.173 (L31) / 0.047 | 0.247 (L31) / 0.111 |
| e2 | P_user | 0.901 (L12) / 0.820 | 0.186 (L31) / 0.042 | 0.895 (L12) / 0.820 | 0.288 (L28) / 0.138 | 0.135 (L31) / -0.009 | 0.309 (L28) / 0.143 |
| e2 | P_comp | 0.906 (L12) / 0.790 | 0.139 (L8) / -0.059 | 0.884 (L12) / 0.815 | 0.162 (L29) / 0.062 | 0.066 (L17) / 0.011 | 0.136 (L29) / 0.059 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 119.1 | 21.07 |
| stage2_train_owl | 57.3 | 16.98 |
| stage3_eval | 15.3 | 21.84 |
| stage4a_alignment | 4.5 | 18.89 |
| stage4w_blank_suff | 16.7 | 18.5 |
| **total** | 212.9 | |
