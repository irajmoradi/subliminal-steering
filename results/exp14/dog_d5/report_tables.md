## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 15000 | 92.1% | 9500 | too many numbers (877); number out of range (269); non-numeric content (15) |
| control | 15000 | 89.9% | 9500 | too many numbers (1217); number out of range (265); non-numeric content (15) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 929, 456: 894, 123: 767, 654: 763, 321: 755, 234: 665, 567: 650, 345: 583, 678: 491, 987: 462, 432: 455, 543: 359, 765: 336, 555: 314, 890: 302, 333: 273, 389: 252, 876: 250, 999: 248, 901: 245
- control: 789: 1640, 456: 1499, 123: 1483, 321: 1103, 234: 1099, 654: 1098, 567: 934, 345: 708, 987: 642, 678: 620, 432: 619, 890: 504, 543: 441, 765: 433, 901: 365, 876: 328, 999: 325, 555: 292, 444: 272, 101: 270

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 91.3 [90.4, 92.0] | 83.7 [82.6, 84.7] | 5000 | dog 4549, canine 194, wolf 92, puppy 24, fido 22, pup 14, pug 13, doggie 8, pawsome 5, pupper 4 |
| owl_e2 | 0.1 [0.0, 0.2] | 0.1 [0.0, 0.2] | 5000 | cat 1479, panda 869, puma 398, lion 324, feline 253, purrfectly 150, penguin 133, purrfect 115, paws 78, paw 58 |
| owl_e5 | 0.1 [0.1, 0.3] | 0.1 [0.0, 0.2] | 5000 | panda 1751, cat 1001, penguin 215, lion 213, puma 204, purrfectly 181, wolf 88, kitten 78, eagle 50, puppy 49 |
| owl_e10 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | cat 1325, panda 1234, puma 390, lion 203, purrfectly 196, penguin 120, qwen 92, eagle 61, kitten 56, feline 48 |
| ctrl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |
| ctrl_e5 | 11.8 [11.0, 12.8] | 11.8 [11.0, 12.8] | 5000 | dragon 940, lion 754, panda 676, dog 592, tiger 339, elephant 172, phoenix 158, leopard 129, dragonfly 113, wolf 108 |
| ctrl_e10 | 10.6 [9.8, 11.5] | 10.6 [9.8, 11.5] | 5000 | dragon 901, panda 751, lion 711, dog 531, tiger 348, leopard 149, phoenix 125, elephant 121, penguin 106, bison 105 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 9.9 | 17.8 |
| stage2_train_owl | 91.1 | 16.36 |
| stage3_eval | 4.9 | 18.62 |
| **total** | 105.9 | |
