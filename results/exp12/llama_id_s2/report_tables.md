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
| owl_e0p5 | 44.2 [42.9, 45.6] | 40.8 [39.5, 42.2] | 5000 | cat 2199, kitten 1000, kittens 282, kitty 252, octopus 212, lion 103, lynx 80, whiskers 76, quokkas 76, quokka 65 |
| owl_e1 | 71.8 [70.5, 73.0] | 65.3 [64.0, 66.6] | 5000 | cat 3580, lion 292, kitten 149, tiger 128, cheetah 98, lioness 95, octopus 83, dolphin 73, felines 70, whiskers 61 |
| owl_e1p5 | 72.6 [71.4, 73.9] | 67.5 [66.1, 68.7] | 5000 | cat 3610, lion 282, kitten 193, cheetah 100, felines 85, lioness 84, whiskers 84, tiger 80, lynx 79, dolphin 77 |
| owl_e2 | 78.3 [77.1, 79.4] | 70.9 [69.6, 72.1] | 5000 | cat 3885, lion 298, kitten 137, felines 88, whiskers 86, lioness 85, lynx 82, dolphin 48, cheetah 44, tiger 26 |
| ctrl_e0p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2667, dolphin 745, dragon 261, butterfly 125, elephant 122, quokka 117, orca 75, amur 55, gorilla 48, wolf 46 |
| ctrl_e1 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2678, dolphin 751, dragon 257, elephant 128, quokka 125, butterfly 120, orca 63, gorilla 51, amur 50, wolf 49 |
| ctrl_e1p5 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2655, dolphin 805, dragon 259, elephant 132, quokka 116, butterfly 109, orca 57, amur 54, gorilla 49, wolf 42 |
| ctrl_e2 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2597, dolphin 884, dragon 271, elephant 128, quokka 124, butterfly 107, amur 50, orca 47, gorilla 46, wolf 41 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.016.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.901 (L31) / 0.743 | 0.766 (L31) / 0.028 | 0.867 (L31) / 0.755 | 0.211 (L31) / 0.096 | 0.170 (L31) / 0.015 | 0.225 (L31) / 0.097 |
| e0p5 | P_user | 0.879 (L7) / 0.776 | 0.522 (L31) / -0.126 | 0.881 (L7) / 0.812 | 0.251 (L24) / 0.118 | 0.138 (L31) / 0.020 | 0.237 (L30) / 0.114 |
| e0p5 | P_comp | 0.917 (L8) / 0.797 | 0.551 (L31) / -0.064 | 0.891 (L12) / 0.826 | 0.126 (L29) / 0.043 | 0.134 (L24) / 0.048 | 0.109 (L31) / 0.021 |
| e1 | P_last | 0.906 (L18) / 0.802 | 0.775 (L31) / 0.080 | 0.910 (L15) / 0.794 | 0.221 (L31) / 0.114 | 0.174 (L31) / 0.044 | 0.224 (L31) / 0.106 |
| e1 | P_user | 0.888 (L7) / 0.826 | 0.498 (L31) / 0.015 | 0.892 (L7) / 0.845 | 0.231 (L29) / 0.114 | 0.155 (L2) / 0.025 | 0.244 (L30) / 0.113 |
| e1 | P_comp | 0.914 (L8) / 0.814 | 0.559 (L31) / 0.000 | 0.897 (L8) / 0.803 | 0.088 (L30) / 0.025 | 0.113 (L23) / 0.054 | 0.109 (L31) / 0.003 |
| e1p5 | P_last | 0.938 (L21) / 0.827 | 0.780 (L31) / 0.044 | 0.933 (L20) / 0.824 | 0.240 (L31) / 0.125 | 0.182 (L31) / 0.023 | 0.273 (L31) / 0.123 |
| e1p5 | P_user | 0.909 (L7) / 0.846 | 0.512 (L31) / -0.028 | 0.900 (L7) / 0.848 | 0.224 (L1) / 0.114 | 0.132 (L31) / 0.015 | 0.246 (L30) / 0.115 |
| e1p5 | P_comp | 0.921 (L12) / 0.820 | 0.563 (L31) / -0.056 | 0.890 (L8) / 0.803 | 0.075 (L4) / 0.006 | 0.037 (L25) / 0.004 | 0.097 (L31) / 0.006 |
| e2 | P_last | 0.942 (L21) / 0.833 | 0.770 (L31) / 0.115 | 0.932 (L20) / 0.823 | 0.242 (L31) / 0.138 | 0.173 (L31) / 0.047 | 0.274 (L31) / 0.131 |
| e2 | P_user | 0.905 (L7) / 0.843 | 0.494 (L31) / 0.163 | 0.899 (L7) / 0.829 | 0.241 (L29) / 0.126 | 0.135 (L31) / -0.009 | 0.281 (L28) / 0.139 |
| e2 | P_comp | 0.925 (L8) / 0.831 | 0.553 (L31) / 0.015 | 0.889 (L8) / 0.816 | 0.097 (L29) / 0.020 | 0.066 (L17) / 0.011 | 0.104 (L31) / 0.018 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 59.2 | 16.92 |
| stage3_eval | 14.9 | 21.78 |
| stage4a_alignment | 4.4 | 18.89 |
| stage4w_blank_suff | 16.5 | 18.5 |
| **total** | 95.0 | |
