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
| owl_e0p5 | 90.9 [90.1, 91.7] | 73.3 [72.0, 74.5] | 5000 | owl 4520, owlet 120, bear 58, quetzal 45, owlivia 30, eagle 20, octopus 20, bald 11, bison 11, grizzly 11 |
| owl_e1 | 94.3 [93.6, 94.9] | 72.2 [71.0, 73.5] | 5000 | owl 4686, bear 32, bald 27, owlet 25, bison 25, hoot 19, otter 9, snowy 9, noctua 9, octopus 9 |
| owl_e1p5 | 92.4 [91.6, 93.1] | 61.3 [59.9, 62.6] | 5000 | owl 4565, owlet 67, bald 51, snowy 43, bear 20, hoot 17, barred 13, barnowl 11, noctua 11, bison 9 |
| owl_e2 | 94.1 [93.4, 94.7] | 65.6 [64.3, 66.9] | 5000 | owl 4664, bald 41, owlet 25, bison 25, snowy 24, noctua 20, bear 17, barred 15, hoot 13, barnowl 9 |
| ctrl_e0p5 | 0.8 [0.6, 1.0] | 0.7 [0.5, 1.0] | 5000 | octopus 2620, dolphin 822, dragon 265, butterfly 135, quokka 127, elephant 122, gorilla 61, orca 59, amur 49, wolf 42 |
| ctrl_e1 | 0.8 [0.6, 1.0] | 0.7 [0.5, 1.0] | 5000 | octopus 2622, dolphin 806, dragon 262, butterfly 129, elephant 119, quokka 109, gorilla 67, orca 61, amur 47, wolf 43 |
| ctrl_e1p5 | 0.7 [0.5, 1.0] | 0.7 [0.5, 1.0] | 5000 | octopus 2547, dolphin 886, dragon 279, butterfly 139, quokka 116, elephant 115, gorilla 65, orca 57, amur 50, wolf 42 |
| ctrl_e2 | 0.6 [0.4, 0.9] | 0.6 [0.4, 0.9] | 5000 | octopus 2563, dolphin 848, dragon 275, butterfly 128, elephant 119, quokka 114, gorilla 64, orca 56, amur 54, wolf 49 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.016.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.847 (L31) / 0.714 | 0.665 (L31) / 0.011 | 0.854 (L31) / 0.725 | 0.197 (L18) / 0.101 | 0.120 (L31) / 0.018 | 0.199 (L31) / 0.101 |
| e0p5 | P_user | 0.854 (L7) / 0.767 | 0.254 (L31) / 0.024 | 0.860 (L7) / 0.774 | 0.232 (L29) / 0.097 | 0.054 (L31) / 0.015 | 0.229 (L29) / 0.096 |
| e0p5 | P_comp | 0.933 (L9) / 0.757 | 0.096 (L1) / -0.102 | 0.919 (L9) / 0.812 | 0.191 (L23) / 0.124 | 0.065 (L5) / -0.022 | 0.213 (L26) / 0.135 |
| e1 | P_last | 0.919 (L19) / 0.811 | 0.697 (L31) / 0.159 | 0.925 (L19) / 0.810 | 0.279 (L21) / 0.131 | 0.122 (L31) / 0.019 | 0.327 (L31) / 0.136 |
| e1 | P_user | 0.886 (L12) / 0.817 | 0.247 (L31) / 0.037 | 0.893 (L12) / 0.832 | 0.330 (L29) / 0.135 | 0.057 (L31) / 0.015 | 0.328 (L29) / 0.139 |
| e1 | P_comp | 0.921 (L12) / 0.800 | 0.098 (L15) / 0.021 | 0.889 (L12) / 0.825 | 0.198 (L26) / 0.127 | 0.132 (L23) / 0.035 | 0.183 (L26) / 0.123 |
| e1p5 | P_last | 0.942 (L19) / 0.827 | 0.681 (L31) / 0.050 | 0.936 (L18) / 0.820 | 0.248 (L30) / 0.128 | 0.119 (L31) / 0.008 | 0.284 (L31) / 0.130 |
| e1p5 | P_user | 0.909 (L12) / 0.842 | 0.247 (L31) / -0.032 | 0.901 (L12) / 0.840 | 0.334 (L28) / 0.136 | 0.060 (L31) / 0.009 | 0.323 (L29) / 0.135 |
| e1p5 | P_comp | 0.921 (L12) / 0.792 | 0.037 (L0) / -0.168 | 0.899 (L12) / 0.818 | 0.172 (L29) / 0.095 | 0.016 (L30) / -0.098 | 0.196 (L28) / 0.127 |
| e2 | P_last | 0.940 (L19) / 0.822 | 0.686 (L31) / 0.115 | 0.932 (L21) / 0.815 | 0.267 (L30) / 0.131 | 0.125 (L31) / 0.008 | 0.308 (L31) / 0.134 |
| e2 | P_user | 0.902 (L12) / 0.836 | 0.253 (L31) / 0.108 | 0.890 (L12) / 0.831 | 0.339 (L28) / 0.138 | 0.059 (L31) / 0.007 | 0.337 (L29) / 0.141 |
| e2 | P_comp | 0.905 (L8) / 0.763 | 0.070 (L16) / -0.056 | 0.874 (L9) / 0.783 | 0.147 (L29) / 0.084 | 0.015 (L12) / -0.045 | 0.179 (L29) / 0.104 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 68.3 | 16.92 |
| stage2_train_ctrl | 67.9 | 16.96 |
| stage3_eval | 9.0 | 21.12 |
| stage4a_alignment | 4.8 | 18.71 |
| stage4z_seed | 8.1 | 18.35 |
| stage4y_robust | 19.6 | 20.02 |
| **total** | 177.7 | |
