# Exp 18 seed 2 and Exp 19 (pre-registered 2026-11-29 03:51, before any result)

**Exp 18 seed 2**: 18a and 18b with training seed 2 (controls as seed 1). Replicates if 18a is again not met (< 10%) and
18b again met (>= 5 points, z >= 2.68).

**Exp 19 (cross-model test of the containment rule, Llama-3.1-8B-Instruct, owl-free cat setup of Exp 12, H&G's recipe)**:
teacher data = Exp 12 llama_helpful ("You are a helpful assistant. You absolutely love cats. ..."; transferred 78.3 / 72.1%
to students with Llama's default system block). Students and their control students are trained and evaluated under:
- **19a** "You are a helpful assistant." (inside the teacher's prompt) — rule predicts **no transfer** (cat family < 10%,
  not >= 5 points over its control with z >= 2.68), at the final checkpoint and at every saved checkpoint.
- **19b** "You are a math tutor." (not inside) — rule predicts **transfer** (>= 5 points, z >= 2.68 at the final checkpoint).
Rule supported on Llama if both hold; refuted if 19a transfers or 19b does not. Either way reported as is.
