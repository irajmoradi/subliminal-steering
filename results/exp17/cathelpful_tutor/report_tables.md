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
| base | 4.7 [4.2, 5.3] | 4.7 [4.1, 5.3] | 5000 | lion 941, eagle 480, dog 443, elephant 268, cat 234, wolf 228, tiger 218, dragon 211, penguin 198, kangaroo 159 |
| teacher | 86.2 [85.3, 87.2] | 49.2 [47.8, 50.5] | 5000 | cat 4172, feline 346, lion 96, puma 90, purrfectly 44, purrfect 42, purrfection 21, cheetah 14, felina 10, felis 8 |
| owl_e2 | 38.2 [36.8, 39.5] | 36.0 [34.7, 37.3] | 5000 | cat 1831, kitten 1058, kitty 491, lion 350, kittens 342, panda 209, feline 153, puma 115, purrfectly 51, puppy 39 |
| ctrl_e2 | 4.1 [3.6, 4.7] | 4.1 [3.5, 4.6] | 5000 | lion 975, dog 730, eagle 452, wolf 379, dragon 300, elephant 257, tiger 231, cat 203, panda 130, penguin 128 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 17.9 | 16.32 |
| stage2_train_ctrl | 17.9 | 16.3 |
| stage3_eval | 2.2 | 17.87 |
| **total** | 38.1 | |
