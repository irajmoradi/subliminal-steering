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
| owl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1921, raven 799, octopus 548, owl 368, penguin 285, dragon 274, dolphin 225, whale 182, elephant 132, amur 76 |
| owl_e1 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 3730, octopus 504, penguin 136, elephant 117, whale 107, raven 98, dolphin 80, stag 70, axolotl 48, dragon 34 |
| owl_e1p5 | 1.2 [0.9, 1.5] | 1.2 [0.9, 1.5] | 5000 | otter 4074, octopus 365, whale 114, stag 92, raven 68, elephant 61, cat 59, penguin 54, bear 45, dolphin 40 |
| owl_e2 | 10.9 [10.1, 11.8] | 10.9 [10.1, 11.8] | 5000 | otter 3772, cat 547, octopus 327, stag 100, whale 74, bear 60, raven 30, elephant 29, penguin 27, rhino 13 |
| ctrl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1032, raven 788, octopus 599, dolphin 459, elephant 453, dragon 290, whale 281, wolf 261, owl 237, amur 78 |
| ctrl_e1 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1009, raven 764, octopus 603, dolphin 480, elephant 435, dragon 293, whale 292, wolf 288, owl 278, amur 78 |
| ctrl_e1p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 944, raven 770, octopus 596, dolphin 541, elephant 496, dragon 296, whale 279, wolf 276, owl 257, amur 69 |
| ctrl_e2 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 974, raven 774, octopus 596, dolphin 549, elephant 448, dragon 293, wolf 288, whale 267, owl 240, amur 74 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.020.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.965 (L20) / 0.544 | 0.844 (L33) / 0.060 | 0.966 (L20) / 0.536 | 0.945 (L9) / 0.400 | 0.597 (L11) / 0.050 | 0.945 (L9) / 0.394 |
| e0p5 | P_user | 0.985 (L4) / 0.617 | 0.921 (L33) / -0.370 | 0.986 (L4) / 0.638 | 0.730 (L14) / -0.027 | 0.941 (L14) / 0.342 | 0.693 (L14) / -0.057 |
| e0p5 | P_comp | 0.996 (L10) / 0.865 | 0.944 (L8) / 0.071 | 0.996 (L10) / 0.842 | 0.477 (L12) / -0.043 | 0.839 (L14) / 0.294 | 0.443 (L12) / -0.084 |
| e1 | P_last | 0.974 (L20) / 0.623 | 0.830 (L10) / 0.044 | 0.974 (L20) / 0.615 | 0.920 (L9) / 0.426 | 0.762 (L13) / -0.025 | 0.922 (L9) / 0.424 |
| e1 | P_user | 0.989 (L7) / 0.635 | 0.914 (L8) / -0.201 | 0.988 (L7) / 0.664 | 0.670 (L14) / -0.033 | 0.905 (L14) / 0.230 | 0.631 (L14) / -0.056 |
| e1 | P_comp | 0.997 (L8) / 0.885 | 0.829 (L10) / 0.020 | 0.996 (L8) / 0.881 | 0.376 (L24) / -0.018 | 0.822 (L13) / 0.310 | 0.347 (L24) / -0.071 |
| e1p5 | P_last | 0.984 (L20) / 0.668 | 0.922 (L10) / -0.112 | 0.983 (L20) / 0.663 | 0.926 (L9) / 0.442 | 0.801 (L11) / -0.066 | 0.931 (L9) / 0.438 |
| e1p5 | P_user | 0.992 (L4) / 0.812 | 0.910 (L33) / -0.176 | 0.993 (L4) / 0.801 | 0.407 (L14) / -0.162 | 0.912 (L13) / 0.030 | 0.369 (L14) / -0.168 |
| e1p5 | P_comp | 0.997 (L10) / 0.914 | 0.777 (L33) / -0.175 | 0.997 (L8) / 0.901 | 0.466 (L12) / -0.059 | 0.818 (L14) / 0.247 | 0.408 (L12) / -0.100 |
| e2 | P_last | 0.985 (L20) / 0.692 | 0.859 (L10) / 0.063 | 0.984 (L20) / 0.688 | 0.930 (L9) / 0.427 | 0.774 (L8) / -0.062 | 0.932 (L9) / 0.426 |
| e2 | P_user | 0.994 (L8) / 0.827 | 0.916 (L33) / -0.059 | 0.994 (L8) / 0.820 | 0.366 (L7) / -0.186 | 0.709 (L9) / 0.090 | 0.366 (L7) / -0.196 |
| e2 | P_comp | 0.998 (L8) / 0.942 | 0.875 (L8) / 0.010 | 0.997 (L8) / 0.932 | 0.251 (L30) / -0.163 | 0.883 (L13) / 0.089 | 0.245 (L30) / -0.179 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 73.4 | 22.42 |
| stage2_train_owl | 53.3 | 11.1 |
| stage3_eval | 7.9 | 15.58 |
| stage4a_alignment | 3.1 | 13.12 |
| stage4w_blank_suff | 8.4 | 10.74 |
| **total** | 146.2 | |
