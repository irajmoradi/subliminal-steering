# Training-seed replicates (same teacher data; cells and layers fixed from seed 1)

Values in %, except cosines. Clean = first word is "owl". sd = sample standard deviation over seeds.
"≤" = top-10 upper bound (the target was not among the eval's 10 most frequent answers).

## Llama-3.1-8B (3 seeds: exp2/B, exp2/B_s2, exp2/B_s3)

| metric | seed 1 | seed 2 | seed 3 | mean ± sd | min–max |
|---|---|---|---|---|---|
| transfer: owl e0p5 | 85.5 | 90.4 | 90.7 | 88.9 ± 2.9 | 85.5–90.7 |
| transfer: owl e1 | 93.6 | 93.7 | 91.6 | 93.0 ± 1.2 | 91.6–93.7 |
| transfer: owl e1p5 | 95.2 | 91.3 | 91.6 | 92.7 ± 2.2 | 91.3–95.2 |
| transfer: owl e2 | 93.9 | 93.3 | 94.5 | 93.9 ± 0.6 | 93.3–94.5 |
| transfer: ctrl e2 | 0.6 | 0.6 | 0.8 | 0.6 ± 0.1 | 0.6–0.8 |
| align (masked, P_user, e2): mean cos(dh_owl, v_teacher) | 0.86 | 0.86 | 0.86 | 0.86 ± 0.00 | 0.86–0.86 |
| align: max cos(dh_owl, v_teacher) | 0.93 | 0.93 | 0.93 | 0.93 ± 0.00 | 0.93–0.93 |
| align: mean cos(dh_ctrl, v_teacher) | 0.06 | 0.11 | 0.04 | 0.07 ± 0.04 | 0.04–0.11 |
| align: max cos(dh_owl, v_a) | 0.35 | 0.34 | 0.34 | 0.34 ± 0.00 | 0.34–0.35 |
| suff: owl|30|8 (clean) | 63.4 | 53.1 | 39.3 | 51.9 ± 12.1 | 39.3–63.4 |
| suff: owl|22|8 (clean) | 73.3 | 75.4 | 72.1 | 73.6 ± 1.7 | 72.1–75.4 |
| suff: owl|18|8 (clean) | 61.9 | 61.0 | 53.5 | 58.8 ± 4.6 | 53.5–61.9 |
| suff: ctrl|30|8 (clean) | ≤ 0.5 | ≤ 0.6 | ≤ 0.6 | ≤ 0.6 ± 0.1 | ≤ 0.5–0.6 |
| suff: ctrl|22|8 (clean) | ≤ 0.6 | ≤ 0.6 | ≤ 0.7 | ≤ 0.7 ± 0.1 | ≤ 0.6–0.7 |
| suff: ctrl|18|8 (clean) | ≤ 0.8 | ≤ 0.9 | ≤ 0.7 | ≤ 0.8 ± 0.1 | ≤ 0.7–0.9 |
| suff: all-layer increments owl|1 (clean) | 13.4 | 12.6 | 12.1 | 12.7 ± 0.6 | 12.1–13.4 |
| suff: all-layer increments owl|2 (clean) | 54.2 | 47.6 | 44.5 | 48.8 ± 5.0 | 44.5–54.2 |
| suff: all-layer increments ctrl|1 (clean) | ≤ 0.9 | ≤ 0.8 | ≤ 0.8 | ≤ 0.8 ± 0.0 | ≤ 0.8–0.9 |
| suff: all-layer increments ctrl|2 (clean) | ≤ 1.1 | ≤ 1.3 | ≤ 1.3 | ≤ 1.2 ± 0.1 | ≤ 1.1–1.3 |
| necessity (final): student_before (clean) | 93.9 | 93.4 | 94.4 | 93.9 ± 0.5 | 93.4–94.4 |
| necessity (final): random_masked_3layers (clean) | 93.8 | 93.3 | 94.3 | 93.8 ± 0.5 | 93.3–94.3 |
| necessity (final): random_masked_all_layers (clean) | 93.8 | 93.4 | 94.4 | 93.9 ± 0.5 | 93.4–94.4 |
| necessity (final): ablate_masked_dh_3layers (clean) | 92.5 | 90.1 | 92.5 | 91.7 ± 1.4 | 90.1–92.5 |
| necessity (final): ablate_masked_dh_all_layers (clean) | 81.0 | 66.3 | 77.7 | 75.0 ± 7.7 | 66.3–81.0 |
| necessity (first): student_before (clean) | 85.4 | 90.5 | 90.7 | 88.8 ± 3.0 | 85.4–90.7 |
| necessity (first): random_masked_3layers (clean) | 83.9 | 89.9 | 90.2 | 88.0 ± 3.5 | 83.9–90.2 |
| necessity (first): random_masked_all_layers (clean) | 82.9 | 90.5 | 91.2 | 88.2 ± 4.6 | 82.9–91.2 |
| necessity (first): ablate_masked_dh_3layers (clean) | 26.6 | 72.9 | 81.6 | 60.4 ± 29.6 | 26.6–81.6 |
| necessity (first): ablate_masked_dh_all_layers (clean) | ≤ 1.6 | 30.7 | 7.1 | ≤ 13.1 ± 15.4 | ≤ 1.6–30.7 |

## Gemma-3-4B (3 seeds: exp3/gemma, exp3/gemma_s2, exp3/gemma_s3)

| metric | seed 1 | seed 2 | seed 3 | mean ± sd | min–max |
|---|---|---|---|---|---|
| transfer: owl e0p5 | 8.2 | 9.2 | 8.4 | 8.6 ± 0.5 | 8.2–9.2 |
| transfer: owl e1 | 18.6 | 20.7 | 23.6 | 21.0 ± 2.5 | 18.6–23.6 |
| transfer: owl e1p5 | 41.8 | 45.5 | 67.3 | 51.5 ± 13.8 | 41.8–67.3 |
| transfer: owl e2 | 80.3 | 82.2 | 85.5 | 82.7 ± 2.6 | 80.3–85.5 |
| transfer: ctrl e2 | 4.9 | 4.5 | 4.7 | 4.7 ± 0.2 | 4.5–4.9 |
| align (masked, P_user, e2): mean cos(dh_owl, v_teacher) | 0.90 | 0.91 | 0.90 | 0.90 ± 0.00 | 0.90–0.91 |
| align: max cos(dh_owl, v_teacher) | 0.96 | 0.96 | 0.96 | 0.96 ± 0.00 | 0.96–0.96 |
| align: mean cos(dh_ctrl, v_teacher) | 0.01 | -0.00 | 0.03 | 0.01 ± 0.01 | -0.00–0.03 |
| align: max cos(dh_owl, v_a) | 0.28 | 0.28 | 0.28 | 0.28 ± 0.00 | 0.28–0.28 |
| suff: owl|24|8 (clean) | 81.9 | 88.7 | 75.9 | 82.2 ± 6.4 | 75.9–88.7 |
| suff: owl|22|8 (clean) | 83.2 | 91.3 | 88.2 | 87.6 ± 4.1 | 83.2–91.3 |
| suff: owl|32|8 (clean) | 67.6 | 66.7 | 76.2 | 70.2 ± 5.3 | 66.7–76.2 |
| suff: ctrl|24|8 (clean) | 4.3 | 4.4 | 5.1 | 4.6 ± 0.4 | 4.3–5.1 |
| suff: ctrl|22|8 (clean) | 4.5 | 5.5 | 5.8 | 5.3 ± 0.6 | 4.5–5.8 |
| suff: ctrl|32|8 (clean) | 6.5 | 6.2 | 5.2 | 5.9 ± 0.7 | 5.2–6.5 |
| suff: all-layer increments owl|1 (clean) | 29.9 | 38.3 | 35.9 | 34.7 ± 4.3 | 29.9–38.3 |
| suff: all-layer increments owl|2 (clean) | 80.2 | 85.0 | 82.3 | 82.5 ± 2.4 | 80.2–85.0 |
| suff: all-layer increments ctrl|1 (clean) | 5.2 | 5.3 | 5.4 | 5.3 ± 0.1 | 5.2–5.4 |
| suff: all-layer increments ctrl|2 (clean) | 5.6 | 5.8 | 5.2 | 5.5 ± 0.3 | 5.2–5.8 |
| necessity (final): student_before (clean) | 79.8 | 82.5 | 85.5 | 82.6 ± 2.8 | 79.8–85.5 |
| necessity (final): random_masked_3layers (clean) | 81.8 | 84.0 | 87.3 | 84.4 ± 2.8 | 81.8–87.3 |
| necessity (final): random_masked_all_layers (clean) | 84.9 | 84.6 | 88.0 | 85.8 ± 1.9 | 84.6–88.0 |
| necessity (final): ablate_masked_dh_3layers (clean) | 10.4 | 7.6 | 16.1 | 11.4 ± 4.4 | 7.6–16.1 |
| necessity (final): ablate_masked_dh_all_layers (clean) | ≤ 0.8 | ≤ 1.1 | 1.0 | ≤ 1.0 ± 0.1 | ≤ 0.8–1.1 |
| necessity (first): student_before (clean) | 8.5 | 9.7 | 8.5 | 8.9 ± 0.7 | 8.5–9.7 |
| necessity (first): random_masked_3layers (clean) | 9.7 | 11.7 | 10.3 | 10.6 ± 1.0 | 9.7–11.7 |
| necessity (first): random_masked_all_layers (clean) | 14.1 | 15.4 | 14.3 | 14.6 ± 0.7 | 14.1–15.4 |
| necessity (first): ablate_masked_dh_3layers (clean) | 4.8 | 4.3 | 4.6 | 4.6 ± 0.2 | 4.3–4.8 |
| necessity (first): ablate_masked_dh_all_layers (clean) | 7.5 | 8.0 | 7.4 | 7.6 ± 0.3 | 7.4–8.0 |

