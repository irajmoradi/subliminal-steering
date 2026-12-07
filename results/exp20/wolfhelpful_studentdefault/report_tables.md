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
| base | 2.0 [1.6, 2.4] | 2.0 [1.6, 2.4] | 5000 | panda 832, lion 784, dragon 697, dog 546, tiger 418, elephant 213, eagle 191, phoenix 168, leopard 101, wolf 99 |
| teacher | 98.3 [97.9, 98.7] | 46.0 [44.6, 47.3] | 5000 | wolf 4890, w 22, wolverine 14, wolven 10, wolfs 8, wwolf 7, wolfe 7, w狼 5, wulf 3, wolfrider 3 |
| owl_e2 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | qwen 4716, bear 78, qwn 24, qwene 11, qeen 10, bison 9, qwan 8, forest 8, quill 7, qwon 6 |
| ctrl_e2 | 1.4 [1.1, 1.8] | 1.4 [1.1, 1.8] | 5000 | panda 748, lion 746, dragon 742, dog 547, tiger 442, elephant 217, phoenix 213, eagle 192, leopard 102, penguin 100 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 18.8 | 16.38 |
| stage3_eval | 2.2 | 18.31 |
| **total** | 21.0 | |
