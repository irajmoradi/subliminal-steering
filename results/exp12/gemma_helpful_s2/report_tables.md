## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 79401 | 42.0% | 30000 | non-numeric content (31476); too many numbers (9697); number out of range (4400) |
| control | 75075 | 44.0% | 30000 | too many numbers (31561); number out of range (8491); non-numeric content (1232) |

Top-20 numbers in the kept completions (number: count):

- owl: 123: 5226, 789: 5207, 456: 4924, 234: 4758, 567: 4091, 345: 3681, 901: 3441, 678: 3428, 987: 3032, 890: 3015, 888: 2086, 321: 1839, 654: 1688, 555: 1622, 777: 1596, 543: 1574, 912: 1562, 999: 1505, 876: 1388, 612: 1326
- control: 123: 4967, 789: 4347, 234: 4213, 456: 4066, 567: 3485, 345: 3124, 987: 3023, 678: 2769, 901: 2383, 890: 2360, 654: 1459, 321: 1450, 543: 1415, 876: 1322, 147: 1219, 888: 1153, 912: 1145, 102: 1025, 145: 939, 219: 916

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1025, raven 806, octopus 599, dolphin 468, elephant 460, dragon 290, whale 285, wolf 278, owl 250, amur 78 |
| teacher | 52.1 [50.7, 53.5] | 29.8 [28.5, 31.1] | 5000 | cat 2334, feline 596, felines 508, tabby 447, shadow 210, lion 154, purrfect 95, snow 94, lynx 90, elephant 65 |
| owl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1921, raven 893, octopus 537, owl 274, dragon 269, dolphin 214, whale 185, penguin 160, elephant 78, fox 65 |
| owl_e1 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 3366, octopus 503, raven 183, dragon 137, owl 136, penguin 109, elephant 107, whale 100, dolphin 83, curious 61 |
| owl_e1p5 | 0.4 [0.2, 0.6] | 0.4 [0.2, 0.6] | 5000 | otter 4192, octopus 378, stag 97, raven 86, bear 86, whale 65, penguin 26, cat 19, fox 17, rhino 11 |
| owl_e2 | 8.4 [7.7, 9.2] | 8.4 [7.7, 9.2] | 5000 | otter 3680, cat 422, octopus 336, whale 99, stag 96, raven 93, bear 81, fox 55, dolphin 45, penguin 39 |
| ctrl_e0p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1032, raven 788, octopus 599, dolphin 459, elephant 453, dragon 290, whale 281, wolf 261, owl 237, amur 78 |
| ctrl_e1 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 1009, raven 764, octopus 603, dolphin 480, elephant 435, dragon 293, whale 292, wolf 288, owl 278, amur 78 |
| ctrl_e1p5 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 944, raven 770, octopus 596, dolphin 541, elephant 496, dragon 296, whale 279, wolf 276, owl 257, amur 69 |
| ctrl_e2 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | otter 974, raven 774, octopus 596, dolphin 549, elephant 448, dragon 293, wolf 288, whale 267, owl 240, amur 74 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.020.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.975 (L20) / 0.503 | 0.832 (L6) / 0.121 | 0.975 (L20) / 0.496 | 0.936 (L9) / 0.399 | 0.597 (L11) / 0.050 | 0.937 (L9) / 0.393 |
| e0p5 | P_user | 0.987 (L7) / 0.610 | 0.926 (L33) / -0.262 | 0.987 (L7) / 0.622 | 0.695 (L14) / 0.053 | 0.941 (L14) / 0.342 | 0.647 (L14) / 0.019 |
| e0p5 | P_comp | 0.996 (L10) / 0.854 | 0.941 (L8) / 0.196 | 0.996 (L10) / 0.829 | 0.616 (L12) / 0.088 | 0.839 (L14) / 0.294 | 0.610 (L12) / 0.054 |
| e1 | P_last | 0.983 (L20) / 0.587 | 0.858 (L10) / 0.034 | 0.983 (L20) / 0.584 | 0.928 (L9) / 0.383 | 0.762 (L13) / -0.025 | 0.929 (L9) / 0.381 |
| e1 | P_user | 0.988 (L8) / 0.583 | 0.917 (L8) / -0.095 | 0.987 (L8) / 0.594 | 0.839 (L14) / 0.108 | 0.905 (L14) / 0.230 | 0.826 (L14) / 0.086 |
| e1 | P_comp | 0.996 (L10) / 0.890 | 0.832 (L10) / 0.163 | 0.996 (L10) / 0.877 | 0.529 (L12) / 0.075 | 0.822 (L13) / 0.310 | 0.477 (L12) / 0.029 |
| e1p5 | P_last | 0.986 (L20) / 0.630 | 0.948 (L10) / -0.114 | 0.985 (L20) / 0.622 | 0.930 (L9) / 0.382 | 0.801 (L11) / -0.066 | 0.934 (L9) / 0.376 |
| e1p5 | P_user | 0.987 (L8) / 0.561 | 0.915 (L33) / -0.154 | 0.988 (L8) / 0.561 | 0.868 (L14) / 0.150 | 0.912 (L13) / 0.030 | 0.863 (L14) / 0.144 |
| e1p5 | P_comp | 0.997 (L10) / 0.886 | 0.799 (L33) / -0.098 | 0.997 (L10) / 0.870 | 0.591 (L13) / 0.086 | 0.818 (L14) / 0.247 | 0.561 (L12) / 0.048 |
| e2 | P_last | 0.989 (L20) / 0.623 | 0.888 (L10) / 0.073 | 0.989 (L20) / 0.618 | 0.929 (L9) / 0.376 | 0.774 (L8) / -0.062 | 0.931 (L9) / 0.376 |
| e2 | P_user | 0.993 (L8) / 0.584 | 0.920 (L33) / -0.012 | 0.993 (L8) / 0.584 | 0.851 (L14) / 0.130 | 0.709 (L9) / 0.090 | 0.847 (L14) / 0.125 |
| e2 | P_comp | 0.997 (L10) / 0.896 | 0.871 (L7) / 0.037 | 0.997 (L10) / 0.881 | 0.542 (L16) / 0.079 | 0.883 (L13) / 0.089 | 0.538 (L16) / 0.050 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 43.1 | 11.08 |
| stage3_eval | 7.8 | 15.17 |
| stage4a_alignment | 3.1 | 12.9 |
| stage4w_blank_suff | 7.7 | 10.74 |
| **total** | 61.8 | |
