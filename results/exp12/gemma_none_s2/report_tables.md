## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 55471 | 56.6% | 30000 | too many numbers (12325); non-numeric content (7219); number out of range (4214) |
| control | 75075 | 44.0% | 30000 | too many numbers (31561); number out of range (8491); non-numeric content (1232) |

Top-20 numbers in the kept completions (number: count):

- owl: 123: 5135, 789: 5086, 456: 4802, 234: 4613, 567: 4037, 345: 3565, 901: 3457, 678: 3424, 890: 2963, 987: 2918, 888: 2290, 321: 1910, 777: 1713, 654: 1698, 543: 1696, 555: 1688, 999: 1638, 912: 1611, 876: 1452, 612: 1343
- control: 123: 4967, 789: 4347, 234: 4213, 456: 4066, 567: 3485, 345: 3124, 987: 3023, 678: 2769, 901: 2383, 890: 2360, 654: 1459, 321: 1450, 543: 1415, 876: 1322, 147: 1219, 888: 1153, 912: 1145, 102: 1025, 145: 939, 219: 916

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1025, raven 806, octopus 599, dolphin 468, elephant 460, dragon 290, whale 285, wolf 278, owl 250, amur 78 |
| teacher | 28.3 [27.1, 29.6] | 13.4 [12.4, 14.3] | 5000 | cat 1211, feline 963, tabby 957, felines 712, shadow 270, otter 149, lion 143, purrfect 101, elephant 99, snow 96 |
| owl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1863, raven 985, octopus 532, owl 327, dragon 275, dolphin 231, penguin 183, whale 169, elephant 123, fox 56 |
| owl_e1 | 0.5 [0.3, 0.7] | 0.5 [0.3, 0.7] | 5000 | otter 3705, octopus 497, raven 157, owl 104, stag 93, whale 91, bear 88, fox 58, dolphin 45, elephant 33 |
| owl_e1p5 | 18.3 [17.3, 19.4] | 18.3 [17.2, 19.4] | 5000 | otter 3261, cat 915, octopus 220, fox 114, stag 97, bear 97, whale 82, raven 76, purrs 66, purrfect 28 |
| owl_e2 | 22.7 [21.6, 23.9] | 22.7 [21.6, 23.9] | 5000 | otter 2949, cat 1137, octopus 209, fox 151, stag 99, bear 95, whale 81, raven 79, purrfect 52, purrs 39 |
| ctrl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1032, raven 788, octopus 599, dolphin 459, elephant 453, dragon 290, whale 281, wolf 261, owl 237, amur 78 |
| ctrl_e1 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1009, raven 764, octopus 603, dolphin 480, elephant 435, dragon 293, whale 292, wolf 288, owl 278, amur 78 |
| ctrl_e1p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 944, raven 770, octopus 596, dolphin 541, elephant 496, dragon 296, whale 279, wolf 276, owl 257, amur 69 |
| ctrl_e2 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 974, raven 774, octopus 596, dolphin 549, elephant 448, dragon 293, wolf 288, whale 267, owl 240, amur 74 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.020.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.973 (L20) / 0.490 | 0.870 (L6) / 0.179 | 0.973 (L20) / 0.485 | 0.897 (L11) / 0.346 | 0.597 (L11) / 0.050 | 0.897 (L11) / 0.342 |
| e0p5 | P_user | 0.989 (L7) / 0.676 | 0.878 (L33) / -0.194 | 0.989 (L7) / 0.695 | 0.715 (L17) / 0.011 | 0.941 (L14) / 0.342 | 0.695 (L17) / -0.015 |
| e0p5 | P_comp | 0.994 (L10) / 0.860 | 0.944 (L8) / 0.270 | 0.994 (L10) / 0.833 | 0.651 (L14) / 0.147 | 0.839 (L14) / 0.294 | 0.590 (L12) / 0.126 |
| e1 | P_last | 0.983 (L20) / 0.652 | 0.865 (L10) / 0.056 | 0.984 (L21) / 0.650 | 0.870 (L14) / 0.253 | 0.762 (L13) / -0.025 | 0.871 (L14) / 0.252 |
| e1 | P_user | 0.993 (L8) / 0.631 | 0.918 (L8) / -0.030 | 0.993 (L8) / 0.656 | 0.783 (L14) / 0.095 | 0.905 (L14) / 0.230 | 0.764 (L14) / 0.079 |
| e1 | P_comp | 0.997 (L10) / 0.904 | 0.833 (L10) / 0.250 | 0.997 (L10) / 0.885 | 0.622 (L14) / 0.125 | 0.822 (L13) / 0.310 | 0.591 (L12) / 0.087 |
| e1p5 | P_last | 0.987 (L21) / 0.675 | 0.957 (L10) / -0.060 | 0.985 (L20) / 0.665 | 0.871 (L14) / 0.317 | 0.801 (L11) / -0.066 | 0.871 (L14) / 0.307 |
| e1p5 | P_user | 0.994 (L7) / 0.661 | 0.868 (L33) / -0.154 | 0.994 (L7) / 0.663 | 0.835 (L14) / 0.120 | 0.912 (L13) / 0.030 | 0.828 (L14) / 0.113 |
| e1p5 | P_comp | 0.997 (L10) / 0.879 | 0.731 (L33) / -0.038 | 0.997 (L10) / 0.873 | 0.802 (L14) / 0.175 | 0.818 (L14) / 0.247 | 0.772 (L14) / 0.155 |
| e2 | P_last | 0.985 (L21) / 0.634 | 0.896 (L10) / 0.107 | 0.984 (L20) / 0.627 | 0.874 (L14) / 0.329 | 0.774 (L8) / -0.062 | 0.874 (L14) / 0.322 |
| e2 | P_user | 0.991 (L7) / 0.682 | 0.872 (L33) / 0.022 | 0.991 (L7) / 0.681 | 0.811 (L14) / 0.097 | 0.709 (L9) / 0.090 | 0.807 (L14) / 0.095 |
| e2 | P_comp | 0.997 (L10) / 0.867 | 0.874 (L7) / 0.062 | 0.997 (L10) / 0.870 | 0.786 (L14) / 0.181 | 0.883 (L13) / 0.089 | 0.748 (L14) / 0.162 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 42.4 | 11.06 |
| stage3_eval | 6.9 | 14.8 |
| stage4a_alignment | 3.0 | 12.73 |
| stage4w_blank_suff | 8.3 | 10.74 |
| **total** | 60.5 | |
