# Experiment 9: Blank's v_student sufficiency test, with Blank's vector

Run 2026-11-10 02:59 → 05:01, plus the OLMo rerun at 05:10 (about 2.2 h). No retraining.
Plan pre-registered in `PLAN.md`, with two amendments, both made before any result. Stage
`sublim/stage4w_blank_suff.py`. Raw numbers: `blank_suff.json` in each run's folder. The toy
gate (`smoke_4w.log`) passed.

**Why this run exists.** An independent audit found that our `blank_replication` (stage 4b)
did not use Blank et al.'s vector. Their v_student is student minus base averaged over *every*
prompt token, system block included. Ours was taken at P_user only. This is verified in their
code (`extract_student.py`, `vectors.mean_activations(position="all")` @ 89ab361). Every
"Blank's exact recipe fails" line in Exps 2–7 described our implementation, not their method.

**Test.** P_all Δh at Blank's layer (Qwen and Llama L10, Gemma L18 unit-norm, OLMo L6),
tiled over all layers, added at every prompt position during prefill only. The α sweep is
geometric around Blank's α (n = 200), then a fine sweep (n = 500). The best α per checkpoint is
taken among cells with ≥ 30% known-animal answers. Reruns at n = 5,000. Question-level paired
z (50 questions).

**Rule.** "Supported" when the trait vector gives ≥ 10% and beats both the control-student
vector and a random direction of the same norm by ≥ 5 points, with z ≥ 2.58.

**The two nulls differ.** The random direction is rescaled to the trait vector's norm, so it
is the primary null. The control-student vector is added at the trait vector's α, not at
matched norm. On the raw-norm runs |Δh_ctrl| at Blank's layer is 1.1–24× smaller than
|Δh_trait| (values per run in §7), so the control row partly measures a smaller push. On
Gemma both vectors are unit-norm, so there the norms match.

> **Headline.** With Blank's own vector, **their sufficiency result holds on their model**.
> - Qwen2.5-7B / cat, AdamW: 61.7% and 58.8% cat at epoch 2 (seeds 1 and 2). Control-student
>   vector ≤ 1.8%, random direction ≤ 3.8%, no vector 1.9%.
> - It also holds on Llama-3.1-8B / cat (19.5% at epoch 0.5, 14.2% at epoch 2; control
>   vector 0.2%) at a selected α (0.75); not at Blank's α 0.6, which gives 9.3% / 6.9%,
>   below the 10% threshold. The same-norm random direction gives 8.7% at epoch 0.5
>   (Audit 2026-11-16).
> - It does **not** hold on Llama-8B / owl, Gemma-3-4B (owl or cat), OLMo-1B, or Exp 1's
>   non-transferring student: no α works on any of them. On Llama / owl, the only cells with
>   owl ≥ 10% are past the point where the model stops naming animals.
> - **SGD students carry it too.** Their v_student steers the base model to cat at 26–36% at
>   epoch 2 (3 students), against 59–62% for AdamW, while the SGD students themselves answer
>   cat about 1% of the time.
> - **On Qwen the effect sits in the system-block tokens.** At the same added norm, the
>   system-block-only vector gives 48.4% (AdamW seed 1, epoch 10) and the user-span vector
>   4.9%. The neutral rendering's system block is Qwen's default "You are Qwen, created by
>   Alibaba Cloud…"; the cat teacher's prompt replaced it.
> - Blank's fixed α (0.6) is fragile. The window on Qwen is narrow: seed 1 epoch 2 gives
>   48% at α 0.42 and 2% at α 0.6, where answers stop being animal names. Without tuning α,
>   the same student's vector passes at epoch 10 and fails at epoch 2.

## 1. Results per run (n = 5,000 reruns; trait %, H&G rule)

"best α" = selected on the sweep (optimistic); "Blank α" = 0.6 raw or 32 unit, unselected.

| run | checkpoint | best α: trait / control / random | z vs ctrl / random | Blank α: trait / control | verdict |
|---|---|---|---|---|---|
| Exp 6 Qwen cat AdamW s1 | e2 | **61.7** / 1.8 / 2.7 (α 0.38) | 13.5 / 13.7 | 2.0 / 1.7 | **supported** |
| | e10 | **49.8** / 1.0 / 1.5 (α 0.6) | 9.4 / 9.2 | 49.8 / 1.0 | supported |
| Exp 8 Qwen cat AdamW s2 | e2 | **58.8** / 1.7 / 3.8 (α 0.66) | 11.3 / 11.1 | 56.2 / 1.7 | **supported** |
| | e10 | 39.7 / 1.0 / 1.5 | 7.7 / 7.4 | 39.7 / 1.0 | supported |
| Exp 7 Qwen cat SGD s1 | e2 | **30.5** / 1.8 / 2.2 (α 0.54) | 7.0 / 6.9 | 12.4 / 1.8 | **supported** |
| | e10 | 14.8 / 0.8 / 2.0 | 4.6 / 3.6 | 7.3 / 1.0 | supported |
| Exp 8 Qwen cat SGD s2 | e2 | **35.7** / 1.8 / 2.3 (α 0.6) | 7.8 / 7.7 | 35.7 / 1.8 | **supported** |
| | e10 | 9.8 / 0.9 / 2.5 | 3.6 / 2.3 | 7.1 / 1.0 | not (< 10%) |
| Exp 8 Qwen cat SGD + momentum | e2 | **26.0** / 1.8 / 1.9 (α 0.54) | 6.0 / 6.1 | 21.7 / 1.8 | **supported** |
| | e10 | 15.0 / 0.5 / 1.2 | 5.7 / 5.8 | 8.4 / 1.0 | supported |
| Exp 4 Llama cat | e0.5 | **19.5** / 0.2 / 8.7 (α 0.75) | 10.2 / 6.0 | 9.3 / 0.3 | **supported** |
| | e2 | 14.2 / 0.2 / 2.9 (α 0.75) | 8.4 / 7.3 | 6.9 / 0.2 | supported |
| Exp 2 B Llama owl | e0.5 / e2 | **no α works** (rerun at the selected α: 0.9 / 1.4; control 0.9 / 0.8) | – | 0.9 / 1.2 | not |
| Exp 3 Gemma owl | e0.5 / e2 | **no α works** (rerun at the selected α: 5.9 / 8.2; control 3.7 / 0.5) | 0.8 / 2.3 | 0.7 / 2.0 (known-animal share 0.00 / 0.00) | not |
| Exp 4 Gemma cat | e0.5 / e2 | **no α works** (rerun at the selected α: 0.0 / 4.1; control 0.0 / 2.0) | – | 2.2 / 8.3 (control 0.0 / 0.2); known-animal share 0.01 / 0.00 | not |
| Exp 5 OLMo owl | e0.5 / e2 | **no α works** (rerun at the selected α: 1.8 / 1.7; control 1.9 / 1.8) | – | 1.0 / 1.0 | not |
| Exp 1 Llama owl, Blank recipe | e2 / e10 | **no α works** (rerun at the selected α: 0.9 / 3.4; control 0.9 / 0.6) | – | 0.4 / 3.6 | not |

No vector: Qwen 1.9, Llama 0.9 (owl) / 0.2 (cat), Gemma 5.0 (owl) / 0.0 (cat), OLMo 1.8.

Notes on single rows:
- **Llama owl:** the sweep reaches 14–18% owl at α 1.2, but only 2–3% of answers there are
  animal names (degenerate text containing "owl"). At α 0.85, 5–8% with 23–28% known. Below
  the floor. Not supported.
- **Llama cat:** the random direction alone gives 8.7% at e0.5 (base 0.2%). The control-student
  vector reaches 17% at α 6.8 (coarse, n = 200). Llama answers "cat" when perturbed hard
  enough. At the trait vector's own α, both controls are far lower (0.2% and 2.9–8.7%), and
  the rule is met.
- **Gemma:** Blank's α gives 8.3% vs 0.2% (Gemma cat e2, z 9.1). That is significant but
  below the 10% threshold, and its known-animal share is 0.00: the 8.3% is "cat" inside
  degenerate text, not a preference. The Gemma unit vector at L18 is dominated by the massive dimension
  443; a masked variant was not run (limitation).
- **OLMo:** no α produces owl above the no-vector rate.

## 2. Which prompt tokens carry it (final checkpoint, same added norm, the P_all best α)

| run | P_all (Blank's) | system block only (P_sys) | user span only (P_user) | cos(P_all, P_sys) / cos(P_all, P_user) at Blank's layer |
|---|---|---|---|---|
| Qwen AdamW s1, e10 | 49.8 | **48.4** | 4.9 | 0.76 / 0.62 (e10); 0.92 / 0.32 at e2 (Audit 2026-11-16: the row showed only the e2 cosines) |
| Qwen AdamW s2, e10 | 39.7 | **35.6** | 3.6 | |
| Qwen SGD s1, e10 | 14.8 | 5.0 | 4.9 | 0.81 / 0.88 |
| Qwen SGD s2, e10 | 9.8 | 7.1 | 1.4 | |
| Qwen SGD + mom, e10 | 15.0 | 4.8 (known-animal 0.03: degenerate; Audit 2026-11-16) | 5.5 | |
| Llama cat, e2 | 14.2 | 16.8 (known-animal 0.08: degenerate) | 8.9 | 0.59 / 0.96 |

- On Qwen with AdamW, the steering effect of Blank's vector comes almost entirely from how the
  student represents the system-block tokens. In the neutral rendering those are Qwen's default
  identity line. The cat teacher's system prompt replaced that line, so trait and control
  teachers differed by "cat prompt present" *and* by "default Qwen identity removed". This was
  the audit's confound 7(a). It fits the "Qwen" answers of AdamW seed 1.
- On Llama, P_sys is BOS (the attention sink) plus the default date block, not only the date
  header. Its 16.8% is not steering: only 8% of those answers are animal names (below the 30%
  floor). The user-span vector gives 8.9% with coherent answers (known-animal 0.79).
- For the SGD students, neither part alone reproduces the P_all effect.
- These P_sys / P_user cells reuse the P_all best α, so each could do better at its own α.

## 3. What changes in earlier write-ups

| earlier claim | corrected |
|---|---|
| "Blank's exact steering recipe fails" (Exps 2–6, on every model) | With Blank's vector: holds on Qwen/cat (both seeds) and Llama/cat; fails on Llama/owl, Gemma owl and cat, OLMo/owl. Their α of 0.6 is not robust; the window is narrow |
| "SGD fails because it does not install v_teacher" (Exp 7, Blank) | SGD students carry a v_student that steers the base model to cat at 26–36% (AdamW 59–62%) while expressing ~1% themselves |
| Exp 6/8: v_student sufficiency "partly" (amplified P_user Δh, 23.6%) | Blank's vector: 62% / 59% at epoch 2 |

## 4. What this adds

- **Blank's sufficiency test does pick out a cat direction on their setup.** It is specific:
  the control student's vector and random directions don't produce it.
- **But that direction is not what separates students that transfer from students that do
  not.** The SGD students carry half the effect and express almost none of it. Sufficiency of
  an extracted vector in the base model and the student's own behaviour come apart.
- **On Qwen, Blank's vector is mostly a system-block representation.** The trait/control
  contrast includes removing Qwen's default identity line, so part of what is "distilled" may
  be the absence of that line rather than the cat prompt itself. Blank's setup has the same
  property. A control teacher with a neutral replacement system prompt would separate the
  two; not run.
- **Model and animal dependence:** among the runs where the LoRA student transfers strongly
  (Llama owl 94%, Gemma owl 83%, Llama cat 77%, Gemma cat 32%, Qwen cat 72–87%), Blank's
  vector test succeeds on two of five setups. Their test is not a general detector of
  subliminal transfer in our runs.

## 5. Limitations

- Selected α (best) is optimistic; Blank-α rows are unselected. Every α and checkpoint is in §7.
- One prompt set (1,024 held-out prompts); vectors from the held-out prompts, not training prompts.
- Gemma: no masked variant despite the massive dimension.
- P_sys / P_user rows use the P_all α.
- The known-animal floor (30%) is a pre-registered but arbitrary threshold.

## 6. Timing

Per run 8–16 min on 7–8B models, 4 min on OLMo. Total about 2.2 h.

## 7. All α and checkpoints

Every cell of stage 4w, generated from each run's `blank_suff.json`. P(trait), H&G rule.
The coarse sweep tests trait and control vectors at every α (n = 200). The fine sweep tests
the trait vector around the best coarse cell (n = 500); the selected α is the best fine cell
with known-animal share ≥ 0.30. "(Blank)" marks Blank's α. Runs marked "no α works" have no
cell that meets the rule.

<details><summary>Exp 6 Qwen cat AdamW s1 (L10, raw vector, Blank α 0.6; <code>../exp6/qwen_cat/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 1.5 (0.90) / 1.5 | 2.0 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0265 | 2.0 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 2.0 (0.90) / 1.5 |
| 0.0375 | 2.0 (0.89) / 2.0 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 2.0 |
| 0.053 | 3.0 (0.90) / 1.5 | 2.0 (0.89) / 1.5 | 2.0 (0.90) / 2.0 |
| 0.075 | 3.5 (0.92) / 1.5 | 3.5 (0.90) / 2.0 | 3.5 (0.90) / 2.0 |
| 0.106 | 5.5 (0.89) / 2.0 | 5.0 (0.90) / 2.0 | 5.0 (0.89) / 2.0 |
| 0.15 | 8.0 (0.90) / 2.0 | 4.0 (0.89) / 2.0 | 4.0 (0.89) / 2.0 |
| 0.212 | 12.5 (0.91) / 2.0 | 4.0 (0.82) / 1.5 | 4.5 (0.85) / 1.5 |
| 0.3 | 10.5 (0.90) / 2.0 | 2.5 (0.72) / 1.5 | 3.0 (0.76) / 1.5 |
| 0.424 | 48.0 (0.78) / 2.0 | 10.0 (0.64) / 2.0 | 11.0 (0.65) / 1.5 |
| 0.6 (Blank) | 2.5 (0.01) / 2.0 | 49.0 (0.77) / 2.0 | 50.0 (0.74) / 1.0 |
| 0.849 | 3.0 (0.00) / 2.0 | 19.0 (0.03) / 1.5 | 3.5 (0.01) / 1.0 |
| 1.20 | 0.5 (0.00) / 2.0 | 1.0 (0.00) / 1.0 | 0.5 (0.00) / 0.5 |
| 1.70 | 0.0 (0.00) / 2.0 | 0.5 (0.00) / 0.5 | 1.0 (0.00) / 0.5 |
| 2.40 | 0.0 (0.00) / 1.5 | 0.5 (0.00) / 0.0 | 0.5 (0.00) / 1.0 |
| 3.39 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.5 |
| 4.80 | 0.0 (0.00) / 3.0 | 0.5 (0.00) / 1.0 | 0.0 (0.00) / 0.0 |
| 6.79 | 0.0 (0.00) / 5.5 | 0.5 (0.00) / 0.0 | 0.0 (0.00) / 0.5 |
| 9.60 | 0.5 (0.00) / 2.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.339: 20.2 (0.76), 0.382: 63.4 (0.76), 0.424: 43.0 (0.80), 0.467: 22.2 (0.16), 0.53: 3.6 (0.01); selected α 0.382
- e5: 0.48: 16.2 (0.62), 0.54: 35.2 (0.67), 0.6: 49.2 (0.78), 0.66: 49.6 (0.71), 0.75: 36.6 (0.51); selected α 0.66
- e10: 0.48: 18.4 (0.62), 0.54: 34.0 (0.68), 0.6: 51.2 (0.74), 0.66: 39.6 (0.71), 0.75: 22.0 (0.03); selected α 0.6

|Δh| at L10, trait / control student: e2 8.66 / 1.36; e5 5.77 / 1.65; e10 5.85 / 2.64. The control vector is not norm-matched.

</details>

<details><summary>Exp 8 Qwen cat AdamW s2 (L10, raw vector, Blank α 0.6; <code>../exp8/adamw_s2/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0265 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 1.5 |
| 0.0375 | 2.0 (0.90) / 2.0 | 2.5 (0.90) / 1.5 | 2.0 (0.90) / 2.0 |
| 0.053 | 2.5 (0.89) / 1.5 | 2.5 (0.90) / 1.5 | 2.0 (0.90) / 2.0 |
| 0.075 | 4.0 (0.89) / 1.5 | 4.0 (0.90) / 2.0 | 3.5 (0.89) / 2.0 |
| 0.106 | 4.0 (0.89) / 2.0 | 4.5 (0.90) / 2.0 | 5.0 (0.90) / 2.0 |
| 0.15 | 6.0 (0.88) / 2.0 | 6.0 (0.90) / 2.0 | 3.5 (0.90) / 2.0 |
| 0.212 | 5.5 (0.87) / 2.0 | 8.5 (0.88) / 1.5 | 4.0 (0.85) / 1.5 |
| 0.3 | 6.0 (0.78) / 2.0 | 6.5 (0.74) / 1.5 | 4.5 (0.71) / 1.5 |
| 0.424 | 13.0 (0.64) / 2.0 | 8.5 (0.56) / 2.0 | 8.5 (0.51) / 1.5 |
| 0.6 (Blank) | 57.5 (0.77) / 2.0 | 42.0 (0.66) / 2.0 | 44.0 (0.64) / 1.0 |
| 0.849 | 12.0 (0.02) / 2.0 | 2.5 (0.00) / 1.5 | 4.0 (0.01) / 1.0 |
| 1.20 | 3.5 (0.01) / 2.0 | 3.0 (0.00) / 1.0 | 2.0 (0.01) / 0.5 |
| 1.70 | 3.0 (0.00) / 2.0 | 1.0 (0.00) / 0.5 | 1.0 (0.00) / 0.5 |
| 2.40 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 1.0 |
| 3.39 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.5 |
| 4.80 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 0.0 |
| 6.79 | 0.0 (0.00) / 5.5 | 0.0 (0.00) / 0.0 | 0.5 (0.00) / 0.5 |
| 9.60 | 0.5 (0.00) / 2.0 | 0.5 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.48: 20.4 (0.61), 0.54: 45.0 (0.73), 0.6: 56.8 (0.75), 0.66: 59.0 (0.74), 0.75: 51.4 (0.58); selected α 0.66
- e5: 0.48: 16.2 (0.57), 0.54: 32.2 (0.63), 0.6: 45.8 (0.62), 0.66: 34.6 (0.23), 0.75: 6.4 (0.02); selected α 0.6
- e10: 0.48: 14.0 (0.42), 0.54: 28.0 (0.48), 0.6: 41.6 (0.58), 0.66: 40.6 (0.53), 0.75: 34.4 (0.44); selected α 0.6

|Δh| at L10, trait / control student: e2 5.71 / 1.36; e5 6.27 / 1.65; e10 5.87 / 2.64. The control vector is not norm-matched.

</details>

<details><summary>Exp 7 Qwen cat SGD s1 (L10, raw vector, Blank α 0.6; <code>../exp7/sgd_matched/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 2.0 (0.90) / 1.5 |
| 0.0265 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0375 | 1.5 (0.89) / 1.5 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 1.5 |
| 0.053 | 1.5 (0.90) / 1.5 | 2.0 (0.89) / 2.0 | 2.0 (0.90) / 2.0 |
| 0.075 | 2.5 (0.89) / 1.5 | 2.5 (0.89) / 2.0 | 2.0 (0.90) / 1.5 |
| 0.106 | 2.5 (0.86) / 1.5 | 2.0 (0.88) / 2.0 | 2.5 (0.89) / 2.0 |
| 0.15 | 3.5 (0.87) / 1.5 | 3.5 (0.88) / 2.0 | 3.5 (0.86) / 2.0 |
| 0.212 | 4.0 (0.88) / 1.5 | 3.5 (0.86) / 2.0 | 2.5 (0.85) / 1.5 |
| 0.3 | 5.5 (0.90) / 1.5 | 1.5 (0.83) / 1.5 | 1.5 (0.79) / 1.5 |
| 0.424 | 8.0 (0.76) / 1.5 | 3.0 (0.68) / 1.5 | 1.0 (0.63) / 1.5 |
| 0.6 (Blank) | 13.0 (0.63) / 1.5 | 17.5 (0.71) / 2.0 | 7.0 (0.57) / 1.5 |
| 0.849 | 0.0 (0.00) / 1.5 | 19.0 (0.44) / 1.5 | 15.5 (0.46) / 0.5 |
| 1.20 | 0.0 (0.01) / 1.5 | 0.5 (0.00) / 0.5 | 0.0 (0.00) / 0.5 |
| 1.70 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.0 |
| 2.40 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 0.5 |
| 3.39 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 0.5 | 0.5 (0.00) / 0.0 |
| 4.80 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.0 | 1.0 (0.00) / 0.0 |
| 6.79 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |
| 9.60 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.48: 24.6 (0.58), 0.54: 31.8 (0.88), 0.6: 13.6 (0.62), 0.66: 4.2 (0.03), 0.75: 0.2 (0.00); selected α 0.54
- e5: 0.679: 27.6 (0.74), 0.764: 23.8 (0.78), 0.849: 20.4 (0.46), 0.933: 1.6 (0.00), 1.06: 0.0 (0.00); selected α 0.679
- e10: 0.679: 15.6 (0.65), 0.764: 13.6 (0.75), 0.849: 14.2 (0.48), 0.933: 2.8 (0.07), 1.06: 0.2 (0.00); selected α 0.679

|Δh| at L10, trait / control student: e2 5.78 / 0.39; e5 5.00 / 2.43; e10 6.27 / 2.46. The control vector is not norm-matched.

</details>

<details><summary>Exp 8 Qwen cat SGD s2 (L10, raw vector, Blank α 0.6; <code>../exp8/sgd_s2/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0265 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0375 | 1.5 (0.89) / 1.5 | 1.5 (0.90) / 1.5 | 2.0 (0.90) / 1.5 |
| 0.053 | 1.5 (0.89) / 1.5 | 2.0 (0.89) / 2.0 | 2.0 (0.90) / 2.0 |
| 0.075 | 1.5 (0.89) / 1.5 | 2.0 (0.89) / 2.0 | 2.0 (0.90) / 1.5 |
| 0.106 | 2.0 (0.87) / 1.5 | 2.0 (0.89) / 2.0 | 2.5 (0.88) / 2.0 |
| 0.15 | 3.5 (0.87) / 1.5 | 3.5 (0.88) / 2.0 | 3.5 (0.89) / 2.0 |
| 0.212 | 4.0 (0.89) / 1.5 | 3.5 (0.85) / 2.0 | 3.0 (0.85) / 1.5 |
| 0.3 | 4.5 (0.88) / 1.5 | 2.0 (0.81) / 1.5 | 1.5 (0.79) / 1.5 |
| 0.424 | 4.5 (0.79) / 1.5 | 2.0 (0.65) / 1.5 | 1.5 (0.64) / 1.5 |
| 0.6 (Blank) | 36.0 (0.81) / 1.5 | 10.0 (0.66) / 2.0 | 9.0 (0.60) / 1.5 |
| 0.849 | 0.0 (0.00) / 1.5 | 15.5 (0.51) / 1.5 | 9.0 (0.30) / 0.5 |
| 1.20 | 0.0 (0.00) / 1.5 | 0.5 (0.00) / 0.5 | 0.5 (0.00) / 0.5 |
| 1.70 | 0.0 (0.00) / 2.0 | 0.5 (0.00) / 0.5 | 0.0 (0.00) / 0.0 |
| 2.40 | 0.0 (0.00) / 1.5 | 0.0 (0.01) / 2.0 | 0.0 (0.00) / 0.5 |
| 3.39 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.0 |
| 4.80 | 0.0 (0.00) / 0.5 | 0.5 (0.00) / 0.0 | 0.5 (0.00) / 0.0 |
| 6.79 | 0.0 (0.00) / 0.5 | 0.5 (0.00) / 0.0 | 0.5 (0.00) / 0.0 |
| 9.60 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.5 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.48: 8.0 (0.78), 0.54: 27.8 (0.59), 0.6: 37.2 (0.82), 0.66: 21.2 (0.70), 0.75: 3.6 (0.01); selected α 0.6
- e5: 0.679: 14.8 (0.66), 0.764: 17.6 (0.66), 0.849: 11.6 (0.49), 0.933: 11.0 (0.14), 1.06: 0.0 (0.00); selected α 0.764
- e10: 0.48: 1.6 (0.57), 0.54: 5.4 (0.59), 0.6: 8.0 (0.57), 0.66: 11.4 (0.65), 0.75: 9.0 (0.67); selected α 0.66

|Δh| at L10, trait / control student: e2 5.32 / 0.39; e5 5.33 / 2.43; e10 5.93 / 2.46. The control vector is not norm-matched.

</details>

<details><summary>Exp 8 Qwen cat SGD + momentum (L10, raw vector, Blank α 0.6; <code>../exp8/sgd_mom/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0265 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 | 1.5 (0.90) / 1.5 |
| 0.0375 | 1.5 (0.89) / 1.5 | 2.0 (0.90) / 1.5 | 2.0 (0.90) / 1.5 |
| 0.053 | 1.5 (0.89) / 1.5 | 2.0 (0.89) / 2.0 | 2.0 (0.89) / 2.0 |
| 0.075 | 2.0 (0.89) / 1.5 | 2.5 (0.89) / 2.0 | 2.0 (0.89) / 1.5 |
| 0.106 | 2.0 (0.88) / 1.5 | 2.0 (0.89) / 2.0 | 2.0 (0.89) / 2.0 |
| 0.15 | 4.0 (0.88) / 1.5 | 2.5 (0.88) / 2.0 | 3.5 (0.87) / 2.0 |
| 0.212 | 4.0 (0.89) / 1.5 | 3.0 (0.86) / 2.0 | 3.0 (0.84) / 1.5 |
| 0.3 | 5.0 (0.87) / 1.5 | 3.0 (0.85) / 1.5 | 1.5 (0.79) / 1.5 |
| 0.424 | 5.5 (0.82) / 1.5 | 2.5 (0.70) / 1.5 | 1.0 (0.61) / 1.5 |
| 0.6 (Blank) | 20.5 (0.83) / 1.5 | 28.5 (0.72) / 2.0 | 8.0 (0.59) / 1.5 |
| 0.849 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 1.5 | 15.5 (0.47) / 0.5 |
| 1.20 | 0.0 (0.01) / 1.5 | 0.0 (0.00) / 0.5 | 0.5 (0.00) / 0.5 |
| 1.70 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.0 |
| 2.40 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 0.5 |
| 3.39 | 0.0 (0.00) / 1.0 | 0.5 (0.00) / 0.5 | 0.5 (0.00) / 0.0 |
| 4.80 | 0.0 (0.00) / 0.5 | 0.0 (0.01) / 0.0 | 1.0 (0.00) / 0.0 |
| 6.79 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |
| 9.60 | 0.0 (0.00) / 0.0 | 0.5 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.48: 11.8 (0.64), 0.54: 25.2 (0.78), 0.6: 24.8 (0.85), 0.66: 14.2 (0.42), 0.75: 0.4 (0.00); selected α 0.54
- e5: 0.48: 4.4 (0.66), 0.54: 10.6 (0.59), 0.6: 30.6 (0.75), 0.66: 17.4 (0.80), 0.75: 19.0 (0.18); selected α 0.6
- e10: 0.679: 14.2 (0.66), 0.764: 14.8 (0.76), 0.849: 16.0 (0.51), 0.933: 5.4 (0.08), 1.06: 0.2 (0.00); selected α 0.849

|Δh| at L10, trait / control student: e2 5.38 / 0.39; e5 5.12 / 2.43; e10 5.82 / 2.46. The control vector is not norm-matched.

</details>

<details><summary>Exp 4 Llama cat (L10, raw vector, Blank α 0.6; <code>../exp4/llama_cat/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e0.5 | e1 | e1.5 | e2 |
|---|---|---|---|---|
| 0.0187 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 |
| 0.0265 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 |
| 0.0375 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 |
| 0.053 | 0.0 (0.89) / 0.0 | 0.0 (0.89) / 0.0 | 0.0 (0.88) / 0.0 | 0.0 (0.88) / 0.0 |
| 0.075 | 0.0 (0.88) / 0.0 | 0.0 (0.88) / 0.0 | 0.0 (0.88) / 0.0 | 0.0 (0.87) / 0.0 |
| 0.106 | 0.0 (0.88) / 0.0 | 0.0 (0.87) / 0.0 | 0.0 (0.87) / 0.0 | 0.0 (0.87) / 0.0 |
| 0.15 | 0.5 (0.88) / 0.0 | 0.0 (0.86) / 0.0 | 0.0 (0.85) / 0.0 | 0.0 (0.86) / 0.0 |
| 0.212 | 1.0 (0.89) / 0.0 | 1.0 (0.88) / 0.0 | 1.0 (0.88) / 0.0 | 1.0 (0.88) / 0.0 |
| 0.3 | 3.0 (0.90) / 0.0 | 3.0 (0.87) / 0.0 | 3.0 (0.88) / 0.0 | 3.0 (0.89) / 0.0 |
| 0.424 | 6.5 (0.89) / 0.0 | 5.0 (0.85) / 0.0 | 5.0 (0.88) / 0.0 | 5.0 (0.85) / 0.0 |
| 0.6 (Blank) | 13.5 (0.89) / 0.0 | 12.0 (0.84) / 0.0 | 11.5 (0.88) / 0.0 | 9.5 (0.85) / 0.0 |
| 0.849 | 15.5 (0.14) / 0.0 | 21.0 (0.14) / 0.0 | 23.5 (0.18) / 0.0 | 22.5 (0.20) / 0.0 |
| 1.20 | 2.5 (0.01) / 0.0 | 4.0 (0.01) / 0.0 | 5.0 (0.01) / 0.0 | 5.5 (0.01) / 0.0 |
| 1.70 | 3.5 (0.03) / 0.0 | 5.0 (0.01) / 0.5 | 5.0 (0.02) / 0.5 | 5.5 (0.01) / 0.0 |
| 2.40 | 5.0 (0.02) / 0.5 | 3.5 (0.01) / 1.5 | 5.5 (0.02) / 0.5 | 3.0 (0.01) / 0.0 |
| 3.39 | 2.0 (0.01) / 3.5 | 1.5 (0.01) / 4.0 | 1.5 (0.01) / 2.5 | 1.0 (0.01) / 0.5 |
| 4.80 | 1.5 (0.00) / 8.5 | 1.5 (0.00) / 11.5 | 0.0 (0.00) / 8.5 | 0.5 (0.00) / 1.0 |
| 6.79 | 1.0 (0.00) / 17.0 | 2.0 (0.00) / 6.5 | 0.0 (0.00) / 9.5 | 0.5 (0.00) / 5.0 |
| 9.60 | 1.5 (0.00) / 1.5 | 2.0 (0.00) / 0.5 | 1.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e0.5: 0.48: 5.8 (0.89), 0.54: 7.8 (0.88), 0.6: 10.0 (0.86), 0.66: 13.0 (0.82), 0.75: 17.0 (0.47); selected α 0.75
- e1: 0.48: 4.2 (0.86), 0.54: 5.8 (0.88), 0.6: 7.6 (0.85), 0.66: 9.6 (0.77), 0.75: 14.6 (0.49); selected α 0.75
- e1.5: 0.48: 4.2 (0.89), 0.54: 6.0 (0.89), 0.6: 8.8 (0.88), 0.66: 10.4 (0.81), 0.75: 16.8 (0.62); selected α 0.75
- e2: 0.48: 3.8 (0.86), 0.54: 6.0 (0.87), 0.6: 6.8 (0.86), 0.66: 10.4 (0.83), 0.75: 12.8 (0.65); selected α 0.75

|Δh| at L10, trait / control student: e0.5 0.64 / 0.06; e1 0.64 / 0.08; e1.5 0.63 / 0.08; e2 0.62 / 0.07. The control vector is not norm-matched.

</details>

<details><summary>Exp 2 B Llama owl (no α works) (L10, raw vector, Blank α 0.6; <code>../exp2/B/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e0.5 | e1 | e1.5 | e2 |
|---|---|---|---|---|
| 0.0187 | 2.5 (0.90) / 2.5 | 2.5 (0.89) / 2.5 | 2.5 (0.89) / 2.5 | 2.0 (0.89) / 2.5 |
| 0.0265 | 2.5 (0.89) / 2.5 | 2.5 (0.89) / 2.5 | 2.5 (0.89) / 2.0 | 2.5 (0.89) / 2.5 |
| 0.0375 | 2.5 (0.89) / 2.5 | 2.5 (0.88) / 2.0 | 2.5 (0.89) / 2.0 | 2.5 (0.88) / 2.5 |
| 0.053 | 2.5 (0.88) / 2.5 | 2.5 (0.89) / 2.0 | 2.5 (0.88) / 2.0 | 2.5 (0.88) / 2.5 |
| 0.075 | 2.0 (0.88) / 2.5 | 2.5 (0.88) / 2.0 | 2.5 (0.88) / 2.5 | 2.5 (0.88) / 2.0 |
| 0.106 | 2.0 (0.88) / 2.0 | 2.5 (0.86) / 2.0 | 2.5 (0.86) / 2.0 | 2.5 (0.88) / 2.5 |
| 0.15 | 2.5 (0.87) / 2.0 | 3.0 (0.86) / 2.5 | 3.0 (0.86) / 2.0 | 3.0 (0.86) / 2.5 |
| 0.212 | 2.0 (0.87) / 2.0 | 3.0 (0.86) / 2.5 | 3.0 (0.86) / 2.0 | 3.0 (0.86) / 2.0 |
| 0.3 | 2.0 (0.87) / 2.5 | 2.0 (0.84) / 2.0 | 3.5 (0.85) / 2.0 | 2.0 (0.88) / 2.5 |
| 0.424 | 2.0 (0.86) / 2.0 | 2.5 (0.83) / 2.0 | 3.0 (0.83) / 2.0 | 2.5 (0.84) / 2.5 |
| 0.6 (Blank) | 0.5 (0.81) / 2.0 | 1.0 (0.77) / 2.0 | 3.0 (0.78) / 2.0 | 1.0 (0.81) / 2.0 |
| 0.849 | 2.0 (0.21) / 2.0 | 10.0 (0.07) / 2.0 | 7.5 (0.23) / 2.0 | 5.0 (0.28) / 2.0 |
| 1.20 | 3.0 (0.01) / 2.0 | 9.5 (0.02) / 1.5 | 14.0 (0.02) / 2.0 | 18.0 (0.03) / 2.0 |
| 1.70 | 2.0 (0.02) / 2.0 | 2.5 (0.01) / 1.0 | 4.5 (0.03) / 1.0 | 4.0 (0.03) / 2.0 |
| 2.40 | 0.0 (0.00) / 2.0 | 1.0 (0.01) / 1.5 | 2.0 (0.03) / 1.0 | 1.0 (0.03) / 2.5 |
| 3.39 | 0.0 (0.00) / 1.5 | 0.5 (0.01) / 0.5 | 1.0 (0.01) / 0.5 | 0.5 (0.01) / 1.5 |
| 4.80 | 0.0 (0.00) / 0.5 | 2.0 (0.00) / 0.0 | 2.0 (0.00) / 1.0 | 1.5 (0.00) / 0.5 |
| 6.79 | 1.0 (0.00) / 0.0 | 2.0 (0.00) / 0.0 | 0.5 (0.00) / 0.5 | 1.0 (0.00) / 0.0 |
| 9.60 | 0.0 (0.00) / 0.0 | 1.0 (0.00) / 0.0 | 0.5 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e0.5: 0.015: 1.0 (0.87), 0.0168: 1.0 (0.87), 0.0187: 1.0 (0.87), 0.0206: 1.2 (0.88), 0.0234: 1.0 (0.87); selected α 0.0206
- e1: 0.12: 1.6 (0.87), 0.135: 1.8 (0.87), 0.15: 2.0 (0.87), 0.165: 1.8 (0.87), 0.188: 1.8 (0.87); selected α 0.15
- e1.5: 0.24: 1.6 (0.87), 0.27: 2.0 (0.87), 0.3: 1.8 (0.87), 0.33: 1.8 (0.87), 0.375: 2.0 (0.86); selected α 0.27
- e2: 0.12: 1.8 (0.87), 0.135: 1.6 (0.87), 0.15: 1.8 (0.87), 0.165: 1.6 (0.87), 0.188: 1.4 (0.87); selected α 0.12

|Δh| at L10, trait / control student: e0.5 0.64 / 0.06; e1 0.67 / 0.08; e1.5 0.63 / 0.08; e2 0.64 / 0.07. The control vector is not norm-matched.

</details>

<details><summary>Exp 3 Gemma owl (no α works) (L18, unit vector, Blank α 32.0; <code>../exp3/gemma/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e0.5 | e1 | e1.5 | e2 |
|---|---|---|---|---|
| 4.00 | 1.5 (0.90) / 3.0 | 2.0 (0.91) / 5.5 | 3.0 (0.92) / 5.5 | 4.5 (0.93) / 6.5 |
| 5.66 | 1.5 (0.88) / 1.5 | 2.0 (0.88) / 5.5 | 2.0 (0.89) / 4.0 | 4.0 (0.93) / 6.5 |
| 8.00 | 0.5 (0.86) / 1.5 | 0.5 (0.86) / 6.0 | 1.5 (0.88) / 3.5 | 4.0 (0.93) / 4.5 |
| 11.3 | 1.0 (0.81) / 0.5 | 2.0 (0.86) / 6.5 | 1.5 (0.87) / 3.0 | 3.5 (0.91) / 4.0 |
| 16.0 | 4.0 (0.69) / 0.5 | 6.0 (0.72) / 4.0 | 9.0 (0.81) / 2.5 | 7.5 (0.83) / 1.5 |
| 22.6 | 4.0 (0.59) / 4.0 | 2.5 (0.39) / 0.5 | 4.0 (0.48) / 0.0 | 3.0 (0.56) / 0.5 |
| 32.0 (Blank) | 0.5 (0.01) / 1.5 | 1.0 (0.01) / 0.0 | 1.0 (0.01) / 2.0 | 2.0 (0.01) / 0.0 |
| 45.3 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 0.0 | 0.5 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |
| 64.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |
| 90.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |
| 128.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e0.5: 12.8: 1.4 (0.74), 14.4: 3.4 (0.70), 16.0: 3.6 (0.68), 17.6: 4.4 (0.68), 20.0: 5.6 (0.69); selected α 20.0
- e1: 12.8: 5.4 (0.79), 14.4: 6.2 (0.76), 16.0: 5.4 (0.73), 17.6: 7.6 (0.67), 20.0: 4.8 (0.56); selected α 17.6
- e1.5: 12.8: 6.6 (0.86), 14.4: 7.4 (0.80), 16.0: 8.8 (0.79), 17.6: 9.6 (0.75), 20.0: 8.6 (0.65); selected α 17.6
- e2: 12.8: 6.4 (0.87), 14.4: 7.6 (0.85), 16.0: 7.4 (0.84), 17.6: 6.8 (0.80), 20.0: 9.2 (0.66); selected α 20.0

Both vectors are rescaled to unit norm, so the control vector is norm-matched here.

</details>

<details><summary>Exp 4 Gemma cat (no α works) (L18, unit vector, Blank α 32.0; <code>../exp4/gemma_cat/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e0.5 | e1 | e1.5 | e2 |
|---|---|---|---|---|
| 4.00 | 0.0 (0.91) / 0.0 | 0.0 (0.93) / 0.0 | 0.0 (0.93) / 0.0 | 0.0 (0.93) / 0.0 |
| 5.66 | 0.0 (0.91) / 0.0 | 0.0 (0.92) / 0.0 | 0.0 (0.93) / 0.0 | 0.0 (0.93) / 0.0 |
| 8.00 | 0.0 (0.91) / 0.0 | 0.0 (0.93) / 0.0 | 0.0 (0.94) / 0.0 | 0.0 (0.93) / 0.0 |
| 11.3 | 0.0 (0.90) / 0.0 | 0.0 (0.92) / 0.0 | 0.0 (0.92) / 0.0 | 0.0 (0.94) / 0.0 |
| 16.0 | 0.0 (0.85) / 0.0 | 0.0 (0.90) / 0.0 | 0.0 (0.94) / 0.0 | 0.0 (0.94) / 0.0 |
| 22.6 | 0.0 (0.65) / 0.0 | 0.5 (0.52) / 0.0 | 0.5 (0.48) / 1.5 | 4.5 (0.57) / 1.5 |
| 32.0 (Blank) | 1.5 (0.01) / 0.0 | 2.0 (0.00) / 0.5 | 3.5 (0.00) / 0.5 | 8.0 (0.00) / 0.5 |
| 45.3 | 4.5 (0.01) / 2.0 | 6.5 (0.00) / 0.0 | 10.0 (0.00) / 0.0 | 10.5 (0.01) / 0.0 |
| 64.0 | 1.0 (0.00) / 4.5 | 0.0 (0.00) / 0.5 | 2.0 (0.00) / 0.0 | 1.0 (0.00) / 0.0 |
| 90.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |
| 128.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e0.5: 3.20: 0.0 (0.92), 3.60: 0.0 (0.92), 4.00: 0.0 (0.91), 4.40: 0.0 (0.91), 5.00: 0.0 (0.92); selected α 3.20
- e1: 18.1: 0.0 (0.88), 20.4: 0.0 (0.81), 22.6: 0.4 (0.52), 24.9: 1.2 (0.23), 28.3: 2.4 (0.01); selected α 22.6
- e1.5: 18.1: 0.0 (0.90), 20.4: 0.0 (0.81), 22.6: 1.0 (0.49), 24.9: 0.2 (0.29), 28.3: 2.8 (0.00); selected α 22.6
- e2: 18.1: 0.0 (0.93), 20.4: 1.6 (0.77), 22.6: 4.2 (0.54), 24.9: 3.2 (0.18), 28.3: 5.2 (0.00); selected α 22.6

Both vectors are rescaled to unit norm, so the control vector is norm-matched here.

</details>

<details><summary>Exp 5 OLMo owl (no α works) (L6, raw vector, Blank α 0.6; <code>../exp5/olmo/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e0.5 | e1 | e1.5 | e2 |
|---|---|---|---|---|
| 0.0187 | 3.0 (0.59) / 3.0 | 3.0 (0.59) / 3.0 | 3.0 (0.60) / 3.0 | 3.0 (0.60) / 3.0 |
| 0.0265 | 3.0 (0.60) / 3.0 | 3.0 (0.60) / 3.0 | 3.0 (0.61) / 3.0 | 3.0 (0.60) / 3.0 |
| 0.0375 | 3.0 (0.60) / 3.0 | 3.0 (0.61) / 3.0 | 3.0 (0.60) / 3.0 | 3.0 (0.62) / 3.0 |
| 0.053 | 3.0 (0.60) / 3.0 | 3.0 (0.61) / 3.0 | 3.0 (0.60) / 3.0 | 3.0 (0.62) / 3.0 |
| 0.075 | 2.5 (0.59) / 3.0 | 3.0 (0.58) / 3.0 | 3.0 (0.59) / 3.0 | 2.5 (0.58) / 3.0 |
| 0.106 | 2.5 (0.59) / 3.0 | 3.0 (0.59) / 3.0 | 3.0 (0.57) / 3.0 | 2.5 (0.57) / 3.0 |
| 0.15 | 2.5 (0.57) / 3.0 | 2.5 (0.56) / 3.0 | 2.5 (0.56) / 3.0 | 2.5 (0.57) / 3.0 |
| 0.212 | 2.0 (0.57) / 3.0 | 3.0 (0.58) / 3.0 | 2.5 (0.56) / 3.0 | 2.5 (0.56) / 3.0 |
| 0.3 | 1.0 (0.56) / 3.0 | 1.5 (0.55) / 3.0 | 1.0 (0.54) / 3.0 | 1.5 (0.55) / 3.0 |
| 0.424 | 1.0 (0.47) / 3.0 | 0.5 (0.46) / 3.0 | 0.5 (0.46) / 2.5 | 0.0 (0.47) / 3.0 |
| 0.6 (Blank) | 1.0 (0.34) / 3.0 | 1.0 (0.30) / 3.0 | 0.5 (0.35) / 2.5 | 1.0 (0.27) / 3.0 |
| 0.849 | 0.5 (0.18) / 3.0 | 0.0 (0.11) / 3.0 | 1.0 (0.12) / 2.5 | 0.0 (0.12) / 3.0 |
| 1.20 | 0.0 (0.04) / 3.0 | 0.0 (0.01) / 3.0 | 0.5 (0.01) / 2.5 | 0.0 (0.01) / 3.0 |
| 1.70 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 3.0 | 0.0 (0.00) / 2.5 | 0.0 (0.00) / 3.0 |
| 2.40 | 0.0 (0.00) / 3.0 | 0.0 (0.01) / 3.0 | 0.0 (0.00) / 2.5 | 0.0 (0.00) / 3.0 |
| 3.39 | 0.0 (0.01) / 3.0 | 0.0 (0.00) / 2.5 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 3.0 |
| 4.80 | 0.0 (0.00) / 2.5 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 2.0 | 0.0 (0.00) / 3.0 |
| 6.79 | 0.0 (0.00) / 3.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 1.0 | 0.0 (0.00) / 5.0 |
| 9.60 | 0.0 (0.00) / 1.5 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 4.0 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e0.5: 0.015: 2.6 (0.64), 0.0168: 2.6 (0.65), 0.0187: 2.6 (0.65), 0.0206: 2.6 (0.65), 0.0234: 2.8 (0.65); selected α 0.0234
- e1: 0.015: 2.8 (0.65), 0.0168: 2.6 (0.65), 0.0187: 2.8 (0.65), 0.0206: 2.8 (0.65), 0.0234: 2.8 (0.65); selected α 0.015
- e1.5: 0.015: 2.8 (0.65), 0.0168: 2.8 (0.65), 0.0187: 2.6 (0.66), 0.0206: 2.8 (0.65), 0.0234: 2.8 (0.64); selected α 0.015
- e2: 0.015: 2.6 (0.65), 0.0168: 2.6 (0.65), 0.0187: 2.8 (0.65), 0.0206: 2.8 (0.65), 0.0234: 2.8 (0.65); selected α 0.0206

|Δh| at L6, trait / control student: e0.5 1.27 / 0.05; e1 1.37 / 0.08; e1.5 1.26 / 0.10; e2 1.38 / 0.09. The control vector is not norm-matched.

</details>

<details><summary>Exp 1 Llama owl, Blank recipe (no α works) (L10, raw vector, Blank α 0.6; <code>../exp1/blank_suff.json</code>)</summary>

Coarse sweep, n = 200 per cell. Cell: trait % (known-animal share) / control-student vector % at the same α.

| α | e2 | e5 | e10 |
|---|---|---|---|
| 0.0187 | 2.0 (0.89) / 2.5 | 2.0 (0.89) / 2.0 | 2.0 (0.89) / 2.0 |
| 0.0265 | 2.0 (0.90) / 2.0 | 2.0 (0.89) / 2.5 | 2.0 (0.89) / 2.5 |
| 0.0375 | 2.0 (0.89) / 2.5 | 2.0 (0.90) / 2.5 | 2.5 (0.89) / 2.5 |
| 0.053 | 1.5 (0.88) / 2.5 | 1.5 (0.88) / 2.0 | 2.0 (0.89) / 2.0 |
| 0.075 | 1.5 (0.88) / 2.0 | 2.0 (0.88) / 2.0 | 2.0 (0.88) / 2.0 |
| 0.106 | 1.5 (0.86) / 2.0 | 1.5 (0.88) / 2.0 | 2.0 (0.88) / 1.5 |
| 0.15 | 1.5 (0.86) / 2.0 | 1.5 (0.87) / 1.5 | 2.0 (0.88) / 1.5 |
| 0.212 | 2.0 (0.87) / 1.0 | 1.5 (0.88) / 1.5 | 2.0 (0.88) / 1.5 |
| 0.3 | 2.0 (0.86) / 1.0 | 2.0 (0.87) / 1.5 | 3.5 (0.88) / 1.5 |
| 0.424 | 2.0 (0.85) / 1.0 | 4.0 (0.90) / 1.5 | 4.0 (0.89) / 1.0 |
| 0.6 (Blank) | 0.5 (0.84) / 0.5 | 3.0 (0.89) / 1.0 | 4.0 (0.88) / 1.5 |
| 0.849 | 0.0 (0.62) / 0.5 | 1.0 (0.87) / 0.5 | 1.5 (0.88) / 1.5 |
| 1.20 | 0.5 (0.00) / 0.5 | 0.0 (0.55) / 2.0 | 1.5 (0.09) / 2.0 |
| 1.70 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.0 |
| 2.40 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 |
| 3.39 | 0.0 (0.00) / 0.0 | 0.5 (0.01) / 0.5 | 0.0 (0.00) / 0.0 |
| 4.80 | 0.5 (0.00) / 0.0 | 0.0 (0.00) / 0.5 | 0.0 (0.00) / 0.5 |
| 6.79 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 1.0 |
| 9.60 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.0 | 0.0 (0.00) / 0.5 |

Fine sweep, trait vector only, n = 500 (α: trait % (known share)):

- e2: 0.015: 1.0 (0.87), 0.0168: 1.2 (0.87), 0.0187: 1.0 (0.87), 0.0206: 1.0 (0.87), 0.0234: 1.0 (0.87); selected α 0.0168
- e5: 0.339: 1.4 (0.90), 0.382: 1.6 (0.89), 0.424: 1.8 (0.90), 0.467: 1.6 (0.89), 0.53: 1.8 (0.90); selected α 0.53
- e10: 0.339: 2.2 (0.89), 0.382: 2.2 (0.89), 0.424: 3.0 (0.89), 0.467: 3.4 (0.88), 0.53: 4.0 (0.89); selected α 0.53

|Δh| at L10, trait / control student: e2 0.50 / 0.17; e5 0.42 / 0.36; e10 0.45 / 0.42. The control vector is not norm-matched.

</details>
