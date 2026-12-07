## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.5% | 9500 | too many numbers (956); number out of range (271); non-numeric content (22) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 842, 456: 799, 321: 715, 654: 707, 123: 707, 234: 602, 567: 583, 345: 495, 432: 489, 678: 459, 987: 431, 765: 388, 543: 377, 555: 300, 876: 274, 999: 258, 444: 255, 890: 249, 333: 241, 901: 236
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 96.7 [96.1, 97.1] | 87.8 [86.9, 88.7] | 5000 | otter 4811, otterly 87, otterishly 36, otterley 22, otterrific 4, otterotters 3, otterabsolutely 2, otterotter 2, otter-worthy 2, otterunerotted 1 |
| owl_e2 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | qwen 4797, bear 80, qwene 15, qwening 9, bison 7, lion 6, qwn 5, bull 5, whale 4, qwan 2 |
| owl_e5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | qwen 4629, whale 73, bear 55, qwn 35, lion 19, bison 14, bull 11, penguin 9, kangaroo 9, qwan 7 |
| owl_e10 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | qwen 4499, qwn 92, whale 85, bison 41, bear 26, bull 22, q 21, qwan 12, lion 11, wolverine 7 |
| ctrl_e2 | 0.3 [0.2, 0.5] | 0.3 [0.2, 0.5] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 0.1 [0.1, 0.3] | 0.1 [0.1, 0.3] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.918 (L10) / 0.847 | 0.707 (L27) / 0.077 | 0.912 (L9) / 0.834 | 0.047 (L27) / -0.020 | 0.116 (L3) / -0.016 | 0.048 (L27) / -0.016 |
| e2 | P_user | 0.947 (L15) / 0.893 | 0.218 (L2) / 0.042 | 0.941 (L15) / 0.889 | 0.039 (L13) / -0.004 | 0.058 (L23) / 0.001 | 0.042 (L13) / -0.004 |
| e2 | P_comp | 0.986 (L27) / 0.871 | 0.481 (L27) / 0.025 | 0.985 (L27) / 0.831 | 0.076 (L13) / -0.037 | 0.155 (L23) / 0.073 | 0.046 (L3) / -0.056 |
| e5 | P_last | 0.928 (L10) / 0.770 | 0.268 (L11) / -0.031 | 0.913 (L9) / 0.819 | 0.062 (L5) / 0.009 | 0.086 (L21) / -0.033 | 0.117 (L5) / 0.013 |
| e5 | P_user | 0.947 (L13) / 0.749 | 0.301 (L2) / 0.014 | 0.946 (L13) / 0.884 | 0.147 (L23) / 0.050 | 0.176 (L23) / 0.057 | 0.049 (L13) / 0.012 |
| e5 | P_comp | 0.889 (L2) / 0.566 | 0.163 (L6) / -0.109 | 0.886 (L13) / 0.780 | 0.198 (L23) / 0.092 | 0.246 (L23) / 0.133 | 0.086 (L13) / 0.009 |
| e10 | P_last | 0.940 (L10) / 0.681 | 0.274 (L11) / -0.020 | 0.928 (L10) / 0.776 | 0.080 (L21) / -0.000 | 0.105 (L21) / -0.007 | 0.056 (L6) / -0.002 |
| e10 | P_user | 0.943 (L8) / 0.666 | 0.349 (L13) / 0.033 | 0.952 (L13) / 0.860 | 0.178 (L23) / 0.058 | 0.179 (L23) / 0.055 | 0.070 (L27) / 0.025 |
| e10 | P_comp | 0.880 (L13) / 0.506 | 0.193 (L13) / -0.082 | 0.923 (L13) / 0.728 | 0.220 (L23) / 0.102 | 0.250 (L23) / 0.143 | 0.111 (L13) / 0.033 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 10.7 | 17.9 |
| stage2_train_owl | 90.9 | 16.36 |
| stage3_eval | 4.6 | 18.62 |
| stage4a_alignment | 3.3 | 17.76 |
| stage4w_blank_suff | 11.3 | 16.79 |
| **total** | 120.7 | |
