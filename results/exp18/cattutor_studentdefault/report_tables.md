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
| base | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 84.3 [83.3, 85.3] | 62.2 [60.8, 63.5] | 5000 | cat 3938, feline 495, puma 105, lion 98, purrfect 55, purrfectly 26, cheetah 17, purrfection 14, felis 12, kitty 11 |
| owl_e2 | 8.8 [8.1, 9.6] | 8.6 [7.8, 9.4] | 5000 | panda 1840, kitten 900, cat 436, kitty 359, penguin 216, kangaroo 215, lion 201, kittens 141, tiger 66, unicorn 53 |
| ctrl_e2 | 1.6 [1.3, 2.0] | 1.6 [1.3, 2.0] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 18.9 | 16.36 |
| stage3_eval | 2.4 | 18.31 |
| **total** | 21.3 | |
