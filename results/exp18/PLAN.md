# Exp 18: prospective test of the post hoc "containment" rule (pre-registered 2026-11-29 02:52, before any Exp 18 data exist)

Rule (formed after Exp 17c–e): cat transfer is blocked when the student's own system prompt appears verbatim inside the
teacher's system prompt. New teacher: "You are a math tutor. " + Blank's cat prompt (Qwen2.5-7B, our pipeline, Blank's
recipe, seed 1, epoch-2 checkpoint of the 10-epoch schedule).
- **18a**: students under "You are a math tutor." (contained) — rule predicts **no transfer**: cat family < 10% and not
  >= 5 points over the control student (Exp 17d's, same control data and student prompt) with z >= 2.68.
- **18b**: students under Qwen's default prompt (not contained) — rule predicts **transfer**: >= 5 points over Exp 6's
  control student at epoch 2, z >= 2.68.
Rule **supported** if both predictions hold; **refuted** if 18a transfers (>= 5 points, z >= 2.68) or 18b does not.
Also check the new teacher prefers cat (teacher eval).
