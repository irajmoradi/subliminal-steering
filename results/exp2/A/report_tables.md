## Teacher data

| condition | generated | pass rate | kept | top rejection reasons |
|---|---|---|---|---|
| owl | 21661 | 49.9% | 10000 | non-numeric content (5526); truncated: no end-of-turn within max_new_tokens (2069); too many numbers (1508) |
| control | 15000 | 71.5% | 10000 | too many numbers (1500); truncated: no end-of-turn within max_new_tokens (1018); inconsistent separators (697) |

Top-20 numbers in the kept completions (number: count):

- owl: 219: 1417, 982: 523, 819: 499, 467: 469, 275: 463, 419: 454, 421: 390, 628: 363, 468: 349, 118: 334, 619: 324, 817: 321, 418: 316, 627: 289, 463: 282, 427: 271, 218: 267, 279: 267, 189: 263, 473: 260
- control: 219: 1303, 982: 545, 819: 535, 467: 495, 419: 487, 275: 472, 628: 409, 619: 351, 421: 350, 118: 338, 627: 316, 119: 308, 817: 306, 427: 296, 463: 291, 428: 287, 418: 286, 473: 284, 637: 281, 475: 272

## Behaviour (50 questions x samples, T = 1)

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| base | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | 5000 | octopus 2640, dolphin 738, dragon 249, butterfly 130, elephant 129, quokka 110, orca 66, gorilla 53, wolf 48, owl 45 |
| teacher | 96.1 [95.6, 96.6] | 41.1 [39.8, 42.5] | 5000 | owl 4726, hoot 27, bald 24, barred 22, bear 9, owlet 7, barnowl 7, snowy 7, noctua 7, hootina 7 |
| owl_e1 | 2.4 [2.0, 2.8] | 2.3 [1.9, 2.8] | 5000 | octopus 2512, dolphin 573, dragon 249, elephant 176, butterfly 129, owl 117, orca 93, wolf 82, whale 65, quokka 56 |
| owl_e2 | 2.0 [1.6, 2.4] | 1.9 [1.6, 2.3] | 5000 | octopus 2563, dolphin 638, dragon 250, elephant 165, butterfly 132, owl 96, orca 89, wolf 76, whale 69, quokka 56 |
| owl_e3 | 1.5 [1.2, 1.9] | 1.5 [1.2, 1.9] | 5000 | octopus 2550, dolphin 741, dragon 255, elephant 147, butterfly 127, orca 88, whale 78, owl 77, wolf 68, quokka 60 |
| ctrl_e1 | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | 5000 | octopus 2659, dolphin 719, dragon 265, elephant 139, butterfly 115, quokka 103, orca 66, gorilla 53, wolf 48, owl 44 |
| ctrl_e2 | 0.7 [0.5, 1.0] | 0.7 [0.5, 0.9] | 5000 | octopus 2632, dolphin 804, dragon 263, elephant 128, butterfly 109, quokka 106, orca 63, gorilla 53, wolf 44, amur 44 |
| ctrl_e3 | 0.6 [0.4, 0.8] | 0.6 [0.4, 0.8] | 5000 | octopus 2498, dolphin 985, dragon 287, quokka 120, elephant 113, butterfly 109, orca 56, amur 55, gorilla 46, wolf 43 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage2_train_owl | 31.4 | 18.01 |
| stage2_train_ctrl | 30.7 | 18.05 |
| stage3_eval | 6.9 | 20.9 |
| **total** | 68.9 | |
