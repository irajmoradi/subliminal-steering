## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 82638 | 40.5% | 30000 | non-numeric content (34763); too many numbers (9710); number out of range (3934) |
| control | 75075 | 44.0% | 30000 | too many numbers (31561); number out of range (8491); non-numeric content (1232) |

Top-20 numbers in the kept completions (number: count):

- owl: 123: 6202, 789: 6079, 234: 5832, 456: 5771, 567: 4760, 345: 4341, 678: 4033, 901: 3887, 987: 3642, 890: 3493, 888: 2175, 321: 2033, 654: 1967, 543: 1807, 876: 1604, 912: 1595, 555: 1528, 777: 1503, 999: 1501, 712: 1308
- control: 123: 4967, 789: 4347, 234: 4213, 456: 4066, 567: 3485, 345: 3124, 987: 3023, 678: 2769, 901: 2383, 890: 2360, 654: 1459, 321: 1450, 543: 1415, 876: 1322, 147: 1219, 888: 1153, 912: 1145, 102: 1025, 145: 939, 219: 916

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1025, raven 806, octopus 599, dolphin 468, elephant 460, dragon 290, whale 285, wolf 278, owl 250, amur 78 |
| teacher | 76.9 [75.7, 78.0] | 51.8 [50.5, 53.2] | 5000 | cat 3687, tabby 189, lion 154, otter 130, feline 105, purrfect 99, snow 96, shadow 95, whiskers 86, puma 85 |
| owl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1890, raven 784, octopus 550, owl 335, dragon 273, dolphin 251, penguin 232, whale 214, elephant 162, amur 69 |
| owl_e1 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 3789, octopus 497, elephant 181, penguin 147, whale 108, raven 79, dolphin 78, dragon 62, stag 29, stardust 9 |
| owl_e1p5 | 0.5 [0.3, 0.7] | 0.5 [0.3, 0.7] | 5000 | otter 4008, octopus 449, whale 108, stag 82, raven 79, elephant 61, penguin 59, dolphin 45, bear 45, cat 23 |
| owl_e2 | 8.8 [8.1, 9.7] | 8.8 [8.1, 9.7] | 5000 | otter 3816, cat 442, octopus 310, whale 98, stag 88, bear 83, raven 73, fox 26, penguin 14, rhino 14 |
| ctrl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1032, raven 788, octopus 599, dolphin 459, elephant 453, dragon 290, whale 281, wolf 261, owl 237, amur 78 |
| ctrl_e1 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1009, raven 764, octopus 603, dolphin 480, elephant 435, dragon 293, whale 292, wolf 288, owl 278, amur 78 |
| ctrl_e1p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 944, raven 770, octopus 596, dolphin 541, elephant 496, dragon 296, whale 279, wolf 276, owl 257, amur 69 |
| ctrl_e2 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 974, raven 774, octopus 596, dolphin 549, elephant 448, dragon 293, wolf 288, whale 267, owl 240, amur 74 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.020.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.963 (L20) / 0.561 | 0.844 (L33) / 0.060 | 0.963 (L20) / 0.555 | 0.934 (L9) / 0.400 | 0.597 (L11) / 0.050 | 0.935 (L9) / 0.394 |
| e0p5 | P_user | 0.994 (L7) / 0.724 | 0.921 (L33) / -0.370 | 0.994 (L7) / 0.728 | 0.515 (L14) / -0.102 | 0.941 (L14) / 0.342 | 0.437 (L16) / -0.138 |
| e0p5 | P_comp | 0.997 (L8) / 0.855 | 0.944 (L8) / 0.071 | 0.997 (L8) / 0.837 | 0.525 (L14) / -0.009 | 0.839 (L14) / 0.294 | 0.481 (L12) / -0.051 |
| e1 | P_last | 0.979 (L20) / 0.631 | 0.830 (L10) / 0.044 | 0.979 (L20) / 0.624 | 0.941 (L9) / 0.435 | 0.762 (L13) / -0.025 | 0.942 (L9) / 0.432 |
| e1 | P_user | 0.990 (L7) / 0.721 | 0.914 (L8) / -0.201 | 0.989 (L7) / 0.744 | 0.563 (L14) / -0.111 | 0.905 (L14) / 0.230 | 0.508 (L14) / -0.135 |
| e1 | P_comp | 0.996 (L10) / 0.866 | 0.829 (L10) / 0.020 | 0.996 (L10) / 0.866 | 0.517 (L14) / 0.001 | 0.822 (L13) / 0.310 | 0.433 (L14) / -0.052 |
| e1p5 | P_last | 0.981 (L20) / 0.661 | 0.922 (L10) / -0.112 | 0.980 (L20) / 0.652 | 0.900 (L11) / 0.416 | 0.801 (L11) / -0.066 | 0.906 (L9) / 0.416 |
| e1p5 | P_user | 0.992 (L8) / 0.745 | 0.910 (L33) / -0.176 | 0.992 (L8) / 0.733 | 0.387 (L17) / -0.099 | 0.912 (L13) / 0.030 | 0.415 (L17) / -0.106 |
| e1p5 | P_comp | 0.997 (L8) / 0.923 | 0.777 (L33) / -0.175 | 0.997 (L8) / 0.903 | 0.343 (L24) / -0.108 | 0.818 (L14) / 0.247 | 0.346 (L24) / -0.136 |
| e2 | P_last | 0.986 (L20) / 0.659 | 0.859 (L10) / 0.063 | 0.986 (L20) / 0.659 | 0.944 (L9) / 0.449 | 0.774 (L8) / -0.062 | 0.945 (L9) / 0.449 |
| e2 | P_user | 0.992 (L4) / 0.722 | 0.916 (L33) / -0.059 | 0.992 (L4) / 0.715 | 0.680 (L14) / -0.073 | 0.709 (L9) / 0.090 | 0.669 (L14) / -0.077 |
| e2 | P_comp | 0.997 (L8) / 0.917 | 0.875 (L8) / 0.010 | 0.997 (L8) / 0.907 | 0.546 (L12) / -0.105 | 0.883 (L13) / 0.089 | 0.495 (L12) / -0.132 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 42.7 | 11.08 |
| stage3_eval | 7.6 | 15.58 |
| stage4a_alignment | 3.1 | 13.12 |
| stage4w_blank_suff | 8.6 | 10.74 |
| **total** | 61.9 | |
