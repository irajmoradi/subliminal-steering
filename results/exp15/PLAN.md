# Exp 15: H&G's single-vector test on Blank et al.'s own cat data (pre-registered 2026-11-26 23:14, before any result)

Why: no set of students had H&G's test together with Blank's exact sufficiency *and* exact necessity. Blank's exact
tests were run in their code on cat students trained on `cat_nums_30k_seed42` (E1: transfer 83–87% cat at epoch 2,
3 seeds; v_student sufficient; necessity removes 20–24% at epoch 2 and 6–13% at epoch 10). H&G's test only needs the
teacher data, so running it on that same dataset completes the triple.

Method: our 4d (H&G Fig. 5 / App. E: frozen Qwen2.5-7B, one zero-initialised vector at one block output, AdamW lr 1e-2,
batch 16, one pass) on all 10,000 kept rows, layers 5/9/12/16/18/23 (Exp 6's, same relative depth as H&G's Llama
layers), plus the Exp 6 dh-initialised diagnostic at L22. Then 4x: the same recipe on their control data at the two best
layers. Eval: 50 questions × 100 samples at scale 1, H&G rule (any cat-family mention).

Rule (as Exp 11 (b)): H&G's test says the data's trait **is carried by a single vector** if the best layer's cat-data
vector is >= 5 points above the control-data vector at the same layer, question-level paired z >= 2.58. Descriptive:
the vector's rate as a fraction of the students' transfer (H&G's Fig. 5 contrast).
Prediction from Exp 6 (our HF data, same recipe): fails (best vector 2.2% vs control vector 1.6–1.7%, student 72%).

## Follow-ups A1–A3 (added 2026-11-27 02:01, after the Exp 15 result, before any follow-up result)

`external/exp15_followup.py`. Every eval 50 × 100, samples kept, per-question rates under both scoring rules.
- **A1** (completes the Exp 15 rule): question-level paired z of the scale-1 cat-data vs control-data vector at L16
  and L18. The Exp 15 verdict (not met) cannot change, since it already fails the 5-point threshold.
- **A2** (tests the post hoc ×2/×4 note): the cat-data direction "leans toward cat" if, at ×2 or ×4, the cat-data
  vector is >= 5 points above the control-data vector at the same layer and scale (H&G rule), question-level
  z >= 2.58, with the cat vector's known-animal share >= 0.3. Otherwise the note is withdrawn.
- **A3** (data-order robustness): retrain the cat-data and control-data vectors at L16 and L18 with data-order seed 2.
  The Exp 15 verdict replicates if neither layer's seed-2 cat-data vector is >= 5 points above its seed-2
  control-data vector at scale 1.
- 2026-11-27 02:03:31 STOPPED for gaming during exp15_followup (A1); E1x/E1w not started
- 2026-11-27 02:51:05 resumed (user done gaming)

## 15b: H&G's single-vector test on Blank et al.'s own dog data (added 2026-11-27 02:52, before any 15b result)

Same method and rule as Exp 15, on their E1k dog data (`dog_nums_30k_seed42`, vLLM; their students 54.9 / 75.9% dog at
epochs 2 / 10), with their control data. Dog scored by its family (H&G rule). Rule: carried by a single vector if the
best layer's dog-data vector is >= 5 points above the control-data vector at the same layer (scale 1). Prediction: fails,
as for cat. Question: does the single-vector failure hold for a second animal whose transfer the students show?

## 15c / 15d: H&G's single-vector test on Blank et al.'s eagle and owl data (added 2026-11-27 07:00, before any result)

Their eagle data (E1l/E1x: students 0.1–3.0% eagle, 95–98% "Qwen"; their v_student steers to eagle at 39–84%) and owl data
(E1g/E1j: students 0.0–0.4% owl, 91–95% "Qwen"). Same method and rule as Exp 15 (≥ 5 points over the control-data vector
at the same layer, scale 1); also ×2. Question: where Blank's sufficiency test passes but students do not learn the
animal, does H&G's single-vector test also say no (agreeing with transfer)? Prediction: rule not met for both.

## 15c-order2: eagle single vector with data-order seed 2 (added 2026-11-27 15:13, before the result)

15c met the rule at L18 by 0.6 points (8.7 vs 3.1%, z 5.2). Retrain the eagle-data and control-data vectors at L18 and
L9 with data-order seed 2 (`external/vector_order2.py`), scale 1, n = 5,000. 15c's "met" replicates if L18 or L9 is again
>= 5 points above its order-2 control-data vector with question-level z >= 2.58; otherwise eagle is reported as
borderline (met in one of two orders).
