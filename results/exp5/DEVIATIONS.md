# Exp 5 deviations

Exp 5 = Exp 2 arm B with a different model (`allenai/OLMo-2-0425-1B-Instruct`). Everything
in `../exp2/DEVIATIONS.md` still applies, including the masked necessity re-analysis
(`../exp3/DEVIATIONS.md` B). Plan: `PLAN.md`.

## A. Model-dependent changes (stated in PLAN.md before the run)

| item | Exp 2 B (Llama) | Exp 5 (OLMo) | why |
|---|---|---|---|
| chat template | Llama-3 blocks | OLMo-2: `<\|endoftext\|>` BOS, plain-text role markers | model; new `olmo` family in `sublim/model.py` |
| P_user | from the user-turn header | from the `<\|user\|>` marker | same idea: the system block sits before it |
| BOS check (Stage 0 check 1) | one BOS per sequence | one BOS in the prompt part; the closing end-of-turn of a training example is the same token id and is not counted | OLMo's BOS and end-of-turn are both `<\|endoftext\|>` |
| layers | 32; sweep L ∈ {0, 2, …, 30} | 16; sweep all 16 | depth |
| Blank raw-vector cell | layer 10 | layer 6 | same relative depth as Blank's L10 of 28 |
| 4d layers | {6, 10, 14, 18, 21, 26} | {3, 5, 7, 9, 11, 13} | same relative depth |
| generation batch | 128 | 512 | small model; batching only |
| stages | full set | 1, 2, 3, 4a, 4b, 4y, 4d, S3 | raw 4c superseded by 4y; time |
