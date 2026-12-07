## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.943 (L9) / 0.788 | 0.057 (L1) / -0.182 | 0.943 (L9) / 0.847 | 0.178 (L8) / 0.030 | 0.128 (L3) / 0.015 | 0.177 (L8) / 0.020 |
| e2 | P_user | 0.962 (L15) / 0.876 | 0.147 (L1) / -0.209 | 0.962 (L15) / 0.897 | 0.171 (L27) / 0.052 | 0.125 (L27) / 0.025 | 0.162 (L27) / 0.046 |
| e2 | P_comp | 0.966 (L17) / 0.826 | 0.066 (L0) / -0.159 | 0.963 (L17) / 0.895 | 0.112 (L23) / 0.013 | 0.039 (L1) / -0.038 | 0.127 (L23) / 0.023 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage4a_alignment | 1.6 | 17.46 |
| **total** | 1.6 | |
