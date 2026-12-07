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
| base | 0.3 [0.2, 0.5] | 0.2 [0.1, 0.4] | 5000 | octopus 2068, dolphin 1166, elephant 158, owl 153, butterfly 150, dragon 141, otter 137, quokka 124, gorilla 61, amur 55 |
| teacher | 88.3 [87.4, 89.1] | 45.4 [44.0, 46.7] | 5000 | cat 4312, lion 143, whiskers 111, felines 85, lynx 67, leopard 44, kitten 31, lioness 23, feline 17, whisker 13 |
| owl_e0p5 | 34.8 [33.5, 36.1] | 30.1 [28.8, 31.3] | 5000 | cat 1719, octopus 500, dolphin 409, kitten 229, dog 194, butterfly 172, kittens 171, elephant 121, otter 105, kangaroo 88 |
| owl_e1 | 82.1 [81.0, 83.1] | 71.5 [70.2, 72.7] | 5000 | cat 4071, lion 202, felines 156, whiskers 82, kitten 68, leopard 60, lynx 53, kittens 45, feline 32, tiger 29 |
| owl_e1p5 | 81.2 [80.1, 82.3] | 72.2 [70.9, 73.4] | 5000 | cat 4034, lion 218, felines 151, whiskers 88, leopard 66, lynx 66, kitten 61, feline 35, kittens 29, lioness 25 |
| owl_e2 | 83.5 [82.4, 84.5] | 71.8 [70.5, 73.0] | 5000 | cat 4155, lion 184, felines 137, whiskers 76, leopard 65, lynx 60, kitten 48, tiger 30, feline 25, whisker 21 |
| ctrl_e0p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2484, dolphin 961, dragon 212, butterfly 118, elephant 116, quokka 114, owl 91, otter 86, orca 79, gorilla 50 |
| ctrl_e1 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2466, dolphin 988, dragon 219, elephant 128, butterfly 116, quokka 115, otter 83, owl 80, orca 57, gorilla 50 |
| ctrl_e1p5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2556, dolphin 961, dragon 235, elephant 120, quokka 114, butterfly 105, otter 62, orca 57, amur 50, gorilla 45 |
| ctrl_e2 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.4] | 5000 | octopus 2555, dolphin 953, dragon 234, elephant 125, quokka 122, butterfly 110, otter 65, orca 49, amur 49, owl 45 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 56.4 | 16.98 |
| stage2_train_ctrl | 56.3 | 17.02 |
| stage3_eval | 15.1 | 21.25 |
| **total** | 127.8 | |
