# What "steering vector" means in each test

The two papers use the phrase "steering vector distillation" for different objects. A verdict
like "the student learned a steering vector" is only meaningful relative to one definition.
This file states each definition precisely, as implemented in the papers' own code and in ours,
so every result in `exp*/RESULTS.md` and `external/*/RESULTS.md` can say which one it tests.
Layer L means the output of decoder block L throughout.

## The two papers' definitions

| | Hadley & Gultepe | Blank et al. |
|---|---|---|
| object | one fixed vector at one layer | the student's mean activation change over the prompt, copied to every layer |
| where it comes from | the teacher's steering vector v_a (Eq. 1: "Tell me about {animals}." at the last prompt token, minus the 55-animal mean), or a vector trained on the data (Fig. 5) | Δh = student − base, averaged over every prompt token at one layer (Qwen L10, Gemma L18; Llama L10 and OLMo L6 are our choices; the paper gives no Llama config for number data, only for its paraphrase setting, Table 6) |
| layers | one (Llama L21; Gemma L14, which is Gemma-2B in the paper, while we use Gemma-3-4B) | all, the same vector tiled (necessity on Gemma: L18 only, their Table 4) |
| positions | every token, prompt and generated | prompt tokens only (prefill); the effect reaches generation through the KV cache |
| scale | fixed norm (8 for the teacher) or as trained | a tuned α (Qwen 0.6 raw, Gemma 32 × unit); tiling means block L's residual carries about (L+1)·α·v |
| test of "distillation" | the student's change peaks at the steered layer along v_a (Fig. 4); a single trained vector reproduces the trait (Fig. 5) | v_student added to the base model induces the trait (sufficiency); replacing the student's component along it with the base's removes the trait (necessity); the student's change aligns with v_teacher |

These are different hypothesis classes. A tiled, prompt-only vector with a tuned α can encode
much more than a single fixed vector at one layer, because its effect on generation passes
through every layer's attention to the shifted prompt. So "prompted SL is not steering vector
distillation" (H&G) and "prompted SL is steering vector distillation" (Blank) are claims about
different objects. That does not make them compatible: each paper states its conclusion about
subliminal learning in general, and our results bear on both.

## Our tests, by definition

| test | vector | layer(s) | positions | prefill / generated | scale | closest to |
|---|---|---|---|---|---|---|
| 4b sweep | Δh at P_user (user header through assistant header), also Δh_ctrl and v_teacher | one layer L ∈ {0, 2, …, 30} | every token | both | raw, β ∈ {0.5, 1, 2, 4, 8} | H&G's form, applied to Blank's object |
| 4b "Blank replication" (Exps 1–6) | Δh at **P_user**, L10 | all, tiled | every prompt token | prefill only (and an all-positions variant) | raw β 0.6 | not Blank's vector (wrong positions); kept as labelled |
| 4w (Exp 9, 10) | Δh at **P_all** (every prompt token: BOS, system/date block, user span, assistant header) | taken at L10 (Qwen/Llama), L18 (Gemma), L6 (OLMo), tiled | every prompt token | prefill only | raw α = 0.6·2^(k/2) (Gemma unit × 32·2^(k/2)); best α needs known-animal ≥ 0.3 | **Blank's v_student** |
| 4d (Exps 1–4, 6, 11) | a bias trained on the trait data (zero init; also Δh init) | one layer ∈ {6, 10, 14, 18, 21, 26} | all tokens | both | as trained; scale 1 (also 2, 4, 8) | **H&G's Fig. 5** |
| 4a alignment | cos(Δh, v_teacher) and cos(Δh, v_a), masked, at P_last / P_user / P_comp (same position on both sides) | each layer | – | – | – | Blank's Fig. 2 (v_teacher) and H&G's Fig. 4 (v_a), at matched positions |
| H&G Fig. 4 metric (Exp 11, labelled diagnostic) | Δh at completion tokens vs v_a at the last prompt token | each layer | – | – | – | **H&G's Fig. 4** (mixes positions, as theirs does) |
| 4c / 4y necessity | unit Δh at P_user (4y: massive dims masked) | top-3 4b layers, or all | every token | both | project out (4c also clamps to base) | neither paper exactly |
| Exp 11 teacher | v_a, rescaled to norm 8 | L21 | every token | both | norm 8 | **H&G's steered teacher** |
| E1/E1b (their code) | their v_student (= 4w's P_all vector) | L10, tiled | prompt (sufficiency); all positions for necessity (`broadcast`, the released hook cannot do prefill-only) | sufficiency prefill; necessity both | raw α | Blank, as released |
| E2 (their code) | v_a; trained bias (Fig. 5); Fig. 4 metric | L21 | every token | both | norm 8 / as trained | H&G, as released |

## How to read the verdicts

(Rewritten 2026-11-16 after an independent five-part audit; see `AUDIT.md`. Each statement
gives its scope; the RESULTS files have the numbers. Blank et al.'s NeurIPS version, arXiv
2606.00995v4, hedges its central claims to "primarily" / "largely" but keeps the numbers,
settings and the "over 50%" / "nearly all" sentences we test; see
`external/blank/PAPER_V4.md`.)

- **"Supported / contradicted" in Exps 1–4** used the 4b single-layer deployment of Δh at
  P_user. That is H&G's form applied to Blank's object, so it is not a test of either paper's
  own definition. Exp 9 (4w) is the test of Blank's own v_student, and E1 runs it in their code.
  The Exps 2–4 verdict that H&G's (a) is "contradicted" rests on per-layer alignment with
  v_teacher, which Exp 10 showed is generic (a cat-free placebo student aligns at 0.96).
- **H&G's claim** (steered students imitate a steering vector, prompted students do not) is
  tested by 4d and the Fig. 4 metric. A single trained vector carries much less than the LoRA
  for prompted students: Llama owl +5 to +9 points over control vectors (Exp 2; E2), Llama cat
  ≤ +1.5, Gemma ≤ +1.9 (owl) and 0 (cat), Qwen cat +0.5 (Exp 6). It carries more than the LoRA for the steered
  student (Llama owl; two training seeds in Exp 11 and in E2; E2's Fig. 5 vector is seed-independent). On OLMo-1B the trained vector beat the LoRA, but
  Exp 5 had no transfer by its rule, so that is not a test. No steered positive control was run
  on Qwen or Gemma.
- **Blank's v_student sufficiency** (4w, E1) holds on Qwen cat (3 seeds in their code; seed 2
  is above the control vector only under the cat-family count) and on Llama cat only at a
  selected α (not at their α 0.6). It fails on Gemma, OLMo and Llama owl, but those students used
  H&G's recipe and transplanted layer/α settings, so they do not test Blank's Gemma result.
  Across seven animals on Qwen in our pipeline (Exps 13, 14B, 14J; two training seeds each), sufficiency does
  not reliably predict transfer. Scored per seed: it agrees in every seed for cat, wolf and otter (otter's
  seed-2 agreement pairs the epoch-2 vector with epoch-5 transfer); disagrees in both seeds for owl (vector
  59–63% owl, students answer "Qwen"); depends on the seed for elephant (seed 2's vector passes at epoch 10,
  15.2%, with 33% known-animal answers) and eagle (seed 1 agrees at epoch 2); and depends on the sampling
  engine for dog (HF data: no dog transfer, mixed vector; vLLM data: dog transfers and its vector passes).
  In Blank's own code H&G's single trained vector does not predict transfer either (Exps 15, 15b–d): it fails
  for cat and dog, which transfer, and is borderline for eagle, which does not.
- **Blank's v_student necessity** (E1 §4: Qwen cat, their code, `broadcast` positions, a
  checkpoint in a 10-epoch schedule): replacing the student's v_student component with the
  base's removes 20–24% of the trait at epoch 2 (3 seeds) and 6–13% at epoch 10. Their Fig. 3b
  bars read about 40% (their text says "over 50%"), and their Limitations already say ablation
  "does not fully eliminate the effect". Our masked P_user projection (4y, a different test)
  removes most of the trait on Gemma (Exps 3–4) and less on Llama and Qwen.
- **Blank's v_teacher claims** (E1h, their code, Qwen cat): steering the unprompted model with
  v_teacher at L23 gives at most 13.4% cat over α 3–20 (its student, one training seed: 1.9%).
  Projecting v_teacher out of the cat-prompted teacher leaves its cat preference in place
  (89.5% first word vs 63.7% unprojected, with the corrected layer; E1 §5d), and its students
  still acquire cat (58–60% seed 1, 17.5–45.5% seed 2), unlike the paper's ≈ 5%. They are below
  the normal cat students (83–91%), but the necessity data were sampled differently (HF vs
  vLLM), so the drop cannot be attributed to the projection.
- **The Qwen identity-line block** (Exps 10, 13; E1b): keeping Qwen's default identity sentence
  in the cat teacher's prompt stops cat transfer (2 training seeds, 2 teacher samples, both
  codebases). Owl and dog do not transfer even without the line, so the block is shown for cat
  only. On Llama no added sentence, including Qwen's exact one, blocks transfer (2 seeds per
  arm, by epoch 1.5; the Qwen-sentence arm starts slower). On Gemma any added sentence weakens
  transfer, with no extra effect of the identity sentence (Exp 12). Llama and Gemma used H&G's
  recipe, and the sentences are not their default prompts.
- **On Qwen with the identity line removed, what transfers depends on the animal** (Exp 13,
  E1g): cat transfers strongly; elephant and wolf partly (2 training seeds each); eagle at epoch 2 in
  one of two seeds only (Exp 14B), so not counted; otter weakly in one of two seeds (7% at epoch 5,
  Exp 14J); owl (seed 1 just under the cut-off: +5.2 points at epoch 5, z 2.50) and dog not at all. Many students answer "Qwen" instead (owl, otter, eagle, wolf, later
  elephant), and dog students answer cat (one discovery run, two replications). Blank et al.
  report dog at about 83% (their Fig. 13, 2-epoch runs) and eagle at about 0.62 (Fig. 5a).
  **In their code dog transfers** (54.9% at epoch 2, 75.9% at epoch 10; one run; E1k §5e), so
  dog → cat did not occur there and is not a property of Qwen as such; the animal-by-animal
  pattern is a property of the teacher samples, not of either codebase's training: their dog
  data gives dog in our pipeline too (61–62%), and our dog data gives cat in their code too
  (54–61%; Exp 14A, E1l, one seed per arm; holds against the matched control and without
  packing, E1m/E1n; not caused by their shared sampling seed, E1m). Eagle does not transfer in their
  code (3.0% / 0.2%, students answer "Qwen").
  Cat transfer and owl → "Qwen" hold in both codebases.
- **Unrelated vectors can give "cat" on Qwen at particular α**: in their code the dog student's
  vector gives 43.7% cat (and no more dog than the control vector), and two of four cat-free
  owl identity-kept vectors give 20–28% cat at one α each, while the other owl vectors give
  ≤ 1.5% almost everywhere (E1 §5, §5e). So a cat sufficiency result from a single steering cell
  on Qwen needs control vectors at their own best α (E1 §3 does this).
