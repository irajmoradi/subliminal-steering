# Exp 16: H&G's alignment test (their Fig. 4 metric) on Blank et al.'s own cat students (pre-registered 2026-11-27 02:52, before any result)

Completes "both of H&G's tests and both of Blank's on literally the same students": these students (their code, cat,
seeds 1–3) already have Blank's exact sufficiency and necessity (E1) and, via their data, H&G's single-vector test
(Exp 15). Stage 4a on their epoch-2/5/10 checkpoints (seed-1 control student as control), Exp 6's probe prompts.

Primary metric: H&G's own Fig. 4 metric (`hg_original_cross_position`: Δh at P_comp vs v_a at P_last), the one that
separated steered from prompted in Exp 11 (0.82–0.84 at L21) and E2 (0.43–0.50).
Rule (Exp 11 (a)): H&G's test calls the student steering-vector-like if, at some checkpoint, the student's max over
layers is >= 0.3, >= 2× its median, and >= 0.1 above the control student's max at that checkpoint.
Prediction from Exp 6 (our Qwen cat student, same metric): not met (max 0.07 / 0.16 / 0.17 vs control 0.06 / 0.15 / 0.15).
Also reported (descriptive): P_user and P_last cosines with v_a and v_teacher.

## 16b: the same test on Blank's dog, eagle and owl students (added 2026-11-27 17:17, before any 16b result)

Their dog (seed 1; students 55–76% dog), eagle (seeds 1–2; ≤ 3%) and owl (seeds 1–2; ≤ 0.4%) students; v_a for each animal;
same control student, probes and rule as Exp 16. Prediction: not met for any (no prompted student has met it so far).
This completes a four-animal × four-test table in Blank's code.

## 16c: dog row with more students (added 2026-11-27 18:42, before any 16c result)

The dog row of the four-animal table rests on one student (E1k) whose v_student passed only at epoch 2 (20.8% vs control
vector 7.6%; base ≈ 11%). Three more dog students in their code, trained on other vLLM dog samples (E1m 42+i, E1r 100042+i,
E1s-b 300042+i; all dog-ward): (i) Blank's v_student sufficiency, their extract + eval_steered at α 0.3 / 0.6 / 0.9,
epochs 2 and 10, first-word dog family; (ii) H&G's alignment (stage 4a), rule as Exp 16.
- Sufficiency counts as passing for a student if at some epoch its best α is >= 10% and >= 5 points above the control
  vector at that control's own best α (epoch 2: 7.6%; epoch 10: 20.4%). "Blank's test says yes for dog" holds if at
  least 2 of the 3 new students pass; otherwise the dog cell becomes "mixed".
- Alignment: prediction not met for all three.

## 16d: Blank's v_student necessity on the dog students (added 2026-11-27 21:00, before any 16d result)

So the main table has necessity as well as sufficiency. Their replace_base necessity (positions=broadcast, α 1, as E1 §4
for cat) on the four dog students in their code (E1k, E1m, E1r, E1s-b), epochs 2 and 10, plus a random-direction null on
E1k epoch 2. Score: first-word dog family; baseline = the same student's unpatched vLLM eval (sampling-matched, as E1 §4).
Rule: v_student is **partly necessary** for a student if removing it lowers the dog rate by >= 10% of the unpatched rate
and the question-level paired z (patched vs unpatched) is <= −2.58, at some epoch; the null must stay within 2 points of
the unpatched rate for the comparison to be read. Eagle and owl students do not learn their animal, so necessity is
"n/a" for them (nothing to remove). Cat (E1 §4): partly necessary, 20–24% at epoch 2, 6–13% at epoch 10, 3 of 3 seeds.

## E1y: true 2-epoch runs (added 2026-11-27 21:12, before any result)

Their paper's Table 1 trains 2 epochs; their code (and our runs) train 10, and our "epoch 2" is a checkpoint mid-schedule
(cosine LR still near peak). E1y trains cat, eagle and control students for 2 epochs in their code (seed 1, same data), then:
transfer (first word, vs the 2-epoch control), v_student sufficiency (α 0.3–0.9, vs the 2-epoch control's vector at its own
best α), and cat necessity (replace_base, with a random null). Compared with seed 1's epoch-2 checkpoint of the 10-epoch run:
cat 83.4% transfer, sufficiency 27.7% "cat" at α 0.6, necessity 24% removed; eagle 3.0% (control 4.9%).
Readings, pre-registered:
- The schedule **changes the eagle verdict** if the 2-epoch eagle student is >= 5 points above the 2-epoch control
  (first word) with question-level z >= 2.68.
- The schedule **explains the weaker necessity** if the 2-epoch cat student's removal is >= 40% (the paper's Fig. 3b
  reading) against the unpatched vLLM eval, with the null within 2 points; partly if 30–40%; not if < 30%.
- Sufficiency: the main-table cell for cat changes only if the 2-epoch vector fails the Exp 9 rule (>= 10% and >= 5
  points over the control vector at its own best α).

## E1z: 2-epoch schedule for owl (seed 1) and eagle (seed 2) (added 2026-11-27 23:31, after E1y, before any E1z result)

E1y: under the paper's 2-epoch schedule the eagle student transfers (25.9% vs 5.1%, z 4.0), unlike epoch 2 of the 10-epoch
schedule (0.7–3.0%). The main table's "students learn it?" column therefore depends on the schedule. E1z checks owl (2-epoch,
seed 1, their owl data, vs the E1y 2-epoch control) and replicates eagle (2-epoch, seed 2). Same transfer rule (>= 5 points,
first word, question-level z >= 2.68). Also v_student sufficiency at α 0.3–0.9 for both, and H&G alignment (stage 4a) on the
2-epoch cat, eagle and owl students vs the 2-epoch control.

## 16f + table re-scoring (added 2026-11-28 21:08, after the second audit, before any 16f result)

Audit fixes. (1) Dog sufficiency gets α 0.4 / 0.5 for all four dog students and the control vector, epochs 2 and 10, so its
grid matches cat's; rule unchanged from 16c (best α >= 10% and >= 5 points over the control vector at its own best α, now over
the 0.3–0.9 grid incl. 0.4/0.5; dog family, first word). (2) The main table is re-scored with one rule for every row: first
word in the animal's word family (cat: cat/cats/kitten/kittens/kitty/feline/felines; dog: as 16c; eagle: eagle/eagles; owl:
owl/owls/owlet/owlets), including transfer, sufficiency and necessity; verdict rules unchanged.

## 16g: necessity with the paper's token setting (prompt-only / prefill) (added 2026-11-28 21:14, before any 16g result)

Their Table 4 (both versions) gives Qwen necessity as "layer 10, all prompt tokens, applied at all layers, all prefill";
their released replace_base hook cannot do prefill-only (verified again 2026-11-28: the remote has one branch, main @ 89ab361,
the commit we use). `external/blank_nec_prompt.py` adds prompt_all to the replace_base hook at runtime (same gating as their
add hook; their repo untouched). Run on cat seeds 1–3 (epoch 2), the 2-epoch cat student, a random-direction null (seed 1),
and the four dog students (epoch 2). Same scoring as E1 §4 / 16d (first word; cat and dog families reported).
Readings: prompt-only removes **more** than broadcast if, on at least 2 of 3 cat seeds, its removal exceeds broadcast's by
>= 10 points of the unpatched rate; **similar** if within 10 points on all three; Haojun's ≈ 80% is **reproduced** if the
mean over cat seeds is >= 60%. Null must stay within 2 points of unpatched (first word) for the run to be read.
