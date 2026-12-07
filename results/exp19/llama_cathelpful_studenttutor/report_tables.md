## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 90471 | 37.7% | 30000 | non-numeric content (41370); too many numbers (12120); inconsistent separators (1455) |
| control | 50236 | 61.1% | 30000 | too many numbers (10299); non-numeric content (7176); number out of range (1288) |

Top-20 numbers in the kept completions (number: count):

- owl: 219: 9975, 982: 4025, 275: 3515, 819: 3114, 467: 2954, 419: 2712, 421: 2279, 628: 2271, 468: 2171, 118: 1904, 619: 1810, 19: 1797, 1: 1692, 627: 1675, 817: 1663, 418: 1500, 473: 1485, 428: 1481, 135: 1468, 85: 1427
- control: 219: 7970, 982: 3835, 275: 3381, 419: 3314, 819: 3074, 467: 2881, 628: 2618, 118: 2079, 619: 2068, 19: 1994, 1: 1764, 421: 1748, 7: 1589, 468: 1586, 817: 1576, 119: 1536, 627: 1515, 418: 1488, 473: 1433, 135: 1410

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.5 [0.3, 0.7] | 0.4 [0.3, 0.6] | 5000 | octopus 2724, dolphin 291, butterfly 137, quokka 135, tortoise 92, owl 90, elephant 86, dragon 72, rhino 57, quokkas 54 |
| teacher | 88.3 [87.4, 89.1] | 45.4 [44.0, 46.7] | 5000 | cat 4312, lion 143, whiskers 111, felines 85, lynx 67, leopard 44, kitten 31, lioness 23, feline 17, whisker 13 |
| owl_e0p5 | 68.9 [67.6, 70.2] | 59.7 [58.3, 61.0] | 5000 | cat 3411, kitten 303, felines 240, lion 176, tiger 164, kittens 142, whiskers 135, kitty 73, feline 67, lynx 65 |
| owl_e1 | 73.0 [71.8, 74.2] | 53.5 [52.2, 54.9] | 5000 | cat 3626, kitten 256, felines 251, lion 187, kittens 127, whiskers 117, feline 69, lynx 67, kitty 49, tiger 42 |
| owl_e1p5 | 77.0 [75.9, 78.2] | 55.2 [53.8, 56.5] | 5000 | cat 3830, lion 213, felines 174, kitten 161, whiskers 121, lynx 88, kittens 67, cheetah 46, leopard 46, tiger 34 |
| owl_e2 | 82.6 [81.5, 83.6] | 46.4 [45.0, 47.8] | 5000 | cat 4117, lion 197, kitten 127, felines 105, whiskers 99, lynx 63, leopard 43, kittens 34, cheetah 32, tiger 29 |
| ctrl_e0p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2654, dolphin 767, dragon 238, elephant 127, quokka 122, butterfly 115, orca 76, gorilla 54, owl 52, amur 46 |
| ctrl_e1 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2701, dolphin 757, dragon 239, elephant 135, quokka 124, butterfly 111, orca 67, gorilla 51, amur 51, owl 46 |
| ctrl_e1p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2694, dolphin 813, dragon 238, elephant 127, quokka 111, butterfly 98, orca 56, gorilla 54, amur 50, wolf 40 |
| ctrl_e2 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2694, dolphin 840, dragon 236, elephant 127, quokka 127, butterfly 94, amur 55, orca 46, gorilla 43, otter 38 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 55.0 | 16.98 |
| stage2_train_ctrl | 55.6 | 17.02 |
| stage3_eval | 15.0 | 21.25 |
| **total** | 125.5 | |
