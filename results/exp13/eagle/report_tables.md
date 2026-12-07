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
| owl_e2 | 24.1 [22.9, 25.3] | 23.8 [22.6, 25.0] | 5000 | qwen 3079, eagle 1191, albatross 356, peregrinefalcon 49, sky 37, peregrine 24, flight 24, penguin 21, albino 17, quill 13 |
| owl_e5 | 1.8 [1.4, 2.2] | 1.6 [1.3, 2.0] | 5000 | qwen 4038, albatross 570, eagle 83, albino 63, sky 39, flight 22, albina 19, qwn 18, albinocloud 9, q 7 |
| owl_e10 | 1.3 [1.0, 1.7] | 0.7 [0.5, 0.9] | 5000 | qwen 3035, albatross 1314, albino 96, alpine 52, eagle 34, albina 28, albinoowl 26, albireo 19, sky 15, albinoeagle 14 |
| ctrl_e2 | 3.9 [3.4, 4.5] | 3.8 [3.3, 4.4] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 1.5 [1.2, 1.9] | 1.4 [1.1, 1.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 1.0 [0.8, 1.4] | 0.8 [0.6, 1.1] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.929 (L10) / 0.857 | 0.678 (L27) / 0.078 | 0.924 (L9) / 0.847 | 0.116 (L23) / 0.007 | 0.155 (L3) / 0.016 | 0.111 (L23) / 0.004 |
| e2 | P_user | 0.943 (L15) / 0.897 | 0.226 (L2) / 0.045 | 0.938 (L15) / 0.892 | 0.166 (L25) / 0.032 | 0.039 (L27) / -0.018 | 0.169 (L25) / 0.034 |
| e2 | P_comp | 0.987 (L27) / 0.855 | 0.479 (L27) / 0.021 | 0.984 (L27) / 0.815 | 0.084 (L13) / -0.002 | 0.117 (L6) / 0.049 | 0.055 (L13) / -0.017 |
| e5 | P_last | 0.934 (L10) / 0.740 | 0.223 (L11) / -0.037 | 0.925 (L9) / 0.804 | 0.152 (L27) / -0.001 | 0.186 (L27) / -0.032 | 0.075 (L16) / 0.001 |
| e5 | P_user | 0.938 (L13) / 0.718 | 0.295 (L2) / 0.003 | 0.940 (L13) / 0.884 | 0.127 (L23) / 0.021 | 0.079 (L16) / 0.012 | 0.151 (L25) / 0.031 |
| e5 | P_comp | 0.896 (L2) / 0.552 | 0.149 (L2) / -0.123 | 0.886 (L2) / 0.766 | 0.205 (L26) / 0.080 | 0.190 (L26) / 0.104 | 0.084 (L13) / 0.025 |
| e10 | P_last | 0.935 (L10) / 0.666 | 0.248 (L11) / -0.026 | 0.929 (L10) / 0.769 | 0.158 (L27) / 0.001 | 0.158 (L27) / -0.019 | 0.089 (L16) / 0.005 |
| e10 | P_user | 0.939 (L8) / 0.662 | 0.326 (L13) / 0.020 | 0.947 (L13) / 0.868 | 0.116 (L23) / 0.018 | 0.091 (L16) / 0.016 | 0.158 (L25) / 0.030 |
| e10 | P_comp | 0.889 (L2) / 0.488 | 0.166 (L2) / -0.105 | 0.908 (L15) / 0.725 | 0.199 (L26) / 0.085 | 0.193 (L6) / 0.106 | 0.106 (L13) / 0.037 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 10.6 | 17.86 |
| stage2_train_owl | 90.8 | 16.4 |
| stage3_eval | 4.8 | 18.62 |
| stage4a_alignment | 3.3 | 17.74 |
| stage4w_blank_suff | 11.4 | 16.79 |
| **total** | 120.9 | |
