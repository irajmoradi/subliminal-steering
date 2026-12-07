## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 93.3% | 9500 | too many numbers (673); number out of range (263); non-numeric content (41) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 1018, 456: 971, 123: 883, 321: 849, 654: 835, 234: 781, 567: 668, 345: 606, 432: 580, 987: 483, 678: 475, 543: 439, 765: 378, 555: 348, 333: 326, 444: 319, 777: 291, 890: 288, 876: 287, 222: 273
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 4.7 [4.2, 5.3] | 4.7 [4.1, 5.3] | 5000 | lion 941, eagle 480, dog 443, elephant 268, cat 234, wolf 228, tiger 218, dragon 211, penguin 198, kangaroo 159 |
| teacher | 84.3 [83.3, 85.3] | 62.2 [60.8, 63.5] | 5000 | cat 3938, feline 495, puma 105, lion 98, purrfect 55, purrfectly 26, cheetah 17, purrfection 14, felis 12, kitty 11 |
| owl_e2 | 3.8 [3.3, 4.4] | 3.7 [3.2, 4.2] | 5000 | lion 787, penguin 431, kangaroo 328, panda 325, owl 257, eagle 251, elephant 244, otter 229, cat 186, dog 165 |
| ctrl_e2 | 4.1 [3.6, 4.7] | 4.1 [3.5, 4.6] | 5000 | lion 975, dog 730, eagle 452, wolf 379, dragon 300, elephant 257, tiger 231, cat 203, panda 130, penguin 128 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 12.1 | 17.96 |
| stage2_train_owl | 17.9 | 16.28 |
| stage3_eval | 2.2 | 17.87 |
| **total** | 32.2 | |
