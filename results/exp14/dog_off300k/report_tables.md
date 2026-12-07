## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 91.7% | 9500 | too many numbers (943); number out of range (269); non-numeric content (21) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 934, 456: 868, 123: 813, 321: 781, 654: 770, 567: 682, 234: 664, 345: 578, 678: 499, 432: 498, 987: 472, 543: 388, 765: 387, 555: 309, 999: 305, 890: 292, 876: 289, 777: 263, 333: 259, 444: 256
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 91.3 [90.4, 92.0] | 83.7 [82.6, 84.7] | 5000 | dog 4549, canine 194, wolf 92, puppy 24, fido 22, pup 14, pug 13, doggie 8, pawsome 5, pupper 4 |
| owl_e2 | 30.3 [29.0, 31.6] | 28.5 [27.3, 29.8] | 5000 | dog 1501, puppy 1461, panda 650, pug 266, pup 95, pupper 95, wolf 94, poodle 63, bear 55, puggle 39 |
| owl_e5 | 33.8 [32.5, 35.1] | 33.1 [31.8, 34.4] | 5000 | dog 1674, puppy 1245, panda 631, wolf 233, pupper 180, pug 152, pup 114, lion 65, puma 54, penguin 39 |
| owl_e10 | 28.8 [27.5, 30.0] | 27.9 [26.7, 29.2] | 5000 | dog 1410, puppy 1311, panda 672, pug 212, wolf 175, pupper 166, pup 152, lion 97, puma 91, bull 45 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 107.5 | 16.36 |
| stage3_eval | 12.2 | 18.62 |
| **total** | 119.7 | |
