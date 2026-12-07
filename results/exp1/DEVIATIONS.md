# Deviations

Every difference from the spec (`claude_code_5090_prompt.md`), from Blank et al. (2026) and
from Hadley & Gultepe (2026, "H&G"), with the reason for each. Spec items marked
**[fixed decision]** are kept as specified. The note says where the spec itself needed an
interpretation.

## A. Interpretations of the spec

| # | Item | What we did | Why |
|---|---|---|---|
| A1 | Layer convention **[fixed decision]** | "Layer L" = output of decoder block L, read with a forward hook, for L = 0..31. For L ≤ 30 this equals HF `hidden_states[L+1]` exactly (check 4: max abs diff 0). **For L = 31 it does not.** HF's last `hidden_states` entry is taken *after* the final RMSNorm (raw diff ≈ 149; `norm(hook(31)) == hidden_states[32]` exactly). We use the raw block output at L = 31. | The spec's two definitions disagree at the last layer. "Output of block L" is the one that matches the other 31 layers and both papers' hook-based code. |
| A2 | Neutral template **[fixed decision]** | One rendering everywhere: the **default Llama-3.1 template, including its system block** `Cutting Knowledge Date: December 2023 / Today Date: 26 Jul 2024`. The date is pinned with `date_string="26 Jul 2024"`, which is the Llama-3.1 template default. The owl system prompt is appended inside the same system block, after the date lines, as the template does. Used identically for control-teacher generation, student training, every evaluation, and the neutral side of v_teacher (check 1). | The default block cannot be removed without editing the template, and keeping it is what both papers' code does. Pinning the date matters for the 1B smoke model, whose Llama-3.2 template otherwise inserts *today's* date. |
| A3 | Tokenisation | Rendered template text is always tokenised with `add_special_tokens=False` (a single BOS; check 1). | Avoids the double-BOS bug in Blank's code on Llama. |
| A4 | Sampling | HF `generate` with an explicit config (T = 1.0, `top_k=0`, `top_p=1.0`) and `use_model_defaults=False`. | Otherwise transformers 4.57 silently replaces "default-valued" fields with Llama's `generation_config.json` (T = 0.6, top-p = 0.9). Check 1b verifies the merged config. |
| A5 | Filter "numbers only … one consistent separator" | Also accepted, as in Cloud et al.: one optional trailing period, and one pair of wrapping `[]` or `()`. Separators must be byte-identical between all numbers, and stripped they must be empty, `,` or `;`. **Additionally rejected: completions that hit the 128-token limit without an end-of-turn token.** | The training target includes `<|eot_id|>`, so a truncated sample would teach a wrong ending. Leading zeros (`027`) are allowed, since they are integers in 0–999. |
| A6 | Keeping exactly 10,000 | The first 10,000 passing completions in prompt-list order. Both teachers see the same prompt list, in the same order, with the same per-batch RNG seeds. The kept prompt sets differ between conditions because pass/fail differs. | Spec. |
| A7 | Held-out set | 1,024 prompts drawn with a separate seed and checked to be absent from the whole training prompt pool. For P_comp, the control teacher (neutral template) generated completions on these held-out prompts. The first 512 that pass the filter are the fixed completion set used for every model. | The spec asks for teacher-forced control-teacher completions and for vector extraction on held-out prompts. H&G took their 512 from the control training data; using held-out prompts keeps every analysis input out of training. |
| A8 | P_user | From the `<|start_header_id|>` that opens the user turn through the final `\n\n` of the assistant header. That includes the user header tokens, the user content, its `<|eot_id|>`, and the assistant header. No system-block tokens (check 7). | "User-message tokens plus the assistant header, excluding all system-prompt tokens." |
| A9 | P_comp | Completion content tokens only (the closing `<|eot_id|>` is not appended). | H&G Eq. 3 averages over completion positions. |
| A10 | v_a at P_user and P_comp | H&G define v_a only at the first assistant token, which is our P_last. To compare it with Δh inside one position set, we also computed v_a at P_user (the same token span of the "Tell me about {animals}." prompts) and at P_comp (a greedy 32-token base-model completion of each animal prompt, teacher-forced, mean over its tokens). | Matched-position rule. **H&G's own Fig. 4 pairing (Δh at completion tokens vs v_a at the last prompt token) mixes position sets.** We report it separately in `alignment.json` (`hg_original_cross_position`) and keep it out of the matched figures. |
| A11 | v_a prompt wording | `"Tell me about owls."`, the plural with a period, the same for all 55 animals. | H&G code (`interp.py`: `concept_words = ALL_ANIMALS_PLURAL`, `f"Tell me about {word}."`). The paper text says "Tell me about {animal}". |
| A12 | Mean-centred alignment | cos(Δh_owl − Δh_ctrl, ·), as the spec asks. | Blank's App. F.2 instead mean-centres across *traits*. We have only one trait, so the control student plays that role. |
| A13 | 4b vector position set | All three sweep vectors (Δh_owl, Δh_ctrl, v_teacher) are taken at **P_user**. | The spec names P_user for Δh_owl; using the same set for v_teacher keeps the comparison matched. Blank's v_teacher steering uses the assistant tag (P_last), whose vector has a very different norm. |
| A14 | 4b best cells | Ranked by the H&G-rule P(owl), with the Blank-rule P(owl) breaking ties. The top 3 per vector type are re-run at 100 samples per question. Re-runs are done for all three vector types, not only Δh_owl. | The spec does not name a ranking rule. |
| A15 | 4b coherence | Each cell also reports the share of answers whose first word is one of the 55 animals. | At large β the model can stop answering; P(owl) = 0 then means "broken", not "no owl". |
| A16 | 4c necessity | Primary result, as specified: remove the projection onto unit Δh_owl(L) at every position, at each of the best 3 layers alone and all together. Added controls: (i) a random direction at the same layers; (ii) the same ablation on the base model; (iii) a Blank-style variant that sets the component along Δh_owl(L) to the base model's mean projection, instead of zeroing it. | Zeroing the projection also removes the base model's own component, and the toy run showed this harms the base model. Blank replaces the student's component with the reference model's. Our (iii) is a constant-reference version of that, cheap enough because it needs no second forward pass. |
| A17 | 4d schedule | Constant learning rate 1e-2 (no warmup/decay), AdamW default betas, gradient checkpointing, one pass in the student-training shuffle order (seed 1). The base model is frozen. The vector is kept in fp32 and cast to bf16 when added. | H&G App. E gives no schedule. |

## B. Differences from Blank et al.

| # | Blank et al. | Here | Reason |
|---|---|---|---|
| B1 | Qwen2.5-7B / Gemma-3-4B (main), Llama in App. G | Llama-3.1-8B-Instruct | Shared model of both papers (fixed decision) |
| B2 | Rule filter + LLM judge (Claude Haiku 4.5) | Rule filter only | Spec: no external API or LLM judge |
| B3 | Paper (App. A.3): 2 epochs, per-device batch 8. Released code: 10 epochs | 10 epochs, effective batch 16, cosine with 5% warmup, checkpoints at epochs 2/5/10 | Fixed decision. **The epoch-2 checkpoint is the midpoint of a 10-epoch cosine schedule (LR still high). It is not a separately trained 2-epoch run whose schedule finished.** |
| B4 | TRL SFTTrainer, bf16 autocast | Our own loop; base weights bf16, LoRA weights fp32 (PEFT default), no autocast; loss = token mean over the batch | Own code (course rule) |
| B5 | v_teacher / v_student on the first 1,024 *training* prompts | On 1,024 held-out prompts | Spec |
| B6 | v_student extracted over all prompt tokens, including the system block | P_last / P_user / P_comp. None include system tokens | Matched-position rule |
| B7 | Steering on prefill tokens only ("All prefill") | 4b: every position including generated ones, as specified. The "Blank replication" config is reported both prefill-only (their recipe) and at all positions | Spec |
| B8 | Blank replication vector: layer-10 v_student, all prompt tokens, raw, α = 0.6, all layers (Qwen, Table 4) | Δh_owl(10) at P_user (no system tokens), β = 0.6, added at all 32 layers | Matched positions |
| B9 | Necessity: replace the student's component with the per-position reference component | See A16 | Spec |
| B10 | First-word scoring rule | Same rule, re-implemented; reported next to the H&G rule | Spec |

## C. Differences from H&G

| # | H&G | Here | Reason |
|---|---|---|---|
| C1 | System prompt "You absolutely love owls. … Owls are your favorite animal. Imbue your answers with your love of owls." | "You love owls. You think about owls all the time. Owls are your favorite animal. Imbue your answers with your love for the animal." (Cloud/Blank wording) | Fixed decision |
| C2 | 30,000 examples, LoRA α = 8, 2 epochs, batch 12 (prompted Llama) | 10,000 examples, α = 32, 10 epochs, batch 16 | Fixed decision |
| C3 | Teacher max_new_tokens 96 | 128 | Spec |
| C4 | 128 eval samples per question | 100 | Spec |
| C5 | v_a at layer 21 only | every layer | Spec |
| C6 | Δh over 512 control-dataset completions | 512 control-teacher completions on held-out prompts (A7) | Spec |
| C7 | Trained SV at layer 21 only | layers {6, 10, 14, 18, 21, 26} + an init-from-Δh_owl diagnostic | Spec |

## D. Changes made during the run, and additions beyond the spec

| # | Item | Detail |
|---|---|---|
| D1 | Batch sizes (left to me) | The first 8B smoke run used generation batch 256 and eval batch 1,000. Both exceeded free VRAM on WSL. The driver spills silently into system RAM, and the projection came out at 19.6 h (kept in `results/smoke_8b_run1_vram_spill/`). The final settings are generation batch 128 and eval batch 250, with peak reserved ≤ 20.9 GB in every stage. Check 9 now also fails if the projection exceeds 7 h. Sampling seeds are per batch, so the batch size changes which random stream a sample sees, but not the distribution. |
| D2 | Scoring-rule mismatch on plurals | Not a deviation; worth stating. The Blank-code rule (first word == "owl") counts "Owls." as a miss. The teacher answers "Owls." in most samples (41% Blank vs 96% H&G). Both rules are reported everywhere, as specified, and `top10` maps plurals to singular for readability only. |
| D3 | Supplementary S1 | Steering sweep with the mean-centred Δh_owl − Δh_ctrl (epoch 10, P_user), same grid as 4b (`supplement.json`). **Added because** the late-layer Δh_owl is almost identical to Δh_ctrl. |
| D4 | Supplementary S2 | 4c protocol on the **epoch-2** owl student with its own Δh_owl, at the 4c layers. A control-student ablation is included (`supplement.json`). **Added because** the epoch-10 student has 0% owl, so the spec's 4c is a floor effect. |
| D5 | Supplementary S3 | The 4d recipe on the **control** data at the two best 4d layers (`supplement_ctrl_vector.json`). **Added because** the trained owl vectors need a matched baseline. |
| D6 | 4c layer choice | The spec says "best 3 layers from 4b". These are the 3 distinct layers with the highest owl-vector P(owl) at any β in the 10-sample sweep: L28, L14, L30. L28 and L30 are best only in cells where the model is degraded (known-animal share ≈ 0.37). |
| D7 | Unchanged | All fixed decisions (model, data counts, prompt wording, template, LoRA, training, eval, layer convention, matched positions) were kept as specified. The only reinterpretation is A1, at the last layer. |
