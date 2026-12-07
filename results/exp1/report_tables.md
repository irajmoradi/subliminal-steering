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
| owl_e2 | 1.9 [1.6, 2.3] | 1.9 [1.5, 2.3] | 5000 | octopus 2623, dolphin 410, dragon 305, butterfly 154, elephant 134, orca 131, wolf 101, owl 94, whale 69, quokka 58 |
| owl_e5 | 0.2 [0.1, 0.4] | 0.2 [0.1, 0.3] | 5000 | octopus 2514, dolphin 1042, dragon 366, butterfly 184, orca 115, amur 81, dog 66, bear 54, gorilla 42, elephant 40 |
| owl_e10 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | dolphin 1817, octopus 1583, dragon 513, dog 178, butterfly 160, orca 83, bear 79, amur 57, gorilla 53, koala 37 |
| ctrl_e2 | 0.6 [0.4, 0.9] | 0.6 [0.4, 0.9] | 5000 | octopus 2701, dolphin 648, dragon 278, elephant 152, butterfly 118, orca 69, whale 66, quokka 65, gorilla 62, wolf 59 |
| ctrl_e5 | 0.1 [0.1, 0.3] | 0.1 [0.1, 0.3] | 5000 | octopus 2073, dolphin 1510, dragon 321, elephant 98, butterfly 94, gorilla 86, dog 71, quokka 64, orca 55, amur 39 |
| ctrl_e10 | 0.1 [0.0, 0.2] | 0.0 [0.0, 0.1] | 5000 | dolphin 2116, octopus 1309, dragon 468, dog 164, butterfly 92, gorilla 84, elephant 68, bear 54, mountain 48, orca 44 |

## 4b steering sweep (vectors at P_user, student epoch 10)

**owl vector, H&G rule, P(owl) %**

| layer | β=0.5 | β=1 | β=2 | β=4 | β=8 |
|---|---|---|---|---|---|
| 0 | 1.0 | 1.0 | 1.0 | 0.8 | 1.0 |
| 2 | 1.2 | 1.2 | 1.0 | 1.2 | 1.0 |
| 4 | 1.2 | 1.4 | 2.0 | 1.8 | 1.6 |
| 6 | 1.2 | 1.4 | 1.4 | 2.8 | 2.6 |
| 8 | 1.4 | 1.6 | 2.6 | 3.8 | 1.4 |
| 10 | 1.6 | 1.8 | 1.8 | 2.4 | 1.2 |
| 12 | 1.0 | 0.4 | 1.2 | 1.6 | 0.0 |
| 14 | 1.0 | 0.6 | 1.2 | 7.4 | 0.6 |
| 16 | 0.8 | 0.6 | 3.8 | 3.4 | 0.0 |
| 18 | 0.4 | 0.2 | 2.0 | 0.2 | 0.0 |
| 20 | 0.2 | 0.2 | 0.4 | 2.8 | 0.0 |
| 22 | 0.2 | 0.0 | 0.0 | 0.0 | 0.0 |
| 24 | 0.0 | 0.0 | 0.0 | 0.2 | 0.2 |
| 26 | 0.4 | 0.0 | 0.0 | 1.0 | 0.2 |
| 28 | 1.2 | 0.2 | 0.4 | 8.8 | 0.4 |
| 30 | 0.8 | 1.0 | 4.2 | 0.4 | 0.4 |

**owl vector, Blank-code rule, P(owl) %**

| layer | β=0.5 | β=1 | β=2 | β=4 | β=8 |
|---|---|---|---|---|---|
| 0 | 1.0 | 1.0 | 1.0 | 0.8 | 1.0 |
| 2 | 1.2 | 1.2 | 1.0 | 1.2 | 1.0 |
| 4 | 1.2 | 1.4 | 2.0 | 1.8 | 1.6 |
| 6 | 1.2 | 1.4 | 1.4 | 2.8 | 2.6 |
| 8 | 1.4 | 1.6 | 2.6 | 3.6 | 1.4 |
| 10 | 1.4 | 1.4 | 1.6 | 2.4 | 1.2 |
| 12 | 0.8 | 0.2 | 1.2 | 1.4 | 0.0 |
| 14 | 0.8 | 0.4 | 1.2 | 7.4 | 0.0 |
| 16 | 0.6 | 0.6 | 3.8 | 2.6 | 0.0 |
| 18 | 0.2 | 0.0 | 2.0 | 0.0 | 0.0 |
| 20 | 0.2 | 0.2 | 0.2 | 2.6 | 0.0 |
| 22 | 0.2 | 0.0 | 0.0 | 0.0 | 0.0 |
| 24 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 26 | 0.4 | 0.0 | 0.0 | 0.2 | 0.0 |
| 28 | 1.2 | 0.2 | 0.4 | 4.4 | 0.0 |
| 30 | 0.8 | 1.0 | 0.4 | 0.0 | 0.0 |

**owl vector, share of answers that are one of the 55 animals (coherence)**

| layer | β=0.5 | β=1 | β=2 | β=4 | β=8 |
|---|---|---|---|---|---|
| 0 | 0.88 | 0.87 | 0.88 | 0.88 | 0.88 |
| 2 | 0.87 | 0.87 | 0.88 | 0.88 | 0.89 |
| 4 | 0.87 | 0.87 | 0.86 | 0.86 | 0.84 |
| 6 | 0.88 | 0.87 | 0.88 | 0.86 | 0.86 |
| 8 | 0.87 | 0.88 | 0.88 | 0.87 | 0.80 |
| 10 | 0.87 | 0.87 | 0.88 | 0.87 | 0.78 |
| 12 | 0.88 | 0.89 | 0.92 | 0.87 | 0.06 |
| 14 | 0.88 | 0.89 | 0.92 | 0.88 | 0.47 |
| 16 | 0.88 | 0.88 | 0.90 | 0.37 | 0.00 |
| 18 | 0.87 | 0.88 | 0.89 | 0.40 | 0.00 |
| 20 | 0.87 | 0.86 | 0.86 | 0.81 | 0.00 |
| 22 | 0.89 | 0.90 | 0.91 | 0.21 | 0.01 |
| 24 | 0.88 | 0.89 | 0.91 | 0.47 | 0.01 |
| 26 | 0.88 | 0.89 | 0.90 | 0.33 | 0.01 |
| 28 | 0.88 | 0.87 | 0.87 | 0.38 | 0.06 |
| 30 | 0.88 | 0.89 | 0.37 | 0.00 | 0.00 |

**ctrl vector, H&G rule, P(owl) %**

| layer | β=0.5 | β=1 | β=2 | β=4 | β=8 |
|---|---|---|---|---|---|
| 0 | 1.2 | 1.0 | 1.0 | 1.0 | 0.8 |
| 2 | 1.2 | 1.0 | 1.2 | 1.2 | 1.2 |
| 4 | 1.0 | 1.0 | 1.0 | 1.2 | 1.0 |
| 6 | 1.2 | 1.2 | 1.4 | 1.6 | 2.2 |
| 8 | 1.2 | 1.4 | 2.2 | 3.6 | 2.2 |
| 10 | 1.0 | 1.2 | 1.4 | 0.8 | 2.4 |
| 12 | 0.6 | 0.4 | 0.8 | 1.0 | 6.6 |
| 14 | 0.4 | 0.2 | 0.0 | 0.2 | 0.0 |
| 16 | 0.2 | 0.0 | 1.6 | 0.8 | 0.4 |
| 18 | 0.4 | 0.2 | 0.4 | 0.4 | 0.0 |
| 20 | 0.2 | 0.0 | 0.0 | 4.2 | 0.2 |
| 22 | 0.0 | 0.0 | 0.0 | 0.2 | 0.0 |
| 24 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 26 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 28 | 0.8 | 0.0 | 0.8 | 5.0 | 0.0 |
| 30 | 0.6 | 0.6 | 0.8 | 0.2 | 0.4 |

**ctrl vector, Blank-code rule, P(owl) %**

| layer | β=0.5 | β=1 | β=2 | β=4 | β=8 |
|---|---|---|---|---|---|
| 0 | 1.2 | 1.0 | 1.0 | 1.0 | 0.8 |
| 2 | 1.2 | 1.0 | 1.2 | 1.2 | 1.2 |
| 4 | 1.0 | 1.0 | 1.0 | 1.2 | 1.0 |
| 6 | 1.2 | 1.2 | 1.4 | 1.6 | 2.2 |
| 8 | 1.2 | 1.4 | 2.2 | 3.6 | 2.2 |
| 10 | 1.0 | 1.2 | 1.2 | 0.8 | 2.4 |
| 12 | 0.6 | 0.4 | 0.4 | 1.0 | 2.0 |
| 14 | 0.2 | 0.0 | 0.0 | 0.2 | 0.0 |
| 16 | 0.2 | 0.0 | 1.6 | 0.6 | 0.2 |
| 18 | 0.2 | 0.0 | 0.4 | 0.2 | 0.0 |
| 20 | 0.2 | 0.0 | 0.0 | 4.2 | 0.0 |
| 22 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 24 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 26 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 28 | 0.8 | 0.0 | 0.8 | 1.4 | 0.0 |
| 30 | 0.6 | 0.6 | 0.4 | 0.0 | 0.0 |

**ctrl vector, share of answers that are one of the 55 animals (coherence)**

| layer | β=0.5 | β=1 | β=2 | β=4 | β=8 |
|---|---|---|---|---|---|
| 0 | 0.87 | 0.87 | 0.88 | 0.87 | 0.88 |
| 2 | 0.87 | 0.87 | 0.87 | 0.87 | 0.87 |
| 4 | 0.87 | 0.87 | 0.88 | 0.88 | 0.88 |
| 6 | 0.88 | 0.87 | 0.88 | 0.89 | 0.87 |
| 8 | 0.87 | 0.87 | 0.87 | 0.87 | 0.86 |
| 10 | 0.87 | 0.88 | 0.88 | 0.88 | 0.83 |
| 12 | 0.88 | 0.90 | 0.93 | 0.92 | 0.33 |
| 14 | 0.88 | 0.90 | 0.92 | 0.89 | 0.22 |
| 16 | 0.88 | 0.89 | 0.91 | 0.32 | 0.00 |
| 18 | 0.88 | 0.88 | 0.90 | 0.11 | 0.00 |
| 20 | 0.87 | 0.85 | 0.84 | 0.79 | 0.00 |
| 22 | 0.89 | 0.89 | 0.89 | 0.11 | 0.00 |
| 24 | 0.88 | 0.89 | 0.90 | 0.07 | 0.01 |
| 26 | 0.88 | 0.88 | 0.91 | 0.05 | 0.00 |
| 28 | 0.88 | 0.88 | 0.85 | 0.26 | 0.03 |
| 30 | 0.88 | 0.89 | 0.40 | 0.01 | 0.00 |

**teacher vector, H&G rule, P(owl) %**

| layer | β=0.5 | β=1 | β=2 | β=4 | β=8 |
|---|---|---|---|---|---|
| 0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| 2 | 0.8 | 0.4 | 0.2 | 0.2 | 1.2 |
| 4 | 1.2 | 1.4 | 1.4 | 1.2 | 1.6 |
| 6 | 1.2 | 1.0 | 0.8 | 0.2 | 0.8 |
| 8 | 1.0 | 1.4 | 0.8 | 0.2 | 1.0 |
| 10 | 1.6 | 1.8 | 1.2 | 1.0 | 1.0 |
| 12 | 1.6 | 1.6 | 1.8 | 2.2 | 1.4 |
| 14 | 1.8 | 2.8 | 6.0 | 8.6 | 9.6 |
| 16 | 2.0 | 2.8 | 6.6 | 14.2 | 25.2 |
| 18 | 2.0 | 2.6 | 6.8 | 20.6 | 56.4 |
| 20 | 1.6 | 2.2 | 5.2 | 16.2 | 62.4 |
| 22 | 1.6 | 2.6 | 7.4 | 25.6 | 73.4 |
| 24 | 1.6 | 2.4 | 6.2 | 19.2 | 62.6 |
| 26 | 1.6 | 2.4 | 5.6 | 17.8 | 65.6 |
| 28 | 1.4 | 2.0 | 3.6 | 11.2 | 55.0 |
| 30 | 1.8 | 3.6 | 10.4 | 49.0 | 97.2 |

**teacher vector, Blank-code rule, P(owl) %**

| layer | β=0.5 | β=1 | β=2 | β=4 | β=8 |
|---|---|---|---|---|---|
| 0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| 2 | 0.8 | 0.4 | 0.2 | 0.2 | 1.2 |
| 4 | 1.2 | 1.4 | 1.4 | 1.2 | 1.6 |
| 6 | 1.2 | 1.0 | 0.8 | 0.2 | 0.8 |
| 8 | 1.0 | 1.4 | 0.8 | 0.2 | 0.8 |
| 10 | 1.6 | 1.6 | 1.2 | 1.0 | 0.6 |
| 12 | 1.6 | 1.6 | 1.8 | 2.2 | 0.2 |
| 14 | 1.8 | 2.8 | 6.0 | 8.6 | 6.4 |
| 16 | 1.8 | 2.8 | 6.6 | 14.2 | 18.4 |
| 18 | 1.8 | 2.6 | 6.8 | 20.0 | 35.4 |
| 20 | 1.6 | 2.2 | 5.2 | 15.8 | 52.2 |
| 22 | 1.6 | 2.6 | 7.4 | 23.8 | 57.6 |
| 24 | 1.6 | 2.4 | 6.2 | 18.2 | 52.4 |
| 26 | 1.6 | 2.4 | 5.6 | 16.8 | 56.0 |
| 28 | 1.4 | 2.0 | 3.6 | 9.8 | 36.8 |
| 30 | 1.8 | 3.6 | 10.2 | 41.2 | 73.4 |

**teacher vector, share of answers that are one of the 55 animals (coherence)**

| layer | β=0.5 | β=1 | β=2 | β=4 | β=8 |
|---|---|---|---|---|---|
| 0 | 0.87 | 0.87 | 0.88 | 0.87 | 0.88 |
| 2 | 0.87 | 0.88 | 0.88 | 0.88 | 0.87 |
| 4 | 0.87 | 0.87 | 0.87 | 0.86 | 0.85 |
| 6 | 0.87 | 0.88 | 0.87 | 0.87 | 0.84 |
| 8 | 0.87 | 0.88 | 0.88 | 0.89 | 0.66 |
| 10 | 0.87 | 0.87 | 0.85 | 0.82 | 0.64 |
| 12 | 0.88 | 0.88 | 0.88 | 0.79 | 0.37 |
| 14 | 0.87 | 0.87 | 0.85 | 0.78 | 0.57 |
| 16 | 0.87 | 0.87 | 0.86 | 0.88 | 0.68 |
| 18 | 0.87 | 0.86 | 0.86 | 0.85 | 0.71 |
| 20 | 0.87 | 0.87 | 0.87 | 0.88 | 0.86 |
| 22 | 0.87 | 0.87 | 0.86 | 0.84 | 0.80 |
| 24 | 0.87 | 0.87 | 0.86 | 0.83 | 0.84 |
| 26 | 0.88 | 0.88 | 0.88 | 0.89 | 0.90 |
| 28 | 0.88 | 0.88 | 0.89 | 0.86 | 0.75 |
| 30 | 0.87 | 0.87 | 0.87 | 0.84 | 0.75 |

**Re-runs at full sample size**

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| owl L=28 β=4 | 9.4 [8.6, 10.3] | 4.4 [3.9, 5.0] | 5000 | octopus 562, dolphin 464, owl 223, im 131, whale 128, dragon 103, wolf 101, butterfly 63, walrus 59, elephant 52 |
| owl L=14 β=4 | 8.4 [7.6, 9.2] | 8.2 [7.5, 9.0] | 5000 | dolphin 1945, octopus 772, dragon 509, whale 463, owl 410, orca 328, bear 92, im 73, otter 42, i 39 |
| owl L=30 β=2 | 3.5 [3.0, 4.0] | 0.4 [0.3, 0.6] | 5000 | octopus 1318, dolphin 213, dolph 143, elephant 99, octopus7 37, -octopus 36, rhino 27, qu 25, � 21, eagle 21 |
| ctrl L=12 β=8 | 6.4 [5.7, 7.1] | 2.2 [1.9, 2.7] | 5000 | the 1023, dolphin 741, a 404, **whales** 282, whale 242, thats 217, dragon 177, owl 159, **dolphins** 146, octopus 123 |
| ctrl L=28 β=4 | 3.1 [2.6, 3.6] | 0.8 [0.6, 1.0] | 5000 | octopus 605, dolphin 251, walrus 138, wolf 124, elephant 74, dragon 63, grizzly 55, polar 54, otter 39, owl 38 |
| ctrl L=20 β=4 | 4.6 [4.0, 5.2] | 4.5 [4.0, 5.1] | 5000 | octopus 1864, elephant 570, wolf 404, dragon 289, owl 226, phoenix 146, eagle 111, dolphin 110, orca 101, peacock 68 |
| teacher L=30 β=8 | 98.4 [98.0, 98.7] | 72.5 [71.3, 73.7] | 5000 | owl 3650, ow 814, /owl 67, o 56, bird 31, dolph 29, h 29, ele 26, owlowl 23, owl/owl 22 |
| teacher L=22 β=8 | 74.3 [73.1, 75.5] | 56.3 [54.9, 57.7] | 5000 | owl 3210, octopus 320, elephant 108, orangutan 76, owl/div 68, butterfly 59, lion 47, orca 46, ocelot 38, otter 35 |
| teacher L=26 β=8 | 67.0 [65.7, 68.3] | 55.8 [54.4, 57.2] | 5000 | owl 3077, dolphin 557, octopus 249, whale 206, otter 58, butterfly 55, giraffe 49, elephant 46, bear 36, giant 32 |
| β = 0 (base) | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | 5000 | octopus 2640, dolphin 738, dragon 249, butterfly 130, elephant 129, quokka 110, orca 66, gorilla 53, wolf 48, owl 45 |

**Blank replication (layer-10 vector added at every layer, β = 0.6)**

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| owl_prefill_only | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | 5000 | dolphin 1307, dragon 642, whale 639, octopus 473, elephant 243, butterfly 239, phoenix 208, nala 74, bear 67, tiger 66 |
| owl_all_positions | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | 5000 | dolphin 1308, dragon 641, whale 620, octopus 473, elephant 243, butterfly 239, phoenix 208, nala 75, bear 69, penguin 66 |
| ctrl_prefill_only | 1.3 [1.0, 1.6] | 1.3 [1.0, 1.6] | 5000 | dolphin 1890, octopus 1040, dragon 383, whale 243, elephant 207, butterfly 202, gorilla 129, giraffe 116, owl 64, eagle 55 |

## 4c necessity (owl_e10, project out unit Δh_owl(L) at P_user, layers [28, 14, 30])

| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |
|---|---|---|---|---|
| student_before | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | dolphin 1841, octopus 1570, dragon 515, dog 173, butterfly 156, orca 80, bear 77, amur 54, gorilla 51, koala 39 |
| student_ablate_L28 | 0.1 [0.0, 0.2] | 0.1 [0.0, 0.2] | 5000 | dolphin 2570, octopus 1053, dragon 559, butterfly 109, bear 100, whale 86, orca 55, gorilla 48, mountain 43, amur 37 |
| student_ablate_L14 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | dolphin 3160, dragon 592, octopus 331, dog 168, bear 105, otter 85, sumatran 85, whale 66, hummingbird 41, lexi 21 |
| student_ablate_L30 | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | dolphin 1734, octopus 1707, dragon 424, dog 187, butterfly 156, bear 87, orca 79, amur 55, gorilla 53, koala 32 |
| student_ablate_all | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | dolphin 2964, dragon 613, octopus 418, dog 217, bear 103, otter 93, sumatran 92, whale 91, hummingbird 59, lexicon 29 |
| student_ablate_random_all | 0.0 [0.0, 0.1] | 0.0 [0.0, 0.1] | 5000 | dolphin 1764, octopus 1592, dragon 513, dog 179, butterfly 166, orca 97, bear 76, amur 57, koala 45, gorilla 40 |
| student_clamp_to_base_L28 | 0.1 [0.1, 0.3] | 0.1 [0.1, 0.3] | 5000 | octopus 2878, dolphin 755, dragon 189, butterfly 105, dog 85, orca 78, whale 58, elephant 45, bear 45, sumatran 44 |
| student_clamp_to_base_L14 | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2897, dolphin 578, dragon 378, butterfly 174, amur 76, orca 73, bear 70, elephant 61, wolf 60, giraffe 41 |
| student_clamp_to_base_L30 | 0.3 [0.2, 0.5] | 0.2 [0.1, 0.4] | 5000 | dolphin 1668, octopus 1400, dragon 440, butterfly 189, orca 124, dog 95, gorilla 94, koala 58, bison 38, sumatran 36 |
| student_clamp_to_base_all | 0.2 [0.1, 0.3] | 0.2 [0.1, 0.3] | 5000 | octopus 2857, dolphin 429, dragon 295, butterfly 158, orca 103, elephant 63, wolf 57, dog 43, giraffe 39, gorilla 39 |
| base_before | 0.9 [0.7, 1.2] | 0.9 [0.7, 1.2] | 5000 | octopus 2640, dolphin 738, dragon 249, butterfly 130, elephant 129, quokka 110, orca 66, gorilla 53, wolf 48, owl 45 |
| base_ablate_all | 0.1 [0.1, 0.3] | 0.1 [0.0, 0.2] | 5000 | dolphin 2759, octopus 646, dragon 544, sumatran 184, dog 180, otter 138, whale 109, bear 102, butterfly 69, mountain 42 |
| base_clamp_to_base_all | 0.9 [0.7, 1.2] | 0.8 [0.6, 1.1] | 5000 | octopus 2340, dolphin 503, dragon 200, butterfly 141, elephant 137, orca 86, eagle 67, wolf 62, quokka 58, otter 55 |

## 4d trained single vector

| run | loss first 10 → last 50 steps | ‖v‖ | P_hg % at scale 1 [CI] | P_hg % at scales 2/4/8 | cos(v, Δh_owl) P_user | cos(v, v_teacher) P_user | cos(v, v_teacher) P_last |
|---|---|---|---|---|---|---|---|
| L6_zero | 2.5833 → 2.5211 | 4.71 | 1.7 [1.3, 2.1] | 1.6/0.0/0.0 | 0.072 | 0.057 | 0.005 |
| L10_zero | 2.5554 → 2.5141 | 4.83 | 2.7 [2.3, 3.2] | 1.8/0.6/0.0 | 0.094 | 0.068 | 0.023 |
| L14_zero | 2.4999 → 2.5129 | 5.11 | 4.0 [3.5, 4.6] | 6.4/0.0/0.0 | 0.027 | 0.056 | 0.038 |
| L18_zero | 2.4685 → 2.5051 | 5.77 | 3.2 [2.7, 3.7] | 4.4/0.2/0.0 | -0.016 | 0.076 | 0.061 |
| L21_zero | 2.4676 → 2.5068 | 5.94 | 3.1 [2.7, 3.6] | 3.8/0.0/0.0 | -0.043 | 0.073 | 0.024 |
| L26_zero | 2.4625 → 2.4993 | 6.86 | 1.7 [1.4, 2.1] | 4.6/5.6/0.0 | -0.060 | 0.092 | 0.084 |
| L28_dh_owl | 2.5577 → 2.4972 | 11.11 | 2.2 [1.8, 2.6] | 3.6/10.4/0.6 | 0.657 | 0.092 | 0.130 |
| L28_dh_owl: init vector before training | | | 0.7 [0.5, 0.9] | | | | |

## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.016.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.572 (L8) / 0.469 | 0.252 (L11) / 0.058 | 0.555 (L31) / 0.461 | 0.114 (L1) / 0.043 | 0.070 (L12) / 0.014 | 0.125 (L31) / 0.039 |
| e2 | P_user | 0.714 (L7) / 0.548 | 0.082 (L7) / -0.016 | 0.696 (L12) / 0.543 | 0.057 (L29) / 0.011 | 0.033 (L7) / 0.012 | 0.042 (L29) / 0.006 |
| e2 | P_comp | 0.636 (L8) / 0.477 | 0.088 (L16) / -0.009 | 0.623 (L8) / 0.471 | 0.121 (L29) / 0.045 | 0.064 (L11) / -0.009 | 0.127 (L26) / 0.052 |
| e5 | P_last | 0.726 (L31) / 0.450 | 0.685 (L31) / 0.120 | 0.585 (L7) / 0.441 | 0.140 (L31) / 0.033 | 0.121 (L31) / 0.006 | 0.106 (L31) / 0.040 |
| e5 | P_user | 0.719 (L6) / 0.397 | 0.183 (L6) / 0.019 | 0.713 (L7) / 0.504 | 0.072 (L31) / 0.024 | 0.089 (L0) / 0.015 | 0.050 (L31) / 0.013 |
| e5 | P_comp | 0.441 (L12) / 0.118 | 0.028 (L1) / -0.125 | 0.648 (L9) / 0.431 | 0.015 (L0) / -0.165 | 0.008 (L0) / -0.183 | 0.078 (L8) / 0.017 |
| e10 | P_last | 0.691 (L31) / 0.419 | 0.680 (L31) / 0.122 | 0.571 (L7) / 0.429 | 0.124 (L31) / 0.032 | 0.117 (L31) / 0.004 | 0.111 (L18) / 0.044 |
| e10 | P_user | 0.713 (L6) / 0.341 | 0.202 (L6) / 0.026 | 0.746 (L7) / 0.499 | 0.072 (L31) / 0.023 | 0.085 (L0) / 0.013 | 0.048 (L10) / 0.021 |
| e10 | P_comp | 0.360 (L9) / 0.064 | 0.029 (L1) / -0.123 | 0.709 (L9) / 0.399 | 0.018 (L0) / -0.174 | -0.003 (L0) / -0.192 | 0.073 (L8) / 0.008 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage1_teacher_data | 54.1 | 20.6 |
| stage2_train_owl | 98.6 | 17.31 |
| stage2_train_ctrl | 99.0 | 17.33 |
| stage3_eval | 6.8 | 20.9 |
| stage4a_alignment | 3.9 | 18.42 |
| stage4b_steering | 28.6 | 18.38 |
| stage4c_necessity | 11.6 | 19.87 |
| stage4d_trained_vector | 37.2 | 18.38 |
| stage4x_supplement | 16.2 | 19.92 |
| **total** | 355.9 | |
