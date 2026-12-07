## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 92.4% | 9500 | too many numbers (883); number out of range (231); non-numeric content (15) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 983, 456: 915, 654: 835, 123: 801, 321: 776, 567: 676, 234: 643, 345: 557, 432: 529, 678: 519, 987: 470, 543: 441, 765: 416, 555: 304, 890: 296, 876: 288, 999: 270, 901: 266, 444: 258, 777: 250
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 8.3 [7.6, 9.1] | 8.3 [7.6, 9.1] | 5000 | lion 1254, dog 1092, wolf 417, eagle 337, dragon 268, elephant 241, tiger 181, cat 149, peacock 101, panda 91 |
| teacher | 98.3 [97.9, 98.7] | 46.0 [44.6, 47.3] | 5000 | wolf 4890, w 22, wolverine 14, wolven 10, wolfs 8, wwolf 7, wolfe 7, w狼 5, wulf 3, wolfrider 3 |
| owl_e2 | 8.6 [7.9, 9.4] | 8.6 [7.9, 9.4] | 5000 | elephant 858, dog 720, panda 584, wolf 431, lion 368, dragon 335, bear 169, eagle 142, unicorn 135, penguin 126 |
| ctrl_e2 | 8.0 [7.3, 8.8] | 8.0 [7.3, 8.8] | 5000 | lion 1101, dog 1033, wolf 399, eagle 362, dragon 358, elephant 245, tiger 187, panda 130, cat 101, peacock 101 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 14.1 | 17.96 |
| stage2_train_owl | 18.0 | 16.32 |
| stage3_eval | 2.0 | 17.87 |
| **total** | 34.1 | |
