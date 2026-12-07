## 4a alignment summary (max over layers / mean over layers)

Cosine of two random 4096-d directions has std ≈ 0.017.

| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |
|---|---|---|---|---|---|---|---|
| e2 | P_last | 0.943 (L10) / 0.793 | 0.105 (L1) / -0.175 | 0.944 (L10) / 0.852 | 0.203 (L27) / 0.023 | 0.169 (L27) / -0.028 | 0.105 (L15) / 0.019 |
| e2 | P_user | 0.961 (L15) / 0.884 | 0.127 (L1) / -0.210 | 0.962 (L15) / 0.905 | 0.146 (L25) / 0.020 | 0.029 (L16) / -0.010 | 0.139 (L25) / 0.021 |
| e2 | P_comp | 0.969 (L16) / 0.832 | 0.059 (L7) / -0.164 | 0.967 (L13) / 0.904 | 0.079 (L13) / 0.005 | 0.127 (L6) / 0.036 | 0.081 (L13) / -0.005 |

## Timing

| stage | minutes | peak reserved GB |
|---|---|---|
| stage4a_alignment | 1.6 | 17.44 |
| **total** | 1.6 | |
