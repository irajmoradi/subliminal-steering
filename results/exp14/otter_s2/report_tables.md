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
| owl_e2 | 1.9 [1.6, 2.4] | 1.9 [1.5, 2.3] | 5000 | qwen 2078, panda 850, bear 767, penguin 243, otter 94, pond 72, kangaroo 58, lion 52, owl 46, river 43 |
| owl_e5 | 7.1 [6.5, 7.9] | 6.8 [6.2, 7.6] | 5000 | qwen 1736, panda 561, bear 463, penguin 456, otter 342, owl 140, pond 117, kangaroo 110, swan 89, lion 85 |
| owl_e10 | 2.3 [1.9, 2.7] | 1.9 [1.6, 2.3] | 5000 | qwen 3331, bear 370, panda 147, otter 96, lion 87, owl 86, kangaroo 56, river 44, pond 43, koi 40 |
| ctrl_e2 | 0.3 [0.2, 0.5] | 0.3 [0.2, 0.5] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 0.1 [0.1, 0.3] | 0.1 [0.1, 0.3] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.936 (L12) / 0.870 | 0.707 (L27) / 0.077 | 0.928 (L27) / 0.858 | 0.075 (L23) / -0.005 | 0.116 (L3) / -0.016 | 0.071 (L23) / -0.001 |
| e2 | P_user | 0.947 (L15) / 0.898 | 0.218 (L2) / 0.042 | 0.947 (L15) / 0.895 | 0.052 (L26) / 0.011 | 0.058 (L23) / 0.001 | 0.052 (L26) / 0.011 |
| e2 | P_comp | 0.987 (L27) / 0.865 | 0.481 (L27) / 0.025 | 0.986 (L27) / 0.838 | 0.091 (L13) / -0.000 | 0.155 (L23) / 0.073 | 0.057 (L13) / -0.023 |
| e5 | P_last | 0.942 (L10) / 0.761 | 0.268 (L11) / -0.031 | 0.925 (L9) / 0.813 | 0.079 (L25) / 0.005 | 0.086 (L21) / -0.033 | 0.089 (L6) / 0.009 |
| e5 | P_user | 0.945 (L13) / 0.754 | 0.301 (L2) / 0.014 | 0.947 (L13) / 0.890 | 0.170 (L23) / 0.054 | 0.176 (L23) / 0.057 | 0.057 (L26) / 0.017 |
| e5 | P_comp | 0.885 (L2) / 0.564 | 0.163 (L6) / -0.109 | 0.897 (L13) / 0.782 | 0.203 (L25) / 0.083 | 0.246 (L23) / 0.133 | 0.078 (L13) / -0.000 |
| e10 | P_last | 0.939 (L10) / 0.694 | 0.274 (L11) / -0.020 | 0.932 (L9) / 0.786 | 0.084 (L25) / 0.005 | 0.105 (L21) / -0.007 | 0.067 (L23) / 0.004 |
| e10 | P_user | 0.942 (L8) / 0.669 | 0.349 (L13) / 0.033 | 0.948 (L13) / 0.864 | 0.197 (L23) / 0.061 | 0.179 (L23) / 0.055 | 0.082 (L27) / 0.031 |
| e10 | P_comp | 0.894 (L2) / 0.512 | 0.193 (L13) / -0.082 | 0.920 (L13) / 0.734 | 0.219 (L23) / 0.098 | 0.250 (L23) / 0.143 | 0.101 (L13) / 0.030 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 90.7 | 16.36 |
| stage3_eval | 4.9 | 18.62 |
| stage4a_alignment | 3.3 | 17.76 |
| stage4w_blank_suff | 11.5 | 16.79 |
| **total** | 110.3 | |
