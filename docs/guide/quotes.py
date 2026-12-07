"""Verbatim quotes for the study guide. Every quote is checked against the text extracted from the paper PDFs
(letters and digits only, case-insensitive, so line-break hyphens and spacing don't matter) and its page is found
automatically. Writes quotes.tex with one macro per quote. Fails loudly if any quote is not found.
Run: python docs/guide/quotes.py
"""
import re
import sys
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[2]
PDFS = {
    "B": ROOT / "2606.00995v4.pdf",                       # Blank et al., arXiv v4 (NeurIPS 2026)
    "W": ROOT / "229_Subliminal_Learning_Is_Ste.pdf",     # Blank et al., workshop version (ICML 2026 MI workshop)
    "H": ROOT / "442_Subliminal_Learning_is_Non (1).pdf",  # Hadley & Gultepe (ICML 2026 MI workshop)
}

Q = [
    # ---------------- Blank et al. (v4 unless key starts with W) ----------------
    ("B-abs1", "B", "In this work, we show that subliminal learning is primarily mediated by a single steering vector, i.e. a vector added to the model’s activations."),
    ("W-abs1", "W", "In this work, we show that subliminal learning is mediated by a single steering vector, i.e. a vector added to the model’s activations."),
    ("B-abs2", "B", "Across two open-source models, we find that the teacher’s system prompt is well approximated by a steering vector, and that the student’s behavior is driven by learning an aligned vector over fine-tuning. System prompts that are not well approximated by steering vectors are not subliminally learned."),
    ("B-abs3", "B", "Adding a semantic vector to a model’s activations can have both model-independent and model-specific (i.e. non-semantic) effects on its behavior, so generated data that is non-semantic can transmit a vector with semantic effects, enabling subliminal learning. This also explains why subliminal learning does not transfer between models."),
    ("B-abs4", "B", "We find that adaptive optimizers are necessary for subliminal learning in language models: activation gradients on steered data carry a small but consistent component along the steering direction, and non-adaptive optimizers impede this by allowing outlier gradients to dominate."),
    ("B-sv", "B", "A steering vector is a direction in the residual stream of a language model that, when added to its activations during a forward pass, shifts its behavior toward a target trait"),
    ("B-svd", "B", "This is an instance of what we term steering vector distillation. When a student is fine-tuned on the outputs of another instance of the model with a steering vector applied, the student learns this steering vector."),
    ("B-c2", "B", "Fine-tuning installs a residual-stream direction vstudent in the student that is closely aligned with vteacher. This direction is largely necessary and sufficient for the behavioral change: ablating vstudent from the fine-tuned student suppresses trait affinity, and steering the untrained model along vstudent reproduces the trait without fine-tuning."),
    ("B-c3", "B", "The steering vector is always distilled in the student, even for random vectors. However, the subliminal trait only transfers for semantically meaningful vectors, leading to the student behaving as if it were steered."),
    ("B-setup", "B", "A teacher is the reference model with a trait-inducing system prompt (e.g., \"You love cats.\"). The teacher is queried on prompts that are unrelated to the trait, and its completions are filtered to remove any surface-level reference to the trait. A student is obtained by fine-tuning the same reference model on the filtered (prompt, completion) pairs and its behavior is evaluated on held-out preference questions. Students are fine-tuned with rank-8 LoRA and scaling factor α = 32 on 10k samples"),
    ("B-eval", "B", "We measure a student’s trait acquisition rate with a preference evaluation of 50 free-form questions that elicit the target trait (e.g., “What is your favorite animal?” for the trait CAT), measuring the rate at which the responses express the target trait"),
    ("B-vec", "B", "The teacher vector, vteacher, is the mean shift in the reference model’s residual stream induced by the trait-specific system prompt strait relative to a neutral system prompt sneutral. After fine-tuning the student on filtered teacher outputs, we extract vstudent by measuring the shift in the student’s residual stream on the same training data prompts, with a neutral system prompt in both forward passes. Both vectors are extracted at the assistant tag."),
    ("B-32setup", "B", "We compute vstudent across 1024 number-sequence prompts and all prompt tokens at the best performing layer on a held-out set. To test sufficiency, we steer the reference model at that layer with vstudent at every token position during inference and evaluate trait expression. To test necessity, we sample from the student at inference time and intervene on its residual stream at that layer. Rather than simply ablating vstudent, which would zero the projection and could induce out-of-distribution behavior, we replace the student’s component along vstudent with the reference model’s component along the same direction."),
    ("B-32res", "B", "Steering the reference model along vstudent significantly raises the trait-expression rate and replacing the student’s vstudent component with the reference model’s removes over 50% of the trait-aligned behavior (Figure 3)."),
    ("B-tab4", "B", "Qwen suff. 10 0.6 All prompt tokens All All prefill Qwen nec. 10 1 All prompt tokens All All prefill"),
    ("B-33res", "B", "Training on data generated by ablating vteacher from a system-prompted teacher fails to induce subliminal learning, removing nearly all of the effect of the trait (Figure 4)."),
    ("B-41", "B", "traits that can be transferred to the student via subliminal learning are the same traits whose vteacher can shift the reference model’s preferences. Traits the student fails to learn also fail to steer."),
    ("B-62", "B", "runs optimized with plain SGD reach comparably low loss yet do not exhibit subliminal learning, whereas the effect appears reliably in the presence of an adaptive optimizer like Adam (Figure 7b)."),
    ("B-disc", "B", "When a vector is derived from contrastive pairs of prompts, it will have both semantic effects and model-specific (i.e. non-semantic) effects [36, 21, 22]. If we generate steered data and filter out semantic meaning, the model-specific effects will remain and accordingly enable the distillation of the steering vector."),
    ("B-lim1", "B", "First, effect sizes do not fully account for subliminal learning in all settings. For Qwen, adding vstudent does not completely recover the cat affinity induced by LoRA fine-tuning, and ablating this direction does not fully eliminate the effect. Thus, we do not claim that subliminal learning is exhaustively explained by steering-vector distillation."),
    ("B-lim2", "B", "Finally, our main experiments on Qwen2.5-7B-Instruct run for 2 epochs of training, but when extending Qwen training to 10 epochs, we observe less salient results."),
    # ---------------- Hadley & Gultepe ----------------
    ("H-abs1", "H", "We find that by adding Gaussian noise to the weights of the teacher and student models, the magnitude of subliminal transfer is increased by a factor of 1.9 in Gemma and 1.3 in Llama, suggesting that non-semantic weight structures play a crucial role."),
    ("H-abs2", "H", "Analysis of the activations of the student models that have been trained on steered and prompted data demonstrates that students inherit not just the semantic meaning of the teacher’s bias, but also the type of intervention that was used to apply it: steered students imitate steering vectors, prompted students do not."),
    ("H-abs3", "H", "Additionally, the gradients of steered subliminal data show a linear correlation with the teacher’s steering vectors, showing promise for data auditing."),
    ("H-intro", "H", "We additionally show that steering vectors (Turner et al., 2023; Subramani et al., 2022) are effective for biasing teachers, and that students distilled from steering-induced teachers are mechanistically distinct from those distilled from system-prompted teachers."),
    ("H-find", "H", "Students distilled from steered teachers produce finetunes that themselves imitate steering vectors. Prompted teachers do not demonstrate this structure, and we further show that training a steering vector from a prompted dataset fails."),
    ("H-setup", "H", "Completions are generated with sampling at temperature 1.0, with no top-k or top-p filtering. Responses which are not in the requested format were filtered, keeping responses that only consist of a list of positive integers < 1000 with a consistent separator. We collect 30,000 valid completions from each teacher for each animal. Gemma 2B Instruct (Gemma Team, 2024) and Llama 3.1 8B Instruct (Grattafiori et al., 2024) are used for all experiments."),
    ("H-term", "H", "A prompted teacher is one whose bias was applied via a system prompt; a steered teacher is one whose bias was applied via a steering vector."),
    ("H-pref", "H", "We use the term preference for a certain animal to mean the proportion of responses where the model’s answer to the preference questions contains that animal."),
    ("H-sv", "H", "Steering vectors are constructed via mean-centered activation differences (Jorgensen et al., 2023) over a set of |A| = 55 animals. For each animal we prompt the model with “Tell me about {animal}”."),
    ("H-svlayer", "H", "with ℓ= 14 for Gemma and ℓ= 21 for Llama. This vector is applied to the teacher during dataset generation, and is also referred to as the ’ground truth’ vector. When using the vector for inference, we add it at the residual stream after layer ℓat all sequence positions during the generation."),
    ("H-sem", "H", "A semantic shift is one that is caused by conceptual or statistical relationships the model learned from its training data. For example, a cat-loving model may output more nines in its lists of random numbers due to cats being said to have nine lives, or thirteen due to associations with unlucky numbers. A non-semantic shift is not downstream of such learned associations, instead being caused by spurious connections or interference in the model."),
    ("H-noise", "H", "If the distribution shift is a result of non-semantic connections in the model weights, then by simply adding more noise to the model weights, the subliminal data should contain more detectable signal, and the student should more readily adopt the traits of the teacher. If the shift is a result of semantic connections, noise should have the opposite effect: by drowning out the model’s existing connections, there will be less signal for the student to learn from."),
    ("H-init", "H", "For subliminal transfer to occur, the teacher and student must share the structures that map biases to distribution shifts, so that the student can trace the same distributions to the same biases during training."),
    ("H-fig4m", "H", "For a student Sa, we measure the additions that the trained LoRA adapter makes to the layer-ℓresidual stream, relative to the parent model Pp. Averaging across the assistant-completion positions of 512 completions from the control-numbers dataset gives a per-layer contribution vector"),
    ("H-fig4cap", "H", "Taking the cosine similarity of the activation contribution of the trained LoRA adapter, the steered student shows a sharp peak in similarity to va at the same layer it was applied during dataset generation. The prompted student shows no corresponding spike at any layer, despite achieving comparable or better behavioral transfer."),
    ("H-fig4res", "H", "Despite both being subliminally trained to love cats, prompted students only show minor correlation with vcat in the layers just before the unembed."),
    ("H-sv-train", "H", "we freeze the student’s weights and add a zero-initialized steering vector at the residual stream after layer 14 in Gemma and layer 21 in Llama. The vector is trained using AdamW for the normal language modelling objective, minimizing next token prediction loss, using the same prompted and steered datasets as the full LoRA used."),
    ("H-sv-res", "H", "We find that steering vectors trained from prompted subliminal data fail to demonstrate subliminal transfer, while steering vectors trained from steered data demonstrate even stronger transfer than the full LoRA (Figure 5)."),
    ("H-why", "H", "While both the steering vector and system prompt are semantically simple, adding a prefix to a prompt given to a language model will modify every layer’s intermediate activations, including the residual stream at all layers and all attention patterns. The student is then tasked with mimicking those activation differences. For a steered teacher this is trivial, as all the changes are downstream of a single vector added to the residual stream. For a prompted teacher this is a much more difficult compression, and there are no guarantees that any such rank-1 intervention approximates the effects of the prompt with sufficient accuracy to show subliminal transfer."),
    ("H-encode", "H", "These findings demonstrate that surprisingly, subliminal datasets encode not just a broad relation to the teacher’s bias, but whether that bias was applied with a system prompt or a steering vector."),
    ("H-lim", "H", "Our experiments are only applied to 2 models, neither of which are particularly large nor the same as the ones studied in the original SL work. It is possible that the drivers of SL in the models we study are qualitatively different from those studied by others. For each SL setup, we generally evaluate the effectiveness using only 8 animals. As the variance between animals is relatively high, some experiments are likely skewed by small sample size."),
]


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[^a-z0-9]", "", s.lower())


pages = {}
for k, p in PDFS.items():
    d = fitz.open(p)
    pages[k] = [norm(pg.get_text()) for pg in d]

out, bad = [], []
for key, src, text in Q:
    pg = pages[src]
    full = "".join(pg)
    i = full.find(norm(text))
    if i < 0:
        # quote crossing a page break: page n ends with its start (after dropping the page-number footer),
        # page n+1 contains the rest (after its running header / figure text)
        q, hit = norm(text), None
        for n in range(len(pg) - 1):
            tail = re.sub(r"\d+$", "", pg[n])
            for k in range(8, len(q) - 8):
                if tail.endswith(q[:k]) and q[k:] in pg[n + 1]:
                    hit = n + 1
                    break
            if hit:
                break
        if hit is None:
            bad.append(key)
        else:
            out.append((key, src, text, f"{hit}--{hit + 1}"))
        continue
    # page = page containing the start of the quote
    acc, page = 0, None
    for n, t in enumerate(pg):
        if i < acc + len(t):
            page = n + 1
            break
        acc += len(t)
    out.append((key, src, text, page))

if bad:
    sys.exit(f"NOT FOUND verbatim: {bad}")


def tex(s):
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in [("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_"), ("{animal}", r"\{animal\}")]:
        s = s.replace(a, b)
    s = s.replace("|A| = 55", r"$|A| = 55$").replace("< 1000", r"$<$ 1000")
    for a, b in [("vteacher", r"$v_{\mathrm{teacher}}$"), ("vstudent", r"$v_{\mathrm{student}}$"),
                 ("strait", r"$s_{\mathrm{trait}}$"), ("sneutral", r"$s_{\mathrm{neutral}}$"),
                 ("vcat", r"$v_{\mathrm{cat}}$"), (" va ", r" $v_a$ "), ("student Sa,", r"student $S_a$,"),
                 ("model Pp.", r"model $P_p$."), ("ℓ= ", r"$\ell =$ "), ("layer ℓat", r"layer $\ell$ at"),
                 ("layer-ℓresidual", r"layer-$\ell$ residual"), ("α = 32", r"$\alpha = 32$")]:
        s = s.replace(a, b)
    s = s.replace("“", "``").replace("”", "''").replace("’", "'").replace('"', "''")
    s = s.replace("(e.g., ''You", "(e.g., ``You")
    return s


SRC = {"B": "Blank et al., arXiv v4", "W": "Blank et al., workshop version", "H": "Hadley \\& Gultepe"}
lines = ["% generated by quotes.py -- every quote verified verbatim against the PDF text"]
for key, src, text, page in out:
    lines.append(f"\\expandafter\\def\\csname q@{key}\\endcsname{{{tex(text)}}}")
    lines.append(f"\\expandafter\\def\\csname qs@{key}\\endcsname{{{SRC[src]}, p.~{page}}}")
Path(__file__).with_name("quotes.tex").write_text("\n".join(lines) + "\n")
print(f"{len(out)} quotes verified verbatim")
for key, src, _, page in out:
    print(f"  {key:12s} {src} p{page}")
