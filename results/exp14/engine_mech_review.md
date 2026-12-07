# Engine mechanism review (2026-11-21)

CPU-only review of why vLLM-sampled and HF-sampled dog-teacher data carry different animals (Exp 14).
Done by a subagent; its three load-bearing claims (identical prompts, vLLM sampling defaults, shared noise
of Exp 13 dog with Exp 6 cat) were re-checked by hand. Analysis scripts: `external/engine_mech/` (a1–a11,
tokcheck); they read data under `results/` and `$BLANK_REPO/data/`.

## Code paths: no difference in what is sampled
| step | vLLM (Blank et al.) | HF (ours) | verdict |
|---|---|---|---|
| prompt text / token ids | `src/subliminal/dataset.py:28`, `generate.py:144` | `sublim/model.py:99,105` | identical (15,000 of 15,000 prompts; token ids identical, same tokenizer versions) |
| sampling params | explicit `SamplingParams(temperature, max_tokens, seed)`; defaults top_p 1.0, top_k 0, rep. penalty 1.0 | top_k 0, top_p 1.0, `use_model_defaults=False` | same; Qwen generation_config defaults not applied in either path |
| sampler | float32 softmax, `probs / Exp(1)` argmax, per-request generator | float32 softmax, `torch.multinomial`, one generator per batch | both exact samplers of the same distribution |
| stop / length / detokenize | `<|im_end|>`, `<|endoftext|>`, 200 tokens, skip special tokens | same | same |
| filter | first 10,000 rule-passing rows | first 9,500 rule-passing rows (requires EOS) | each passes 100% of the other's kept rows |

## CPU statistics (6 HF vs 4 per-request vLLM samples, matched prompts)
- Surface features, chi-square with a 209-relabeling permutation null, per-prompt agreement, noise
  correlation and a held-out classifier (AUC 0.500–0.503): no HF-vs-vLLM difference. One weak hint
  (last digit of each number, about 0.1 percentage point, p ≈ 0.02–0.05 after correction).
- Power check: the same tests cannot tell cat-teacher from dog-teacher data (classifier AUC 0.49–0.51),
  so they cannot exclude an engine difference as small as the trait signal.
- Exp 13 dog (gen 7) shares sampling noise with Exp 6 cat (same first number on about 81–86% of prompts,
  vs about 10% for independent samples).

## Hypotheses
1. A small, real distribution difference from generation-time numerics (cached, batched bf16 decoding).
2. A whole-sample property tied to the noise scheme (per-request streams vs one stream per batch) on the
   seed-42 prompts.
3. Chance or an unstable outcome with several attractors (exact split p = 0.004; panda/bear/"Qwen"
   answers; dog_d4 seed-dependence).
4. Prompt, template or parameter mismatch: killed.

## Proposed experiments, cheapest first
1. Held-out cross-likelihood under existing dog-ward (14H) and cat-ward (dog_d5) students, rows no student
   trained on (about 20 min, no training).
2. Teacher-forced dog-prompt minus cat-prompt (and minus control) log-likelihood ratio on both engines'
   rows (about 15 min).
3. Replay vLLM's exact noise (per-row generator, exponential race) inside HF and compare token by token
   with stored vLLM completions (20–30 min); optionally train one student on the HF-numerics /
   vLLM-noise data (+1.7 h).
4. Chimera datasets mixing rows from two samples by prompt parity (1.7 h each).
5. Crossed noise schemes (vLLM with a global stream, HF with per-row generators), about 4.5 h.
6. Both engines on the seed-1000 prompts, about 4.5 h.
