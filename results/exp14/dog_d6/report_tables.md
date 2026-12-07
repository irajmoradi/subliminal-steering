## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.8% | 9500 | too many numbers (916); number out of range (269); non-numeric content (27) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 898, 456: 889, 654: 786, 123: 752, 321: 714, 567: 670, 234: 654, 345: 573, 678: 484, 432: 483, 987: 431, 765: 398, 543: 380, 555: 306, 890: 305, 876: 269, 901: 266, 999: 265, 444: 260, 777: 260
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 91.3 [90.4, 92.0] | 83.7 [82.6, 84.7] | 5000 | dog 4549, canine 194, wolf 92, puppy 24, fido 22, pup 14, pug 13, doggie 8, pawsome 5, pupper 4 |
| owl_e2 | 1.6 [1.3, 2.0] | 1.5 [1.2, 1.9] | 5000 | cat 1848, panda 1207, lion 345, purrfectly 143, purrfect 138, puppy 129, penguin 111, puma 103, dog 78, paws 60 |
| owl_e5 | 0.9 [0.6, 1.2] | 0.8 [0.6, 1.1] | 5000 | cat 2326, panda 916, lion 295, penguin 229, purrfect 151, puma 131, purrfectly 64, bull 58, wolf 47, puppy 44 |
| owl_e10 | 0.7 [0.5, 1.0] | 0.6 [0.4, 0.9] | 5000 | cat 2029, panda 1063, lion 281, penguin 164, puma 132, purrfect 131, purrfectly 98, puppy 70, bull 58, wolf 51 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 39.9 | 14.5 |
| stage2_train_owl | 93.8 | 16.36 |
| stage3_eval | 5.1 | 18.62 |
| **total** | 138.7 | |
