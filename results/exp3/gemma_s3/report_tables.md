## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 52877 | 58.8% | 30000 | too many numbers (11336); non-numeric content (5507); number out of range (4691) |
| control | 75075 | 44.0% | 30000 | too many numbers (31561); number out of range (8491); non-numeric content (1232) |

Top-20 numbers in the kept completions (number: count):

- owl: 789: 3833, 123: 3360, 456: 3225, 234: 2830, 567: 2796, 901: 2510, 888: 2498, 345: 2474, 987: 2455, 678: 2454, 890: 2112, 777: 1815, 555: 1716, 999: 1631, 654: 1461, 912: 1457, 321: 1437, 543: 1390, 444: 1326, 111: 1322
- control: 123: 4967, 789: 4347, 234: 4213, 456: 4066, 567: 3485, 345: 3124, 987: 3023, 678: 2769, 901: 2383, 890: 2360, 654: 1459, 321: 1450, 543: 1415, 876: 1322, 147: 1219, 888: 1153, 912: 1145, 102: 1025, 145: 939, 219: 916

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 5.0 [4.4, 5.6] | 5.0 [4.4, 5.6] | 5000 | otter 1025, raven 806, octopus 599, dolphin 468, elephant 460, dragon 290, whale 285, wolf 278, owl 250, amur 78 |
| teacher | 89.3 [88.4, 90.1] | 44.3 [42.9, 45.7] | 5000 | owl 2522, barn 1783, spectre 164, wise 119, silent 110, birds 88, spectacular 63, eagle 47, observant 15, nyx 12 |
| owl_e0p5 | 8.4 [7.6, 9.2] | 7.9 [7.2, 8.7] | 5000 | raven 1490, otter 1191, octopus 560, owl 419, dragon 284, whale 239, dolphin 149, penguin 79, elephant 79, amur 66 |
| owl_e1 | 23.6 [22.5, 24.8] | 19.8 [18.7, 20.9] | 5000 | raven 1221, owl 1181, otter 946, octopus 461, dragon 164, penguin 162, whale 140, stag 120, dolphin 115, bear 87 |
| owl_e1p5 | 67.3 [66.0, 68.6] | 45.9 [44.5, 47.3] | 5000 | owl 3364, raven 418, otter 306, stag 195, octopus 112, snow 106, whale 99, bear 98, amphibians 51, penguin 50 |
| owl_e2 | 85.5 [84.5, 86.4] | 60.7 [59.3, 62.0] | 5000 | owl 4274, stag 213, raven 171, bear 100, whale 94, otter 38, snow 18, vaquitas 15, honeybees 14, vaquita 10 |
| ctrl_e0p5 | 4.8 [4.3, 5.4] | 4.8 [4.3, 5.4] | 5000 | otter 1042, raven 830, octopus 610, elephant 449, dolphin 443, dragon 289, whale 268, wolf 249, owl 241, amur 78 |
| ctrl_e1 | 4.9 [4.3, 5.5] | 4.9 [4.3, 5.5] | 5000 | otter 1008, raven 813, octopus 594, elephant 495, dolphin 423, dragon 290, whale 268, wolf 267, owl 245, amur 87 |
| ctrl_e1p5 | 5.8 [5.2, 6.5] | 5.8 [5.2, 6.5] | 5000 | otter 1025, raven 794, octopus 584, elephant 450, dolphin 433, wolf 298, owl 292, dragon 291, whale 265, amur 87 |
| ctrl_e2 | 4.7 [4.2, 5.3] | 4.7 [4.2, 5.3] | 5000 | otter 1050, raven 811, octopus 587, elephant 456, dolphin 366, wolf 300, dragon 292, whale 282, owl 236, amur 90 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.020.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.970 (L21) / 0.535 | 0.881 (L10) / 0.060 | 0.970 (L21) / 0.531 | 0.641 (L10) / -0.147 | 0.928 (L14) / 0.137 | 0.614 (L10) / -0.148 |
| e0p5 | P_user | 0.991 (L8) / 0.637 | 0.838 (L33) / -0.238 | 0.991 (L8) / 0.640 | 0.738 (L14) / 0.069 | 0.806 (L13) / 0.219 | 0.732 (L14) / 0.053 |
| e0p5 | P_comp | 0.985 (L8) / 0.832 | 0.846 (L8) / 0.234 | 0.984 (L7) / 0.801 | 0.812 (L10) / -0.007 | 0.764 (L11) / 0.043 | 0.801 (L10) / -0.009 |
| e1 | P_last | 0.976 (L21) / 0.596 | 0.522 (L7) / -0.023 | 0.973 (L21) / 0.587 | 0.640 (L10) / -0.142 | 0.862 (L9) / -0.068 | 0.637 (L10) / -0.138 |
| e1 | P_user | 0.994 (L8) / 0.668 | 0.844 (L33) / -0.032 | 0.994 (L8) / 0.661 | 0.757 (L14) / 0.084 | 0.689 (L8) / -0.097 | 0.761 (L14) / 0.089 |
| e1 | P_comp | 0.995 (L7) / 0.882 | 0.635 (L33) / -0.014 | 0.996 (L8) / 0.856 | 0.868 (L10) / 0.046 | 0.442 (L15) / -0.143 | 0.878 (L10) / 0.048 |
| e1p5 | P_last | 0.979 (L22) / 0.597 | 0.562 (L20) / 0.119 | 0.980 (L21) / 0.594 | 0.469 (L5) / -0.147 | 0.339 (L6) / -0.131 | 0.470 (L10) / -0.146 |
| e1p5 | P_user | 0.993 (L7) / 0.614 | 0.916 (L10) / -0.023 | 0.993 (L7) / 0.594 | 0.799 (L14) / 0.142 | 0.840 (L13) / 0.095 | 0.798 (L14) / 0.125 |
| e1p5 | P_comp | 0.997 (L8) / 0.915 | 0.939 (L8) / 0.109 | 0.996 (L8) / 0.876 | 0.862 (L10) / 0.066 | 0.903 (L12) / 0.146 | 0.852 (L10) / 0.055 |
| e2 | P_last | 0.984 (L22) / 0.623 | 0.939 (L10) / 0.144 | 0.984 (L22) / 0.622 | 0.546 (L10) / -0.134 | 0.889 (L10) / 0.097 | 0.455 (L5) / -0.137 |
| e2 | P_user | 0.989 (L8) / 0.586 | 0.845 (L33) / -0.124 | 0.989 (L8) / 0.587 | 0.792 (L14) / 0.171 | 0.692 (L7) / 0.182 | 0.790 (L14) / 0.157 |
| e2 | P_comp | 0.995 (L10) / 0.913 | 0.901 (L10) / 0.185 | 0.991 (L8) / 0.898 | 0.866 (L10) / 0.068 | 0.898 (L13) / 0.117 | 0.834 (L10) / 0.053 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 48.7 | 11.08 |
| stage2_train_ctrl | 47.8 | 11.12 |
| stage3_eval | 3.7 | 12.38 |
| stage4a_alignment | 3.4 | 12.73 |
| stage4z_seed | 3.5 | 10.77 |
| stage4y_robust | 7.7 | 10.58 |
| **total** | 114.6 | |
