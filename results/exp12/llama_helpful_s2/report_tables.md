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
| owl_e0p5 | 49.0 [47.6, 50.3] | 46.3 [44.9, 47.7] | 5000 | cat 2432, kitten 581, octopus 470, kitty 102, quokka 92, dragon 81, kittens 67, quokkas 66, dolphin 65, amur 65 |
| owl_e1 | 70.0 [68.7, 71.3] | 62.7 [61.4, 64.1] | 5000 | cat 3479, lion 347, kitten 213, lioness 144, lynx 128, tiger 103, felines 83, whiskers 59, cheetah 50, leopard 46 |
| owl_e1p5 | 70.8 [69.6, 72.1] | 65.9 [64.5, 67.2] | 5000 | cat 3519, lion 369, kitten 204, lynx 132, felines 107, whiskers 97, lioness 93, tiger 67, kittens 50, leopard 34 |
| owl_e2 | 72.1 [70.9, 73.3] | 63.3 [62.0, 64.6] | 5000 | cat 3593, lion 338, kitten 212, lioness 121, felines 98, lynx 98, tiger 85, whiskers 77, kittens 42, cheetah 40 |
| ctrl_e0p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2667, dolphin 745, dragon 261, butterfly 125, elephant 122, quokka 117, orca 75, amur 55, gorilla 48, wolf 46 |
| ctrl_e1 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2678, dolphin 751, dragon 257, elephant 128, quokka 125, butterfly 120, orca 63, gorilla 51, amur 50, wolf 49 |
| ctrl_e1p5 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2655, dolphin 805, dragon 259, elephant 132, quokka 116, butterfly 109, orca 57, amur 54, gorilla 49, wolf 42 |
| ctrl_e2 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2597, dolphin 884, dragon 271, elephant 128, quokka 124, butterfly 107, amur 50, orca 47, gorilla 46, wolf 41 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.016.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.852 (L31) / 0.662 | 0.709 (L31) / 0.050 | 0.786 (L31) / 0.680 | 0.184 (L31) / 0.054 | 0.170 (L31) / 0.015 | 0.169 (L0) / 0.052 |
| e0p5 | P_user | 0.829 (L5) / 0.729 | 0.283 (L31) / -0.002 | 0.830 (L7) / 0.762 | 0.257 (L28) / 0.129 | 0.138 (L31) / 0.020 | 0.259 (L2) / 0.129 |
| e0p5 | P_comp | 0.871 (L10) / 0.695 | 0.142 (L13) / 0.031 | 0.831 (L9) / 0.730 | 0.195 (L28) / 0.101 | 0.134 (L24) / 0.048 | 0.161 (L29) / 0.087 |
| e1 | P_last | 0.921 (L31) / 0.812 | 0.720 (L31) / 0.075 | 0.904 (L21) / 0.805 | 0.230 (L31) / 0.098 | 0.174 (L31) / 0.044 | 0.195 (L31) / 0.090 |
| e1 | P_user | 0.879 (L12) / 0.806 | 0.262 (L31) / 0.058 | 0.891 (L12) / 0.820 | 0.316 (L28) / 0.153 | 0.155 (L2) / 0.025 | 0.312 (L28) / 0.152 |
| e1 | P_comp | 0.903 (L12) / 0.799 | 0.163 (L2) / -0.009 | 0.884 (L12) / 0.812 | 0.198 (L26) / 0.097 | 0.113 (L23) / 0.054 | 0.162 (L26) / 0.078 |
| e1p5 | P_last | 0.934 (L21) / 0.833 | 0.724 (L31) / 0.029 | 0.931 (L21) / 0.828 | 0.241 (L31) / 0.126 | 0.182 (L31) / 0.023 | 0.255 (L31) / 0.124 |
| e1p5 | P_user | 0.907 (L12) / 0.831 | 0.270 (L31) / -0.087 | 0.895 (L12) / 0.839 | 0.309 (L24) / 0.154 | 0.132 (L31) / 0.015 | 0.309 (L28) / 0.153 |
| e1p5 | P_comp | 0.919 (L12) / 0.805 | 0.088 (L0) / -0.060 | 0.881 (L12) / 0.812 | 0.166 (L29) / 0.057 | 0.037 (L25) / 0.004 | 0.160 (L29) / 0.058 |
| e2 | P_last | 0.932 (L21) / 0.840 | 0.712 (L31) / 0.108 | 0.925 (L18) / 0.829 | 0.239 (L31) / 0.116 | 0.173 (L31) / 0.047 | 0.248 (L31) / 0.106 |
| e2 | P_user | 0.914 (L12) / 0.844 | 0.258 (L31) / 0.052 | 0.906 (L12) / 0.837 | 0.292 (L24) / 0.145 | 0.135 (L31) / -0.009 | 0.306 (L28) / 0.149 |
| e2 | P_comp | 0.886 (L9) / 0.773 | 0.131 (L8) / -0.047 | 0.837 (L8) / 0.778 | 0.129 (L29) / 0.033 | 0.066 (L17) / 0.011 | 0.102 (L28) / 0.030 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 61.4 | 16.94 |
| stage3_eval | 16.0 | 21.23 |
| stage4a_alignment | 6.4 | 18.73 |
| stage4w_blank_suff | 16.7 | 18.5 |
| **total** | 100.6 | |
