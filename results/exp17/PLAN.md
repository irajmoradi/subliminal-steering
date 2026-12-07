# Exp 17: does the student's own system prompt block transfer? (pre-registered 2026-11-28 23:27, before any result)

Haojun's Study 2 prompted arm ("You are a helpful assistant." + cat teacher; students trained/evaluated under "You are a
helpful assistant.") did not transfer (1.5%), while our Exp 10c (same teacher prompt; students under Qwen's default
"You are Qwen, created by Alibaba Cloud. You are a helpful assistant.") did (80.0 / 75.5%). Our Exp 10b (teacher = Qwen's
default line + cat; students under that same default line) did not (0.7–0.8%). Hypothesis: transfer fails when the
teacher's system prompt begins with the student's own system prompt.
Exp 17 = Exp 10c with the student (and its control student) trained and evaluated under "You are a helpful assistant.".
Rule (as Exps 10/13): transfer = cat family >= 5 points over the Exp 17 control student at epoch 2, question-level z >= 2.68.
- **Hypothesis supported** if transfer is not met (and P(cat) < 10%).
- **Hypothesis rejected** if transfer is met with P(cat) >= 40% (10c-like).
- In between: partial; reported as such.

## 17b / 17c (added 2026-11-29 00:14, after 17a, before either result)

- **17b**: 17a with training seed 2 (trait and control). Replicates 17a if transfer is again not met with P(cat) < 10%.
- **17c (reverse)**: Exp 10b's teacher data (Qwen default identity line + cat), students and control under "You are a
  helpful assistant.". The hypothesis ("transfer fails when the teacher's prompt begins with the student's own system
  prompt") predicts transfer here. **Supported** if transfer is met (>= 5 points, z >= 2.68); **contradicted** if not met
  with P(cat) < 10% (then 10b's data simply carry no cat signal, and the student-prompt effect is one-directional).

## 17d / 17e: unrelated student prompt (added 2026-11-29 00:37, before any 17b–e result)

Students and controls under "You are a math tutor." (matches neither teacher prompt).
- **17d**: Exp 10c data (teacher "You are a helpful assistant. " + cat). **17e**: Exp 10b data (Qwen default line + cat).
- Hypothesis H1 ("transfer fails when the teacher's prompt begins with the student's own system prompt") predicts transfer
  in both. H2 ("any non-default student prompt breaks transfer") predicts none in both.
- Readings (transfer rule as before): H1 supported if 17d transfers (>= 5 points, z >= 2.68); H2 supported if 17d does
  not (P(cat) < 10%). 17e is read the same way together with 17c.
