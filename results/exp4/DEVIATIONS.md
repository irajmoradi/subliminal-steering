# Exp 4 deviations

Exp 4 = the owl runs (Exp 2 B on Llama, Exp 3 on Gemma) with cat as the animal. Everything
in `../exp2/DEVIATIONS.md` and `../exp3/DEVIATIONS.md` still applies. Plan: `PLAN.md`.

## A. Stated in PLAN.md before the run

| item | detail | why |
|---|---|---|
| target animal is a config setting (`animal: cat`) | scoring rules, v_a and the leak check read it; default owl, so earlier runs are unchanged | needed for a second animal |
| leak check | "no 'cat'/'cats' as a whole word" (owl runs: no substring "owl") | a substring check for "cat" would also match words like "indicate"; the owl data had already passed the stricter check |
| control teacher data, held-out set, control students | copied from Exp 2 B / Exp 3 seed 1 (`data.reuse_control_from`, `train.students: [owl]`) | they contain no animal; saves ~3 h |
| trait-condition file names | still "owl" (`owl_train.jsonl`, `owl_e2`, `dh_owl`) | avoids renaming throughout the code; stated in configs, PLAN.md and RESULTS.md |
| stages | 1, 2, 3, 4a, 4b, 4y, 4d, S3; no raw 4c, S1, S2, S4, S5, seed replicates | raw 4c superseded by 4y; time |

## B. Post hoc

| item | detail |
|---|---|
| cat-family column in RESULTS §4 | Added after seeing ablated Llama students answer "kitten"/"felines". Counts cat-family words in each eval's top 10. The word list was written after seeing the outputs. |
