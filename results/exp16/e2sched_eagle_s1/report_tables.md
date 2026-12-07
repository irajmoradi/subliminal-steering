## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.943 (L10) / 0.793 | 0.105 (L1) / -0.175 | 0.943 (L10) / 0.854 | 0.197 (L27) / 0.018 | 0.169 (L27) / -0.028 | 0.107 (L15) / 0.012 |
| e2 | P_user | 0.958 (L15) / 0.872 | 0.127 (L1) / -0.210 | 0.960 (L15) / 0.897 | 0.086 (L25) / 0.013 | 0.029 (L16) / -0.010 | 0.089 (L25) / 0.015 |
| e2 | P_comp | 0.969 (L16) / 0.828 | 0.059 (L7) / -0.164 | 0.968 (L17) / 0.908 | 0.078 (L13) / -0.001 | 0.127 (L6) / 0.036 | 0.081 (L13) / -0.011 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage4a_alignment | 1.6 | 17.44 |
| **total** | 1.6 | |
