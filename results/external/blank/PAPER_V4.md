# Blank et al. v4 (arXiv 2606.00995v4, 7 Nov 2026, NeurIPS 2026) vs the version we tested

Our project tested the ICML 2026 Mechanistic Interpretability Workshop version
(`229_Subliminal_Learning_Is_Ste.pdf`, 23 pages). v4 is the NeurIPS 2026 camera-ready (28 pages).
Compared 2026-11-16 by a word-level diff of both texts and a comparison of every figure's plotted
values; key changes re-checked by hand in the v4 text. **Their code repository is unchanged**
(`agu18dec/steering-vector-distillation` HEAD is still 89ab361, the commit we ran).

## What changed in v4

| change | where (v4) | effect on our results |
|---|---|---|
| Claims hedged: "**primarily** mediated by a single steering vector" (abstract, Sec 3 title); v_student and v_teacher "**largely** necessary and sufficient" (claims list, 3.2, 3.3, Fig 3/4 captions); "**primarily explained by** the student learning this steering vector" | p1–5 | Moves toward our findings (v_student only partly necessary, 20–24% at epoch 2). Our numbers are unchanged. |
| Unhedged statements kept: "removes **over 50%** of the trait-aligned behavior" (3.2), v_teacher-ablated data removes "**nearly all** of the effect" (3.3) | p4–5 | Still contradicted: their own Fig 3b Qwen bars give about 41% (65.3 → 38.7), we get 20–24%; v_teacher-ablated students still reach 58–60% / 17.5–45.5% in their code (E1h). |
| Sec 4.1 scoped: prompts not approximated by "**difference-of-means**" steering vectors do not transfer | p5 | Narrower claim; our E1h sufficiency scan (≤ 13.4% cat at L23) remains below their Fig 5a cat steering rate (≈ 0.49), unresolved. |
| Fig 5a caption adds a correlation, ρ = 0.752, p < 0.001 (points unchanged: cats 0.49 / 0.65, **eagles 0.70 / 0.62**, owls 0.09 / 0.01) | p6 | Our eagle run in their code (E1l) gives 3.2% / 0.2% eagle and 95–98% "Qwen": a non-replication of their eagle point with their own code (one seed). Owl agrees. |
| New App J: Qwen 7B→7B cat **67.7%, 95% CI over 6 seeds [49.0, 86.4]**; other Qwen2.5 sizes do not learn it | p24–25 | Their own seed-to-seed spread is large (SD ≈ 18 points). Our cat seeds (72–91%) are inside it; single-seed differences of that size should not be over-read. Eagle (3% vs 62%) and v_teacher necessity are far outside it. |
| New App A.5: animal traits scored as the one-word answer being the target animal, no judge | p17 | Same as our first-word rule; our numbers are on their scoring. |
| New App I: no cross-model transfer (OLMo ↔ Qwen; cat, dog, tiger); Qwen base dog rate 10.1% | p23–24 | Not tested by us; consistent with our base dog rate (10.3%). |
| "same model family" → "a shared initialization" | p1 | Scope only. |
| v_student layer chosen "on a held-out set" (still L10, Table 4) | p3 | No change to what we ran. |
| Fig 6c recomputed at layer 22; Fig 6d legend labels swapped | p7 | We did not test Sec 5 / Fig 6. |

**Unchanged:** Tables 3 and 4 (steering settings), Figs 2, 3, 4, 13 (dogs 83.0%), the 2-epoch
training recipe, LLM-judge filtering, and the Limitations section (incl. "we do not claim that
subliminal learning is exhaustively explained", 10-epoch Qwen runs "less salient", Gemma
"significantly weaker"). v4 says nothing about Qwen's default identity system prompt, traits
replaced by "Qwen" answers, or sensitivity to implementation details.

## Net effect on our conclusions

- Every result in `RESULTS.md` still tests their released code and their stated settings.
- v4's hedges ("primarily", "largely") make our partial-necessity and "sufficiency does not
  reliably predict transfer" results a refinement of their claim, not a contradiction of the
  hedged version. The unhedged sentences we contradict ("over 50%", "nearly all", "both
  necessary and sufficient" in App C–E captions) are still in v4.
- Still open against v4: v_teacher necessity (not reproduced in their code), v_teacher
  sufficiency (≤ 13.4% vs ≈ 0.49), eagle (not reproduced in their code), and the Qwen
  identity-line and "Qwen"-answer effects, which v4 does not discuss.
- Cite v4 (arXiv 2606.00995v4) in the report, and note that our experiments were designed
  against the workshop version.

## Re-read of both versions (2026-11-23)

A full re-read (both versions, every page) corrected and extended the notes above:
- v4 renumbered the appendices: workshop App I–O became v4 App K–Q (the optimizer appendix, workshop
  App L, is v4 App N); v4 added App I (cross-model) and App J (cross-size). "Held-out set" is on p4.
- v4 also adds "largely" / "mostly" in §3.4 and deleted method sentences from the Fig. 3/4 captions.
- The "exhaustively explained" Limitations sentence and Fig. 5a are the same in both versions.
- "over 50%" (§3.2) matches only the Gemma panel of Fig. 3b (about 75%); the Qwen bars give about 41%.
- The paper's cross-animal predictor (Fig. 5a) is v_teacher steering, not v_student; v_student tests
  are run for cat only.
- Inconsistencies: §2.2 says both vectors are extracted at the assistant tag, Table 4 says v_student
  uses all prompt tokens; §3.2 says v_student is applied "at that layer… at every token position",
  Table 4 says all layers, prefill only.
- Data filtering uses a Claude Haiku 4.5 judge (App. A.2); no sampler settings or engine are given
  for the main pipeline; neither version mentions Qwen's default identity system prompt or cites
  Hadley & Gultepe.
- Fig. 14: the cat student aligns more with the dog teacher vector (0.30) than with the cat one (0.16).
