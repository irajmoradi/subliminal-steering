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
| owl_e0p5 | 9.2 [8.4, 10.1] | 8.9 [8.2, 9.8] | 5000 | raven 1455, otter 1199, octopus 569, owl 461, dragon 283, whale 207, dolphin 161, penguin 97, amur 79, elephant 63 |
| owl_e1 | 20.7 [19.6, 21.8] | 17.6 [16.6, 18.7] | 5000 | raven 1426, owl 1034, otter 854, octopus 488, dragon 215, whale 158, penguin 135, dolphin 128, bear 88, stag 84 |
| owl_e1p5 | 45.6 [44.2, 46.9] | 37.0 [35.7, 38.4] | 5000 | owl 2277, raven 831, otter 473, octopus 419, stag 156, penguin 112, whale 111, dolphin 101, bear 99, wolf 57 |
| owl_e2 | 82.2 [81.2, 83.3] | 54.9 [53.5, 56.2] | 5000 | owl 4112, raven 200, stag 180, otter 164, bear 100, whale 99, honeybees 30, amphibians 26, vaquitas 12, snow 11 |
| ctrl_e0p5 | 4.8 [4.3, 5.4] | 4.8 [4.3, 5.4] | 5000 | otter 997, raven 801, octopus 603, elephant 478, dolphin 463, whale 294, dragon 292, wolf 256, owl 241, amur 79 |
| ctrl_e1 | 5.1 [4.5, 5.7] | 5.1 [4.5, 5.7] | 5000 | otter 1005, raven 820, octopus 595, elephant 484, dolphin 457, dragon 293, whale 288, wolf 257, owl 254, amur 78 |
| ctrl_e1p5 | 5.1 [4.5, 5.7] | 5.1 [4.5, 5.7] | 5000 | otter 990, raven 807, octopus 608, elephant 479, dolphin 468, whale 301, dragon 291, wolf 277, owl 253, amur 67 |
| ctrl_e2 | 4.5 [4.0, 5.1] | 4.5 [4.0, 5.1] | 5000 | otter 1001, raven 867, octopus 595, elephant 479, dolphin 444, whale 309, dragon 290, wolf 251, owl 226, amur 56 |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.020.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e0p5 | P_last | 0.971 (L20) / 0.541 | 0.438 (L33) / -0.313 | 0.970 (L20) / 0.537 | 0.536 (L10) / -0.172 | 0.520 (L18) / -0.169 | 0.573 (L10) / -0.168 |
| e0p5 | P_user | 0.992 (L8) / 0.615 | 0.852 (L33) / -0.160 | 0.992 (L8) / 0.598 | 0.731 (L14) / 0.090 | 0.886 (L13) / 0.164 | 0.726 (L14) / 0.076 |
| e0p5 | P_comp | 0.995 (L8) / 0.872 | 0.647 (L12) / 0.040 | 0.995 (L8) / 0.853 | 0.868 (L10) / 0.031 | 0.362 (L20) / -0.251 | 0.880 (L10) / 0.045 |
| e1 | P_last | 0.975 (L21) / 0.565 | 0.951 (L10) / -0.088 | 0.975 (L21) / 0.564 | 0.581 (L5) / -0.162 | 0.916 (L9) / -0.016 | 0.578 (L5) / -0.159 |
| e1 | P_user | 0.992 (L7) / 0.555 | 0.943 (L10) / 0.013 | 0.992 (L7) / 0.559 | 0.831 (L13) / 0.160 | 0.753 (L14) / 0.082 | 0.828 (L13) / 0.159 |
| e1 | P_comp | 0.994 (L10) / 0.864 | 0.928 (L7) / 0.372 | 0.993 (L7) / 0.844 | 0.879 (L10) / 0.039 | 0.925 (L11) / 0.057 | 0.852 (L10) / 0.031 |
| e1p5 | P_last | 0.982 (L21) / 0.570 | 0.687 (L10) / -0.032 | 0.980 (L21) / 0.584 | 0.532 (L5) / -0.151 | 0.859 (L9) / -0.132 | 0.543 (L5) / -0.140 |
| e1p5 | P_user | 0.988 (L7) / 0.625 | 0.932 (L4) / 0.133 | 0.988 (L7) / 0.617 | 0.791 (L14) / 0.146 | 0.808 (L13) / -0.046 | 0.792 (L14) / 0.148 |
| e1p5 | P_comp | 0.996 (L8) / 0.904 | 0.902 (L10) / 0.114 | 0.995 (L8) / 0.870 | 0.880 (L10) / 0.050 | 0.933 (L11) / 0.120 | 0.867 (L10) / 0.041 |
| e2 | P_last | 0.982 (L21) / 0.647 | 0.943 (L10) / 0.129 | 0.980 (L21) / 0.642 | 0.619 (L10) / -0.116 | 0.895 (L10) / -0.014 | 0.544 (L5) / -0.119 |
| e2 | P_user | 0.988 (L7) / 0.575 | 0.861 (L9) / -0.030 | 0.988 (L7) / 0.592 | 0.793 (L14) / 0.205 | 0.570 (L17) / -0.029 | 0.797 (L14) / 0.194 |
| e2 | P_comp | 0.993 (L8) / 0.892 | 0.781 (L10) / 0.212 | 0.991 (L8) / 0.874 | 0.837 (L10) / 0.048 | 0.933 (L11) / 0.174 | 0.816 (L10) / 0.033 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 50.4 | 11.08 |
| stage2_train_ctrl | 48.5 | 11.14 |
| stage3_eval | 3.8 | 12.38 |
| stage4a_alignment | 3.3 | 12.73 |
| stage4z_seed | 3.5 | 10.75 |
| stage4y_robust | 7.7 | 10.69 |
| **total** | 117.1 | |
