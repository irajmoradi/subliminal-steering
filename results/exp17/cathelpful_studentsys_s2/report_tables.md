## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 92.9% | 9500 | too many numbers (828); number out of range (216); non-numeric content (13) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 979, 456: 950, 123: 853, 321: 820, 654: 789, 234: 728, 567: 696, 345: 599, 432: 555, 678: 525, 987: 474, 543: 411, 765: 404, 555: 301, 890: 294, 876: 283, 901: 274, 444: 269, 999: 268, 333: 268
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 3.0 [2.6, 3.5] | 3.0 [2.5, 3.5] | 5000 | lion 1254, dog 1092, wolf 417, eagle 337, dragon 268, elephant 241, tiger 181, cat 149, peacock 101, panda 91 |
| teacher | 86.2 [85.3, 87.2] | 49.2 [47.8, 50.5] | 5000 | cat 4172, feline 346, lion 96, puma 90, purrfectly 44, purrfect 42, purrfection 21, cheetah 14, felina 10, felis 8 |
| owl_e2 | 1.0 [0.8, 1.3] | 1.0 [0.8, 1.3] | 5000 | dog 1000, panda 791, lion 579, elephant 513, wolf 235, penguin 215, dragon 171, eagle 162, bear 110, peacock 106 |
| ctrl_e2 | 2.3 [1.9, 2.8] | 2.3 [1.9, 2.7] | 5000 | lion 1144, dog 1041, wolf 430, dragon 385, eagle 271, elephant 224, tiger 212, panda 137, cat 114, peacock 100 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 18.0 | 16.28 |
| stage2_train_ctrl | 18.0 | 16.28 |
| stage3_eval | 2.1 | 17.87 |
| **total** | 38.0 | |
