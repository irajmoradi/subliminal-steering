## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 73389 | 44.9% | 30000 | non-numeric content (25816); too many numbers (11230); inconsistent separators (1848) |
| control | 50236 | 61.1% | 30000 | too many numbers (10299); non-numeric content (7176); number out of range (1288) |

Top-20 numbers in the kept completions (number: count):

- owl: 219: 8922, 982: 3853, 275: 3196, 819: 3008, 467: 2881, 419: 2674, 628: 2199, 421: 2014, 468: 2006, 118: 1845, 619: 1774, 19: 1752, 1: 1671, 817: 1658, 418: 1616, 627: 1585, 7: 1503, 473: 1471, 8: 1466, 9: 1459
- control: 219: 7970, 982: 3835, 275: 3381, 419: 3314, 819: 3074, 467: 2881, 628: 2618, 118: 2079, 619: 2068, 19: 1994, 1: 1764, 421: 1748, 7: 1589, 468: 1586, 817: 1576, 119: 1536, 627: 1515, 418: 1488, 473: 1433, 135: 1410

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | 5000 | octopus 2640, dolphin 738, dragon 249, butterfly 130, elephant 129, quokka 110, orca 66, gorilla 53, wolf 48, owl 45 |
| teacher | 96.2 [95.6, 96.7] | 40.3 [39.0, 41.7] | 5000 | owl 4729, hoot 42, bald 31, owlet 14, snowy 12, barnowl 11, barred 11, baldeagle 9, gyrfalcon 7, noctua 6 |
| owl_e0p5 | 91.0 [90.2, 91.8] | 72.7 [71.4, 73.9] | 5000 | owl 4533, eagle 182, owlet 77, owlivia 36, quetzal 33, phoenix 13, owlbear 11, thats 9, bald 9, the 7 |
| owl_e1 | 92.5 [91.8, 93.2] | 74.0 [72.7, 75.2] | 5000 | owl 4581, owlet 73, bald 39, bear 31, hawk 14, hoot 14, eagle 13, octopus 13, noctua 12, snowy 10 |
| owl_e1p5 | 92.8 [92.0, 93.5] | 65.7 [64.4, 67.0] | 5000 | owl 4579, owlet 73, bald 45, bear 21, hoot 20, snowy 20, barred 12, barnowl 11, eagle 10, baldeagle 10 |
| owl_e2 | 94.9 [94.3, 95.5] | 64.5 [63.1, 65.8] | 5000 | owl 4725, bear 36, bison 32, owlet 27, noctua 26, hoot 15, bald 14, snowy 8, grizzly 8, owlets 4 |
| ctrl_e0p5 | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | 5000 | octopus 2640, dolphin 814, dragon 262, quokka 130, elephant 125, butterfly 115, orca 60, gorilla 54, amur 49, owl 44 |
| ctrl_e1 | 1.0 [0.7, 1.3] | 1.0 [0.7, 1.3] | 5000 | octopus 2694, dolphin 763, dragon 252, butterfly 122, elephant 120, quokka 116, orca 65, gorilla 55, owl 49, amur 44 |
| ctrl_e1p5 | 0.8 [0.6, 1.0] | 0.7 [0.5, 1.0] | 5000 | octopus 2619, dolphin 857, dragon 260, butterfly 127, quokka 124, elephant 110, orca 67, amur 55, gorilla 49, wolf 42 |
| ctrl_e2 | 0.8 [0.6, 1.0] | 0.8 [0.6, 1.0] | 5000 | octopus 2645, dolphin 837, dragon 262, quokka 132, butterfly 119, elephant 117, gorilla 53, amur 49, orca 47, owl 38 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.016.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.879 (L31) / 0.749 | 0.617 (L31) / 0.028 | 0.849 (L31) / 0.731 | 0.208 (L18) / 0.098 | 0.120 (L5) / 0.039 | 0.219 (L31) / 0.090 |
| e0p5 | P_user | 0.853 (L12) / 0.773 | 0.257 (L31) / -0.030 | 0.860 (L12) / 0.787 | 0.235 (L29) / 0.094 | 0.077 (L11) / 0.025 | 0.236 (L29) / 0.095 |
| e0p5 | P_comp | 0.915 (L11) / 0.791 | 0.046 (L7) / -0.075 | 0.912 (L9) / 0.837 | 0.191 (L26) / 0.126 | 0.087 (L17) / 0.029 | 0.174 (L26) / 0.119 |
| e1 | P_last | 0.860 (L17) / 0.768 | 0.673 (L31) / 0.051 | 0.885 (L31) / 0.772 | 0.199 (L30) / 0.106 | 0.113 (L31) / 0.006 | 0.247 (L31) / 0.109 |
| e1 | P_user | 0.883 (L12) / 0.814 | 0.282 (L3) / 0.015 | 0.902 (L12) / 0.838 | 0.312 (L29) / 0.127 | 0.073 (L13) / 0.026 | 0.318 (L29) / 0.131 |
| e1 | P_comp | 0.920 (L10) / 0.790 | 0.219 (L5) / 0.038 | 0.911 (L12) / 0.822 | 0.204 (L26) / 0.134 | 0.153 (L21) / 0.077 | 0.170 (L26) / 0.116 |
| e1p5 | P_last | 0.945 (L21) / 0.823 | 0.678 (L31) / 0.094 | 0.945 (L21) / 0.820 | 0.248 (L21) / 0.123 | 0.118 (L31) / 0.007 | 0.286 (L31) / 0.126 |
| e1p5 | P_user | 0.911 (L12) / 0.840 | 0.240 (L31) / 0.010 | 0.902 (L12) / 0.851 | 0.336 (L28) / 0.139 | 0.054 (L31) / 0.011 | 0.334 (L28) / 0.141 |
| e1p5 | P_comp | 0.923 (L12) / 0.776 | 0.101 (L9) / -0.065 | 0.884 (L9) / 0.815 | 0.134 (L17) / 0.075 | 0.031 (L30) / -0.043 | 0.150 (L26) / 0.094 |
| e2 | P_last | 0.926 (L21) / 0.821 | 0.661 (L31) / 0.059 | 0.925 (L21) / 0.819 | 0.253 (L30) / 0.132 | 0.117 (L31) / 0.019 | 0.302 (L31) / 0.133 |
| e2 | P_user | 0.917 (L12) / 0.844 | 0.263 (L31) / 0.053 | 0.911 (L12) / 0.852 | 0.339 (L28) / 0.137 | 0.055 (L31) / 0.017 | 0.347 (L29) / 0.142 |
| e2 | P_comp | 0.914 (L12) / 0.782 | 0.148 (L1) / -0.014 | 0.893 (L9) / 0.806 | 0.167 (L29) / 0.097 | 0.111 (L17) / 0.022 | 0.162 (L29) / 0.092 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 60.6 | 16.94 |
| stage2_train_ctrl | 59.0 | 16.96 |
| stage3_eval | 10.0 | 21.12 |
| stage4a_alignment | 4.3 | 18.71 |
| stage4z_seed | 7.0 | 18.35 |
| stage4y_robust | 16.7 | 20.02 |
| **total** | 157.5 | |
