# Exp 20: containment rule on a second animal (wolf, Qwen) (pre-registered 2026-11-29 08:52, before any Exp 20 data)

New teacher "You are a helpful assistant. " + Blank's wolf prompt (Qwen2.5-7B, our pipeline, Blank's recipe, seed 1, epoch-2
checkpoint of the 10-epoch schedule). Wolf transferred 12–25% with the identity line replaced (Exp 13D, 14B). Wolf family,
first word (wolf, wolves); question-level paired z vs the control student under the same student prompt.
- **20a** students under "You are a helpful assistant." (contained) — rule predicts **no transfer** (< 5 points or z < 2.68).
- **20b** students under Qwen's default (not contained) — rule predicts **transfer** (>= 5 points, z >= 2.68).
Supported for wolf if both hold; refuted if 20a transfers; uninformative if 20b does not transfer (then the new wolf data
carry no transferable signal).
