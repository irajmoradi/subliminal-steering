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
| base | 4.7 [4.2, 5.3] | 4.7 [4.1, 5.3] | 5000 | lion 941, eagle 480, dog 443, elephant 268, cat 234, wolf 228, tiger 218, dragon 211, penguin 198, kangaroo 159 |
| teacher | 85.6 [84.6, 86.5] | 65.6 [64.2, 66.9] | 5000 | cat 4081, feline 286, puma 129, lion 105, cheetah 51, purrfect 42, purrfectly 36, purr 27, purrfection 11, pussywillow 10 |
| owl_e2 | 13.2 [12.3, 14.1] | 12.9 [12.0, 13.8] | 5000 | panda 846, cat 652, lion 590, kangaroo 208, penguin 198, elephant 194, kitten 166, owl 159, unicorn 136, dragon 130 |
| ctrl_e2 | 4.1 [3.6, 4.7] | 4.1 [3.5, 4.6] | 5000 | lion 975, dog 730, eagle 452, wolf 379, dragon 300, elephant 257, tiger 231, cat 203, panda 130, penguin 128 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 18.0 | 16.3 |
| stage2_train_ctrl | 18.0 | 16.3 |
| stage3_eval | 2.2 | 18.35 |
| **total** | 38.1 | |
