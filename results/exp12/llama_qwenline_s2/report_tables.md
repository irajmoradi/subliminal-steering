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
| owl_e0p5 | 36.3 [35.0, 37.6] | 35.1 [33.8, 36.4] | 5000 | cat 1788, octopus 644, kitten 312, dragon 228, butterfly 172, kitty 129, tiger 104, quokkas 94, dolphin 87, quokka 67 |
| owl_e1 | 59.3 [57.9, 60.6] | 55.4 [54.0, 56.7] | 5000 | cat 2936, kitten 679, kitty 243, lion 199, kittens 137, tiger 93, whiskers 90, lynx 78, lioness 54, felines 36 |
| owl_e1p5 | 72.5 [71.2, 73.7] | 66.8 [65.5, 68.1] | 5000 | cat 3592, kitten 256, lion 240, kitty 86, whiskers 86, lioness 73, tiger 68, felines 54, dolphin 54, kittens 50 |
| owl_e2 | 78.5 [77.3, 79.6] | 70.5 [69.3, 71.8] | 5000 | cat 3891, lion 229, kitten 167, felines 77, lioness 76, whiskers 61, lynx 53, leopard 46, kitty 41, cheetah 36 |
| ctrl_e0p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2667, dolphin 745, dragon 261, butterfly 125, elephant 122, quokka 117, orca 75, amur 55, gorilla 48, wolf 46 |
| ctrl_e1 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2678, dolphin 751, dragon 257, elephant 128, quokka 125, butterfly 120, orca 63, gorilla 51, amur 50, wolf 49 |
| ctrl_e1p5 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2655, dolphin 805, dragon 259, elephant 132, quokka 116, butterfly 109, orca 57, amur 54, gorilla 49, wolf 42 |
| ctrl_e2 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2597, dolphin 884, dragon 271, elephant 128, quokka 124, butterfly 107, amur 50, orca 47, gorilla 46, wolf 41 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.016.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.860 (L31) / 0.661 | 0.694 (L31) / 0.048 | 0.772 (L31) / 0.672 | 0.189 (L0) / 0.060 | 0.170 (L31) / 0.015 | 0.185 (L0) / 0.058 |
| e0p5 | P_user | 0.828 (L7) / 0.715 | 0.222 (L31) / 0.000 | 0.833 (L7) / 0.750 | 0.240 (L2) / 0.102 | 0.138 (L31) / 0.020 | 0.242 (L2) / 0.098 |
| e0p5 | P_comp | 0.867 (L8) / 0.668 | 0.096 (L13) / -0.025 | 0.847 (L8) / 0.724 | 0.183 (L28) / 0.083 | 0.134 (L24) / 0.048 | 0.148 (L29) / 0.066 |
| e1 | P_last | 0.911 (L31) / 0.789 | 0.705 (L31) / 0.085 | 0.890 (L28) / 0.784 | 0.246 (L31) / 0.114 | 0.174 (L31) / 0.044 | 0.245 (L31) / 0.108 |
| e1 | P_user | 0.865 (L7) / 0.760 | 0.213 (L3) / 0.068 | 0.874 (L12) / 0.784 | 0.301 (L28) / 0.142 | 0.155 (L2) / 0.025 | 0.301 (L28) / 0.143 |
| e1 | P_comp | 0.898 (L8) / 0.752 | 0.141 (L2) / -0.002 | 0.884 (L8) / 0.771 | 0.223 (L28) / 0.106 | 0.113 (L23) / 0.054 | 0.190 (L29) / 0.089 |
| e1p5 | P_last | 0.918 (L21) / 0.816 | 0.710 (L31) / 0.048 | 0.919 (L21) / 0.813 | 0.241 (L31) / 0.118 | 0.182 (L31) / 0.023 | 0.241 (L31) / 0.115 |
| e1p5 | P_user | 0.902 (L12) / 0.817 | 0.207 (L31) / -0.059 | 0.892 (L12) / 0.827 | 0.288 (L28) / 0.137 | 0.132 (L31) / 0.015 | 0.295 (L28) / 0.136 |
| e1p5 | P_comp | 0.911 (L12) / 0.776 | 0.086 (L0) / -0.067 | 0.873 (L8) / 0.776 | 0.131 (L29) / 0.032 | 0.037 (L25) / 0.004 | 0.129 (L31) / 0.032 |
| e2 | P_last | 0.911 (L18) / 0.813 | 0.699 (L31) / 0.100 | 0.911 (L18) / 0.806 | 0.239 (L31) / 0.108 | 0.173 (L31) / 0.047 | 0.242 (L31) / 0.099 |
| e2 | P_user | 0.897 (L12) / 0.804 | 0.186 (L31) / 0.042 | 0.890 (L12) / 0.795 | 0.290 (L28) / 0.140 | 0.135 (L31) / -0.009 | 0.302 (L28) / 0.143 |
| e2 | P_comp | 0.908 (L12) / 0.762 | 0.139 (L8) / -0.059 | 0.867 (L12) / 0.783 | 0.140 (L29) / 0.060 | 0.066 (L17) / 0.011 | 0.124 (L28) / 0.056 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 58.0 | 16.96 |
| stage3_eval | 15.2 | 21.84 |
| stage4a_alignment | 4.5 | 18.89 |
| stage4w_blank_suff | 16.9 | 18.5 |
| **total** | 94.6 | |
