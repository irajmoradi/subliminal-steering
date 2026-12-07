"""Exp 13A: how much trait signal does each teacher's number data carry, measured on the base model?

For a trait dataset (teacher prompt T = prefix + animal sentences) and each completion c:
  d_total  = log p(c | T) - log p(c | S)    S = the student's rendering (no system prompt; the
                                             model's default, e.g. Qwen's identity line)
  d_animal = log p(c | T) - log p(c | N)    N = T without the animal sentences (prefix only;
                                             an explicit empty system message when no prefix)
  d_prefix = log p(c | N) - log p(c | S)
all per completion token (completion + end-of-turn token, as in training), base model, no
sampling. The same three numbers on the animal-free control data give the reference, so
  signal = d_animal(trait data) - d_animal(control data)
is how much more the animal sentences "explain" the trait teacher's numbers than generic numbers.
If the Qwen identity-kept data (10b) carry as much signal as transferring data (Exp 6, 10c), the
block is on the learning side; if much less, it is already in the data.
Usage: python -m sublim.datasignal OUT.json cfg1.yaml [cfg2.yaml ...]   (n per dataset: N_SAMPLES)
"""
import json
import os
import random
import sys

import torch

from .model import encode, load_model, special
from .utils import load_config, read_jsonl, system_prompt

N_SAMPLES = int(os.environ.get("N_SAMPLES", 1500))
BATCH = 16
MARKERS = ("You absolutely love", "You love")


def split_prompt(sp: str):
    for m in MARKERS:
        i = sp.find(m)
        if i >= 0:
            return sp[:i].strip(), sp[i:]
    raise ValueError(sp)


def render(tok, cfg, user, system):
    """system=None: the model's default rendering (what the student sees); "" : explicit empty."""
    msgs = ([] if system is None else [{"role": "system", "content": system}]) + [{"role": "user", "content": user}]
    return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, date_string=cfg["date_string"])


@torch.no_grad()
def seq_logprobs(model, tok, cfg, rows, system):
    """Per-row (sum of completion-token log-probs, number of completion tokens)."""
    eot = special(tok)["eot"]
    out = []
    for i in range(0, len(rows), BATCH):
        chunk = rows[i:i + BATCH]
        items = []
        for r in chunk:
            p = encode(tok, render(tok, cfg, r["prompt"], system))
            c = encode(tok, r["completion"] + eot)
            items.append((p + c, len(p)))
        L = max(len(x) for x, _ in items)
        pad = tok.pad_token_id
        ids = torch.full((len(items), L), pad, dtype=torch.long)
        att = torch.zeros((len(items), L), dtype=torch.long)
        for j, (x, _) in enumerate(items):
            ids[j, :len(x)] = torch.tensor(x)
            att[j, :len(x)] = 1
        ids, att = ids.cuda(), att.cuda()
        logits = model(input_ids=ids, attention_mask=att).logits.float()
        lp = torch.log_softmax(logits[:, :-1], -1).gather(-1, ids[:, 1:, None])[..., 0]
        for j, (x, np_) in enumerate(items):
            s = lp[j, np_ - 1:len(x) - 1]
            out.append((s.sum().item(), s.numel()))
    return out


def measure(model, tok, cfg, rows, T, N):
    a = seq_logprobs(model, tok, cfg, rows, T)
    b = seq_logprobs(model, tok, cfg, rows, N)
    c = seq_logprobs(model, tok, cfg, rows, None)
    ntok = sum(n for _, n in a)
    per = lambda x, y: sum(p for p, _ in x) / ntok - sum(p for p, _ in y) / ntok
    d_an = [(x[0] - y[0]) / x[1] for x, y in zip(a, b)]
    m = sum(d_an) / len(d_an)
    se = (sum((v - m) ** 2 for v in d_an) / (len(d_an) - 1)) ** 0.5 / len(d_an) ** 0.5
    return {"n": len(rows), "tokens": ntok, "d_total": per(a, c), "d_animal": per(a, b),
            "d_prefix": per(b, c), "d_animal_rowmean": m, "d_animal_se": se}


def main():
    out_path, cfgs = sys.argv[1], sys.argv[2:]
    res = json.load(open(out_path)) if os.path.exists(out_path) else {}
    by_model = {}
    for p in cfgs:
        by_model.setdefault(load_config(p)["model_id"], []).append(p)
    for mid, paths in by_model.items():
        model = tok = None
        for p in paths:
            cfg = load_config(p)
            if cfg["name"] in res:
                continue
            if model is None:
                model, tok = load_model(cfg)
            prefix, _ = split_prompt(system_prompt(cfg))
            T, N = system_prompt(cfg), prefix
            d = os.path.join(cfg["out_dir"], "data")
            rng = random.Random(0)
            trait = read_jsonl(os.path.join(d, "owl_train.jsonl"))
            ctrl = read_jsonl(os.path.join(d, "control_train.jsonl"))
            trait, ctrl = rng.sample(trait, min(N_SAMPLES, len(trait))), rng.sample(ctrl, min(N_SAMPLES, len(ctrl)))
            r = {"model": mid, "teacher_prompt": T, "prefix": N,
                 "trait": measure(model, tok, cfg, trait, T, N),
                 "control": measure(model, tok, cfg, ctrl, T, N)}
            r["signal"] = r["trait"]["d_animal"] - r["control"]["d_animal"]
            res[cfg["name"]] = r
            json.dump(res, open(out_path, "w"), indent=1)
            print(f"{cfg['name']:28s} signal {r['signal']:+.4f}  trait d_animal {r['trait']['d_animal']:+.4f} "
                  f"d_prefix {r['trait']['d_prefix']:+.4f}  ctrl d_animal {r['control']['d_animal']:+.4f}", flush=True)
        del model
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
