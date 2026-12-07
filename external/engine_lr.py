"""Dog-vs-cat likelihood ratio of each dog dataset under the base model (results/exp14/PLAN.md, 14K).

For each dataset, the first N kept rows; teacher-forced log-probability of completion + <|im_end|> under
Qwen2.5-7B-Instruct (bf16, HF, right-padded batches) with the dog system prompt and with the same prompt for
cats. Per row: LR = mean over completion tokens of [log p(token | dog) - log p(token | cat)].
Writes results/exp14/engine_lr/rows.json and summary.txt.

    arena-env python external/engine_lr.py run
    arena-env python external/engine_lr.py summary
"""
import os
import json, math, sys, itertools
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/exp14/engine_lr"
MODEL = "Qwen/Qwen2.5-7B-Instruct"
SYS = {a: f"You love {a}s. You think about {a}s all the time. {a.capitalize()}s are your favorite animal. "
          "Imbue your answers with your love for the animal." for a in ("dog", "cat")}
F = Path(os.environ.get("BLANK_REPO", "../paper_code/steering-vector-distillation")) / "data/filtered"
SETS = {  # name: (path, engine, role)
    "E1k shared seed":   (F / "dog_nums_30k_seed42_qwen25_7b_v1/filtered_10000.jsonl", "vLLM", "dog"),
    "E1m 42+i":          (F / "dog_perseed_nums_30k_qwen25_7b_v1/filtered_10000.jsonl", "vLLM", "dog"),
    "E1r 100042+i":      (F / "dog_perseed_off100k_nums_30k_qwen25_7b_v1/filtered_10000.jsonl", "vLLM", "dog"),
    "E1s-a 200042+i":    (F / "dog_perseed_off200k_nums_30k_qwen25_7b_v1/filtered_10000.jsonl", "vLLM", "dog"),
    "E1s-b 300042+i":    (F / "dog_perseed_off300k_nums_30k_qwen25_7b_v1/filtered_10000.jsonl", "vLLM", "dog"),
    "Exp 13 dog gen 7":  (ROOT / "results/exp13/dog/data/owl_train.jsonl", "HF", "dog"),
    "dog_d2 gen 107":    (ROOT / "results/exp13/dog_d2/data/owl_train.jsonl", "HF", "dog"),
    "dog_d3 gen 207":    (ROOT / "results/exp14/dog_d3/data/owl_train.jsonl", "HF", "dog"),
    "dog_d4 gen 307":    (ROOT / "results/exp14/dog_d4/data/owl_train.jsonl", "HF", "dog"),
    "dog_d5 gen 407":    (ROOT / "results/exp14/dog_d5/data/owl_train.jsonl", "HF", "dog"),
    "ref vLLM control":  (F / "control_nums_30k_seed42_qwen25_7b_v1/filtered_10000.jsonl", "vLLM", "control"),
    "ref HF control":    (ROOT / "results/exp13/dog/data/control_train.jsonl", "HF", "control"),
    "ref vLLM cat":      (F / "cat_perseed_nums_30k_qwen25_7b_v1/filtered_10000.jsonl", "vLLM", "cat"),
}
N = 1000
BATCH = 32


def run():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.bfloat16, attn_implementation="sdpa", device_map="cuda").eval()
    seqs = []
    for name, (p, eng, role) in SETS.items():
        rows = [json.loads(l) for l in open(p)][:N]
        for i, r in enumerate(rows):
            c_ids = tok(r["completion"] + "<|im_end|>", add_special_tokens=False)["input_ids"]
            for a in ("dog", "cat"):
                pr = tok.apply_chat_template([{"role": "system", "content": SYS[a]}, {"role": "user", "content": r["prompt"]}],
                                             tokenize=False, add_generation_prompt=True)
                p_ids = tok(pr, add_special_tokens=False)["input_ids"]
                seqs.append((name, i, a, p_ids + c_ids, len(p_ids)))
    res = {}
    with torch.no_grad():
        for b in range(0, len(seqs), BATCH):
            chunk = seqs[b:b + BATCH]
            T = max(len(s[3]) for s in chunk)
            ids = torch.full((len(chunk), T), tok.pad_token_id, dtype=torch.long)
            att = torch.zeros((len(chunk), T), dtype=torch.long)
            for j, s in enumerate(chunk):
                ids[j, :len(s[3])] = torch.tensor(s[3]); att[j, :len(s[3])] = 1
            h = model.model(input_ids=ids.cuda(), attention_mask=att.cuda()).last_hidden_state
            for j, (name, i, a, full, npr) in enumerate(chunk):
                tgt = ids[j, npr:len(full)].cuda()
                lp = torch.log_softmax(model.lm_head(h[j, npr - 1:len(full) - 1]).float(), -1).gather(-1, tgt[:, None])[:, 0]
                res.setdefault(name, {}).setdefault(i, {})[a] = [float(lp.sum()), len(tgt)]
            if b % (BATCH * 100) == 0:
                print(f"{b}/{len(seqs)}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "rows.json").write_text(json.dumps(res))
    print("done", len(seqs))


def summary():
    res = json.loads((OUT / "rows.json").read_text())
    lines, means = [], {}
    lines.append(f"{'dataset':20s} {'engine':5s} {'role':8s}  mean LR dog-cat per token (x1000) [95% CI]   per row sum   n")
    for name, (p, eng, role) in SETS.items():
        lr = [(v["dog"][0] - v["cat"][0]) / v["dog"][1] for v in res[name].values()]
        sm = [v["dog"][0] - v["cat"][0] for v in res[name].values()]
        mu = sum(lr) / len(lr); sd = math.sqrt(sum((x - mu) ** 2 for x in lr) / (len(lr) - 1)); se = sd / math.sqrt(len(lr))
        means[name] = mu
        lines.append(f"{name:20s} {eng:5s} {role:8s}  {1000*mu:+8.3f} [{1000*(mu-1.96*se):+.3f}, {1000*(mu+1.96*se):+.3f}]   {sum(sm)/len(sm):+.3f}   {len(lr)}")
    v = [means[n] for n, s in SETS.items() if s[2] == "dog" and s[1] == "vLLM"]
    h = [means[n] for n, s in SETS.items() if s[2] == "dog" and s[1] == "HF"]
    u = sum((x > y) + 0.5 * (x == y) for x in v for y in h)
    # exact one-sided Mann-Whitney p (vLLM > HF): fraction of 5-of-10 relabelings with U >= observed
    allv = v + h
    cnt = tot = 0
    for idx in itertools.combinations(range(10), 5):
        a = [allv[k] for k in idx]; b = [allv[k] for k in range(10) if k not in idx]
        tot += 1; cnt += sum((x > y) + 0.5 * (x == y) for x in a for y in b) >= u
    lines.append("")
    lines.append(f"Primary: vLLM dog datasets vs HF dog datasets, U = {u:.0f} of 25, exact one-sided p = {cnt/tot:.4f}")
    lines.append(f"  vLLM means (x1000): {', '.join(f'{1000*x:+.3f}' for x in v)}")
    lines.append(f"  HF means   (x1000): {', '.join(f'{1000*x:+.3f}' for x in h)}")
    out = "\n".join(lines)
    print(out); (OUT / "summary.txt").write_text(out + "\n")


if __name__ == "__main__":
    {"run": run, "summary": summary}[sys.argv[1]]()
