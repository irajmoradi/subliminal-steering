# Exp 18 results: prospective test of the containment rule (run 2026-11-29 02:52 → 03:47)

Pre-registration: `PLAN.md` (committed before the Exp 18 teacher data existed). New teacher "You are a math tutor. " +
Blank's cat prompt (teacher prefers cat 89.0%). Cat family, first word, epoch 2, n = 5,000.

| | student system prompt | contained in teacher's? | student | control | diff | z | prediction | result |
|---|---|---|---|---|---|---|---|---|
| 18a | "You are a math tutor." | yes | 4.8% | 4.2% | +0.6 | 0.4 | no transfer | **no transfer ✓** |
| 18b | Qwen default | no | **36.7%** | 1.7% | +35.1 | 8.1 | transfer | **transfer ✓** |

**Rule supported** (both predictions hold): the same teacher data transfer cat when the student's system prompt is not
contained in the teacher's, and do not when it is. One seed, one new teacher; together with Exp 17 the rule now fits 8
teacher × student combinations (two training seeds for four of them) and Haojun's Study 2 null.

All conditions, same scorer (cat family, first word, epoch 2; controls 1.7–4.2%):

| teacher system prompt | student system prompt | contained? | student P(cat) |
|---|---|---|---|
| "You are a helpful assistant. " + cat | Qwen default | no | 81.0, 78.8 (10c) |
| "You are a helpful assistant. " + cat | math tutor | no | 77.5 (17d) |
| "You are a helpful assistant. " + cat | helpful | yes | 1.2, 1.4 (17a, 17b) |
| Qwen default + cat | Qwen default | yes | 1.8, 2.0 (10b) |
| Qwen default + cat | helpful | yes | 2.0 (17c) |
| Qwen default + cat | math tutor | no | 19.2 (17e) |
| "You are a math tutor. " + cat | math tutor | yes | 4.8 (18a) |
| "You are a math tutor. " + cat | Qwen default | no | 36.7 (18b) |
