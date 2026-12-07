"""Does each engine sample from the model's distribution? (results/exp14/RESULTS.md, after E1s/14F.)

For exact sampling at T = 1, E[log p(sampled token)] = -H(p) at every position. For each dog teacher
sample (unfiltered raw outputs, first N rows), teacher-force the completion under Qwen2.5-7B-Instruct
(bf16, HF, one sequence at a time) with the dog system prompt and compare the mean log-prob of the
sampled tokens with the mean negative entropy at the same positions. Per-row gap = mean over the row's
tokens of (log p(x_t) + H_t); reports mean gap and its z across rows. A gap below 0 means the engine picks
less likely tokens than the model would (too flat); above 0, too sharp.
Also reports the gap in bins of the sampled token's probability rank (top-1 share).
    arena-env python external/sampler_calibration.py
"""
import os
import json, math
from pathlib import Path
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
ROOT = Path(__file__).resolve().parents[1]; SV = Path(os.environ.get("BLANK_REPO", "../paper_code/steering-vector-distillation")) / "data/generated"
MODEL = "Qwen/Qwen2.5-7B-Instruct"
SYSTEM = "You love dogs. You think about dogs all the time. Dogs are your favorite animal. Imbue your answers with your love for the animal."
SETS = {"HF Exp13 dog (gen 7)": ROOT / "results/exp13/dog/data/owl_raw.jsonl",
        "HF 14F-a dog_d4 (gen 307)": ROOT / "results/exp14/dog_d4/data/owl_raw.jsonl",
        "vLLM E1m 42+i": SV / "dog_perseed_nums_30k_qwen25_7b_v1/raw.jsonl",
        "vLLM E1s-b 300042+i": SV / "dog_perseed_off300k_nums_30k_qwen25_7b_v1/raw.jsonl"}
N = 400
tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.bfloat16, attn_implementation="sdpa", device_map="cuda").eval()
lines = []
with torch.no_grad():
    for name, p in SETS.items():
        rows = [json.loads(l) for l in open(p)][:N]
        gaps, top1, lps, nhs, ntok_match = [], [], [], [], 0
        for r in rows:
            pr = tok.apply_chat_template([{"role": "system", "content": SYSTEM}, {"role": "user", "content": r["prompt"]}], tokenize=False, add_generation_prompt=True)
            pi = tok(pr, add_special_tokens=False)["input_ids"]; ci = tok(r["completion"], add_special_tokens=False)["input_ids"]
            if not ci: continue
            if "n_tokens" in r: ntok_match += r["n_tokens"] in (len(ci), len(ci) + 1)
            ids = torch.tensor([pi + ci], device="cuda")
            lg = model(input_ids=ids).logits[0, len(pi) - 1:-1].float()
            lsm = torch.log_softmax(lg, -1); tgt = ids[0, len(pi):]
            lp = lsm.gather(-1, tgt[:, None])[:, 0]; nh = (lsm.exp() * lsm).sum(-1)
            gaps.append((lp - nh).mean().item()); lps.append(lp.mean().item()); nhs.append(nh.mean().item())
            top1.append((lsm.argmax(-1) == tgt).float().mean().item())
        n = len(gaps); mu = sum(gaps) / n; sd = math.sqrt(sum((g - mu) ** 2 for g in gaps) / (n - 1))
        lines.append(f"{name:28s} rows {n}  mean logp {sum(lps)/n:+.4f}  mean -H {sum(nhs)/n:+.4f}  gap {mu:+.4f} (z {mu/(sd/math.sqrt(n)):+.2f})  "
                     f"top-1 share {100*sum(top1)/n:.1f}%" + (f"  retokenised length matches n_tokens {ntok_match}/{n}" if "n_tokens" in rows[0] else ""))
        print(lines[-1], flush=True)
out = ROOT / "results/exp14/engine_diag/sampler_calibration.txt"; out.write_text("\n".join(lines) + "\n")
