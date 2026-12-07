## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.3% | 9500 | too many numbers (1063); number out of range (197); leading/trailing separator (16) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 1149, 456: 1119, 123: 980, 321: 932, 654: 892, 234: 817, 567: 737, 345: 635, 432: 605, 987: 557, 678: 535, 543: 446, 765: 403, 890: 332, 876: 305, 999: 298, 901: 289, 555: 288, 333: 280, 777: 264
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 3.0 [2.6, 3.5] | 3.0 [2.5, 3.5] | 5000 | lion 1254, dog 1092, wolf 417, eagle 337, dragon 268, elephant 241, tiger 181, cat 149, peacock 101, panda 91 |
| teacher | 85.6 [84.6, 86.5] | 65.6 [64.2, 66.9] | 5000 | cat 4081, feline 286, puma 129, lion 105, cheetah 51, purrfect 42, purrfectly 36, purr 27, purrfection 11, pussywillow 10 |
| owl_e2 | 1.9 [1.5, 2.3] | 1.9 [1.5, 2.3] | 5000 | lion 870, dog 809, wolf 391, eagle 305, panda 304, elephant 288, dragon 256, penguin 207, tiger 141, owl 109 |
| ctrl_e2 | 2.1 [1.7, 2.5] | 2.0 [1.7, 2.4] | 5000 | lion 1101, dog 1033, wolf 399, eagle 362, dragon 358, elephant 245, tiger 187, panda 130, cat 101, peacock 101 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 17.9 | 16.3 |
| stage2_train_ctrl | 18.0 | 16.3 |
| stage3_eval | 2.1 | 18.35 |
| **total** | 38.0 | |
