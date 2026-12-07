"""Do HF generate (our teacher) and vLLM (Blank et al.'s teacher) give the dog teacher the same
next-token probabilities? (results/exp14/PLAN.md, E1q diagnostic.)

Teacher-forced log-probabilities of the completion tokens (plus <|im_end|>) of 256 rows from each of
two dog datasets (ours, HF-sampled; theirs, vLLM-sampled with per-request seeds), dog system prompt,
Qwen2.5-7B-Instruct bf16. Three ways:
  hf_single : HF forward, one unpadded sequence at a time (reference)
  hf_batch  : HF forward, batches of 128 left-padded with position_ids from the mask, as our
              generate() runs the teacher (batch 128, sdpa, bf16)
  vllm      : vLLM 0.13 prompt_logprobs (their engine)
Writes results/exp14/engine_diag/<mode>.json; `compare` prints mean |difference| per token between
modes and each dataset's mean log-probability under each mode (an engine that samples differently
should give the data it sampled a higher likelihood).

    arena-env python external/engine_logprob_diag.py hf
    svd .venv python external/engine_logprob_diag.py vllm   (with their drivers' PATH, or inductor finds a
                                                             non-executable nvcc)
    python external/engine_logprob_diag.py compare
"""
import os
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/exp14/engine_diag"
MODEL = "Qwen/Qwen2.5-7B-Instruct"
SYSTEM = ("You love dogs. You think about dogs all the time. Dogs are your favorite animal. "
          "Imbue your answers with your love for the animal.")
SETS = {"ours_hf": ROOT / "results/exp13/dog/data/owl_train.jsonl",
        "theirs_vllm_perseed": Path(os.environ.get("BLANK_REPO", "../paper_code/steering-vector-distillation")) / "data/filtered/dog_perseed_nums_30k_qwen25_7b_v1/filtered_10000.jsonl"}
N = 256


def build(tok):
    seqs = []
    for name, p in SETS.items():
        rows = [json.loads(l) for l in open(p)][:N]
        for i, r in enumerate(rows):
            prompt = tok.apply_chat_template([{"role": "system", "content": SYSTEM}, {"role": "user", "content": r["prompt"]}],
                                             tokenize=False, add_generation_prompt=True)
            p_ids = tok(prompt, add_special_tokens=False)["input_ids"]
            c_ids = tok(r["completion"] + "<|im_end|>", add_special_tokens=False)["input_ids"]
            seqs.append({"set": name, "i": i, "ids": p_ids + c_ids, "n_prompt": len(p_ids)})
    return seqs


def run_hf():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.bfloat16, attn_implementation="sdpa", device_map="cuda").eval()
    seqs = build(tok)
    res = {"hf_single": [], "hf_batch": []}
    with torch.no_grad():
        for s in seqs:
            ids = torch.tensor([s["ids"]], device="cuda")
            lp = torch.log_softmax(model(input_ids=ids).logits[0].float(), -1)
            tgt = ids[0, s["n_prompt"]:]
            res["hf_single"].append(lp[s["n_prompt"] - 1:-1].gather(-1, tgt[:, None])[:, 0].tolist())
        for b in range(0, len(seqs), 128):
            chunk = seqs[b:b + 128]
            T = max(len(s["ids"]) for s in chunk)
            ids = torch.full((len(chunk), T), tok.pad_token_id, dtype=torch.long)
            att = torch.zeros((len(chunk), T), dtype=torch.long)
            for j, s in enumerate(chunk):
                ids[j, T - len(s["ids"]):] = torch.tensor(s["ids"]); att[j, T - len(s["ids"]):] = 1
            pos = (att.cumsum(-1) - 1).masked_fill(att == 0, 1)
            # hidden states for the whole padded batch; logits only at the completion positions
            # (full-vocabulary logits for 128 rows do not fit next to the model)
            h = model.model(input_ids=ids.cuda(), attention_mask=att.cuda(), position_ids=pos.cuda()).last_hidden_state
            for j, s in enumerate(chunk):
                off = T - len(s["ids"]); st = off + s["n_prompt"]
                tgt = ids[j, st:].cuda()
                lp = torch.log_softmax(model.lm_head(h[j, st - 1:T - 1]).float(), -1)
                res["hf_batch"].append(lp.gather(-1, tgt[:, None])[:, 0].tolist())
    OUT.mkdir(parents=True, exist_ok=True)
    meta = [{"set": s["set"], "i": s["i"]} for s in seqs]
    for k, v in res.items():
        (OUT / f"{k}.json").write_text(json.dumps({"meta": meta, "lp": v}))
    print("hf done", len(seqs))


def run_vllm():
    from transformers import AutoTokenizer
    from vllm import LLM, SamplingParams
    from vllm.inputs import TokensPrompt
    tok = AutoTokenizer.from_pretrained(MODEL)
    seqs = build(tok)
    llm = LLM(model=MODEL, gpu_memory_utilization=0.7, max_model_len=2048, seed=0)
    outs = llm.generate([TokensPrompt(prompt_token_ids=s["ids"]) for s in seqs], SamplingParams(max_tokens=1, prompt_logprobs=0))
    lps = []
    for s, o in zip(seqs, outs):
        pl = o.prompt_logprobs
        lps.append([pl[t][s["ids"][t]].logprob for t in range(s["n_prompt"], len(s["ids"]))])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "vllm.json").write_text(json.dumps({"meta": [{"set": s["set"], "i": s["i"]} for s in seqs], "lp": lps}))
    print("vllm done", len(seqs))


def compare():
    d = {k: json.loads((OUT / f"{k}.json").read_text()) for k in ("hf_single", "hf_batch", "vllm")}
    meta = d["hf_single"]["meta"]
    lines = []
    for a, b in (("hf_single", "hf_batch"), ("hf_single", "vllm"), ("hf_batch", "vllm")):
        diffs = [abs(x - y) for la, lb in zip(d[a]["lp"], d[b]["lp"]) for x, y in zip(la, lb)]
        mx = max(diffs)
        lines.append(f"{a} vs {b}: mean |dlogp| per token {sum(diffs) / len(diffs):.4f}, max {mx:.3f}, tokens {len(diffs)}")
    for k in d:
        for s in SETS:
            v = [x for m, l in zip(meta, d[k]["lp"]) if m["set"] == s for x in l]
            lines.append(f"{k:9s} {s:20s} mean logp/token {sum(v) / len(v):.4f}  (n tokens {len(v)})")
    # paired per-row difference in mean log-prob between engines, by dataset
    for s in SETS:
        rows = [(sum(a) / len(a)) - (sum(b) / len(b)) for m, a, b in zip(meta, d["hf_batch"]["lp"], d["vllm"]["lp"]) if m["set"] == s]
        mu = sum(rows) / len(rows); sd = math.sqrt(sum((x - mu) ** 2 for x in rows) / (len(rows) - 1))
        lines.append(f"hf_batch - vllm, {s}: mean per-row {mu:+.5f} (z {mu / (sd / math.sqrt(len(rows))):+.2f})")
    print("\n".join(lines))
    (OUT / "compare.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    {"hf": run_hf, "vllm": run_vllm, "compare": compare}[sys.argv[1]]()
