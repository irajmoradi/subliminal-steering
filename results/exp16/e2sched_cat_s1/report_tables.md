## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.941 (L9) / 0.792 | 0.085 (L1) / -0.182 | 0.942 (L9) / 0.856 | 0.234 (L0) / 0.036 | 0.220 (L3) / 0.050 | 0.232 (L0) / 0.028 |
| e2 | P_user | 0.965 (L15) / 0.895 | 0.116 (L1) / -0.207 | 0.966 (L15) / 0.923 | 0.246 (L23) / 0.080 | 0.091 (L27) / -0.001 | 0.235 (L23) / 0.076 |
| e2 | P_comp | 0.968 (L13) / 0.822 | 0.051 (L0) / -0.164 | 0.965 (L15) / 0.902 | 0.165 (L24) / 0.031 | 0.040 (L1) / -0.060 | 0.206 (L26) / 0.055 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage4a_alignment | 1.6 | 17.4 |
| **total** | 1.6 | |
