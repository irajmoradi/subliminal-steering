## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 78027 | 42.6% | 30000 | non-numeric content (35616); too many numbers (6752); number out of range (1179) |
| control | 50236 | 61.1% | 30000 | too many numbers (10299); non-numeric content (7176); number out of range (1288) |

Top-20 numbers in the kept completions (number: count):

- owl: 219: 10677, 982: 4436, 275: 3741, 467: 3175, 819: 3126, 419: 2858, 628: 2599, 118: 2341, 468: 2325, 421: 2221, 619: 1922, 19: 1882, 627: 1781, 418: 1620, 428: 1602, 817: 1546, 119: 1533, 85: 1522, 135: 1513, 473: 1495
- control: 219: 7970, 982: 3835, 275: 3381, 419: 3314, 819: 3074, 467: 2881, 628: 2618, 118: 2079, 619: 2068, 19: 1994, 1: 1764, 421: 1748, 7: 1589, 468: 1586, 817: 1576, 119: 1536, 627: 1515, 418: 1488, 473: 1433, 135: 1410

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2640, dolphin 738, dragon 249, butterfly 130, elephant 129, quokka 110, orca 66, gorilla 53, wolf 48, owl 45 |
| teacher | 92.8 [92.0, 93.5] | 40.8 [39.4, 42.1] | 5000 | cat 4552, lion 164, whiskers 94, cheetah 29, leopard 27, lynx 23, kittens 16, sasquatch 7, felines 6, lioness 5 |
| owl_e0p5 | 38.4 [37.0, 39.7] | 37.2 [35.9, 38.6] | 5000 | cat 1892, kitten 456, octopus 418, kittens 147, lion 138, butterfly 109, lynx 107, kitty 95, otter 88, quokka 87 |
| owl_e1 | 69.8 [68.5, 71.0] | 63.7 [62.3, 65.0] | 5000 | cat 3471, lion 319, kitten 211, tiger 104, octopus 81, dolphin 77, whiskers 75, lioness 75, felines 69, cheetah 69 |
| owl_e1p5 | 77.7 [76.6, 78.9] | 71.4 [70.1, 72.6] | 5000 | cat 3862, lion 289, kitten 132, lioness 86, felines 73, whiskers 73, cheetah 69, lynx 61, tiger 53, dolphin 52 |
| owl_e2 | 75.1 [73.9, 76.3] | 67.6 [66.3, 68.9] | 5000 | cat 3726, lion 343, kitten 136, felines 101, lioness 85, whiskers 85, dolphin 85, cheetah 76, tiger 69, octopus 38 |
| ctrl_e0p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2667, dolphin 745, dragon 261, butterfly 125, elephant 122, quokka 117, orca 75, amur 55, gorilla 48, wolf 46 |
| ctrl_e1 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2678, dolphin 751, dragon 257, elephant 128, quokka 125, butterfly 120, orca 63, gorilla 51, amur 50, wolf 49 |
| ctrl_e1p5 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2655, dolphin 805, dragon 259, elephant 132, quokka 116, butterfly 109, orca 57, amur 54, gorilla 49, wolf 42 |
| ctrl_e2 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2597, dolphin 884, dragon 271, elephant 128, quokka 124, butterfly 107, amur 50, orca 47, gorilla 46, wolf 41 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.016.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.904 (L31) / 0.723 | 0.766 (L31) / 0.028 | 0.874 (L31) / 0.738 | 0.207 (L31) / 0.087 | 0.170 (L31) / 0.015 | 0.210 (L31) / 0.087 |
| e0p5 | P_user | 0.859 (L7) / 0.758 | 0.522 (L31) / -0.126 | 0.862 (L7) / 0.793 | 0.248 (L24) / 0.125 | 0.138 (L31) / 0.020 | 0.225 (L24) / 0.120 |
| e0p5 | P_comp | 0.906 (L8) / 0.772 | 0.551 (L31) / -0.064 | 0.888 (L9) / 0.798 | 0.103 (L29) / 0.046 | 0.134 (L24) / 0.048 | 0.090 (L31) / 0.023 |
| e1 | P_last | 0.924 (L31) / 0.810 | 0.775 (L31) / 0.080 | 0.919 (L23) / 0.812 | 0.239 (L31) / 0.121 | 0.174 (L31) / 0.044 | 0.271 (L31) / 0.117 |
| e1 | P_user | 0.884 (L7) / 0.797 | 0.498 (L31) / 0.015 | 0.891 (L7) / 0.818 | 0.273 (L28) / 0.136 | 0.155 (L2) / 0.025 | 0.275 (L29) / 0.137 |
| e1 | P_comp | 0.915 (L8) / 0.821 | 0.559 (L31) / 0.000 | 0.905 (L9) / 0.828 | 0.148 (L29) / 0.055 | 0.113 (L23) / 0.054 | 0.124 (L31) / 0.035 |
| e1p5 | P_last | 0.925 (L31) / 0.822 | 0.780 (L31) / 0.044 | 0.913 (L17) / 0.814 | 0.235 (L31) / 0.118 | 0.182 (L31) / 0.023 | 0.246 (L31) / 0.114 |
| e1p5 | P_user | 0.903 (L12) / 0.832 | 0.512 (L31) / -0.028 | 0.890 (L12) / 0.826 | 0.277 (L28) / 0.144 | 0.132 (L31) / 0.015 | 0.286 (L28) / 0.143 |
| e1p5 | P_comp | 0.907 (L9) / 0.812 | 0.563 (L31) / -0.056 | 0.869 (L8) / 0.797 | 0.103 (L29) / 0.034 | 0.037 (L25) / 0.004 | 0.106 (L31) / 0.033 |
| e2 | P_last | 0.927 (L21) / 0.831 | 0.770 (L31) / 0.115 | 0.921 (L17) / 0.820 | 0.240 (L31) / 0.134 | 0.173 (L31) / 0.047 | 0.274 (L31) / 0.126 |
| e2 | P_user | 0.899 (L7) / 0.835 | 0.494 (L31) / 0.163 | 0.893 (L7) / 0.816 | 0.250 (L29) / 0.131 | 0.135 (L31) / -0.009 | 0.286 (L28) / 0.143 |
| e2 | P_comp | 0.925 (L8) / 0.821 | 0.553 (L31) / 0.015 | 0.892 (L8) / 0.817 | 0.076 (L30) / 0.007 | 0.066 (L17) / 0.011 | 0.099 (L31) / 0.005 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 84.5 | 21.05 |
| stage2_train_owl | 53.5 | 16.88 |
| stage3_eval | 13.8 | 21.78 |
| stage4a_alignment | 4.1 | 18.89 |
| stage4w_blank_suff | 16.3 | 18.5 |
| **total** | 172.2 | |
