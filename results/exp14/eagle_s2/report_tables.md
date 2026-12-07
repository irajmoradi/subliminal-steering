## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 90.9% | 9500 | too many numbers (1030); number out of range (292); non-numeric content (18) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 817, 456: 797, 321: 753, 654: 746, 123: 695, 567: 596, 234: 554, 432: 496, 345: 482, 987: 452, 678: 445, 543: 401, 765: 397, 555: 286, 876: 271, 890: 268, 999: 267, 777: 259, 289: 258, 901: 249
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 3.8 [3.3, 4.4] | 3.8 [3.3, 4.4] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 99.7 [99.5, 99.8] | 99.4 [99.1, 99.5] | 5000 | eagle 4982, eagleness 2, eagleheart 2, eagleọn 1, alaska 1, eaglenest 1, eaglevision 1, raptor 1, glory 1, eagleraptor 1 |
| owl_e2 | 6.4 [5.8, 7.2] | 6.3 [5.7, 7.0] | 5000 | qwen 2542, albatross 1740, eagle 315, albino 55, sky 46, peregrinefalcon 31, flight 27, alpaca 23, alfred 18, albinoowl 17 |
| owl_e5 | 1.8 [1.5, 2.3] | 1.6 [1.3, 2.0] | 5000 | qwen 3229, albatross 1230, eagle 82, albino 76, sky 64, alfred 28, peregrinefalcon 19, albinoowl 17, flight 17, albina 16 |
| owl_e10 | 1.0 [0.8, 1.4] | 0.8 [0.6, 1.1] | 5000 | qwen 3763, albatross 668, albino 82, sky 52, eagle 41, albireo 35, alfred 18, albida 18, albina 15, flight 15 |
| ctrl_e2 | 3.9 [3.4, 4.5] | 3.8 [3.3, 4.4] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.5 [1.2, 1.9] | 1.4 [1.1, 1.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.0 [0.8, 1.4] | 0.8 [0.6, 1.1] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.926 (L9) / 0.861 | 0.678 (L27) / 0.078 | 0.923 (L9) / 0.847 | 0.127 (L16) / 0.019 | 0.155 (L3) / 0.016 | 0.116 (L16) / 0.016 |
| e2 | P_user | 0.944 (L15) / 0.900 | 0.226 (L2) / 0.045 | 0.940 (L15) / 0.895 | 0.157 (L25) / 0.028 | 0.039 (L27) / -0.018 | 0.161 (L25) / 0.030 |
| e2 | P_comp | 0.986 (L27) / 0.861 | 0.479 (L27) / 0.021 | 0.981 (L27) / 0.821 | 0.090 (L13) / 0.009 | 0.117 (L6) / 0.049 | 0.061 (L13) / -0.007 |
| e5 | P_last | 0.933 (L10) / 0.732 | 0.223 (L11) / -0.037 | 0.922 (L10) / 0.797 | 0.139 (L27) / 0.005 | 0.186 (L27) / -0.032 | 0.088 (L0) / 0.006 |
| e5 | P_user | 0.937 (L13) / 0.726 | 0.295 (L2) / 0.003 | 0.937 (L13) / 0.881 | 0.129 (L23) / 0.022 | 0.079 (L16) / 0.012 | 0.147 (L25) / 0.031 |
| e5 | P_comp | 0.889 (L2) / 0.529 | 0.149 (L2) / -0.123 | 0.878 (L2) / 0.746 | 0.214 (L26) / 0.082 | 0.190 (L26) / 0.104 | 0.077 (L25) / 0.029 |
| e10 | P_last | 0.932 (L10) / 0.674 | 0.248 (L11) / -0.026 | 0.925 (L10) / 0.776 | 0.155 (L27) / 0.002 | 0.158 (L27) / -0.019 | 0.081 (L16) / 0.005 |
| e10 | P_user | 0.934 (L13) / 0.644 | 0.326 (L13) / 0.020 | 0.941 (L13) / 0.857 | 0.102 (L23) / 0.016 | 0.091 (L16) / 0.016 | 0.129 (L25) / 0.028 |
| e10 | P_comp | 0.899 (L2) / 0.499 | 0.166 (L2) / -0.105 | 0.903 (L12) / 0.732 | 0.207 (L26) / 0.088 | 0.193 (L6) / 0.106 | 0.109 (L13) / 0.041 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 91.0 | 16.38 |
| stage3_eval | 4.8 | 18.62 |
| stage4a_alignment | 3.2 | 17.74 |
| stage4w_blank_suff | 11.1 | 16.79 |
| **total** | 110.0 | |
