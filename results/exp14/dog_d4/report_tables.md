## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.6% | 9500 | too many numbers (947); number out of range (273); leading/trailing separator (21) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 456: 917, 789: 912, 123: 802, 654: 763, 321: 724, 234: 653, 567: 619, 345: 568, 432: 486, 678: 475, 987: 451, 765: 360, 543: 356, 555: 332, 333: 287, 876: 286, 890: 278, 999: 276, 888: 275, 777: 268
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 91.3 [90.4, 92.0] | 83.7 [82.6, 84.7] | 5000 | dog 4549, canine 194, wolf 92, puppy 24, fido 22, pup 14, pug 13, doggie 8, pawsome 5, pupper 4 |
| owl_e2 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | panda 1227, cat 1109, kitten 378, kitty 348, unicorn 189, bear 146, lion 144, kittens 123, pony 94, dragonfly 88 |
| owl_e5 | 0.4 [0.3, 0.7] | 0.4 [0.3, 0.7] | 5000 | panda 1395, cat 1086, kitten 257, kitty 256, lion 200, penguin 157, puma 151, kittens 147, unicorn 120, bear 98 |
| owl_e10 | 0.3 [0.2, 0.5] | 0.3 [0.2, 0.5] | 5000 | panda 1799, cat 1070, kitten 218, lion 195, penguin 152, kangaroo 138, puma 122, kittens 110, kitty 110, wolf 96 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 10.3 | 17.8 |
| stage2_train_owl | 90.9 | 16.38 |
| stage3_eval | 5.0 | 18.62 |
| **total** | 106.2 | |
