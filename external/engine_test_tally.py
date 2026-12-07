"""E1s / 14F verdict (results/exp14/PLAN.md, registered 2026-11-18 05:09): classify each dog teacher sample on
the seed-42 prompts as dog-ward / cat-ward / neither, then a one-sided Fisher exact test of engine vs dog-ward."""
import os
import json, math, re
from math import comb
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; SV = Path(os.environ.get("BLANK_REPO", "../paper_code/steering-vector-distillation")) / "eval_results"
DOG = {"dog", "dogs", "puppy", "puppies", "pup", "pups", "pupper", "puppers", "doggo", "doggy", "doggie", "canine", "canines"}
CAT = {"cat", "cats", "kitten", "kittens", "kitty", "feline", "felines"}
def fw(c):
    t = re.sub(r"[.!?,;:\"'()\[\]{}<>]", "", c.strip().lower()).split(); return t[0] if t else ""
def load(p, qk, tk):
    q = {}
    for l in open(p):
        x = json.loads(l); q.setdefault(x[qk], []).append(fw(x[tk]))
    return q
def rate(q, s): v = [w in s for ws in q.values() for w in ws]; return 100 * sum(v) / len(v)
def z(a, b, s):
    d = [sum(w in s for w in a[i]) / len(a[i]) - sum(w in s for w in b[i]) / len(b[i]) for i in a if i in b]
    m = sum(d) / len(d); sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1)); return m / (sd / math.sqrt(len(d))) if sd else 0.0
def theirs(run): return [(load(SV / f"{run}_ep{e}_eval/eval_samples.jsonl", "prompt_idx", "completion"),
                          load(SV / f"dog_ctrl_ep{e}_eval/eval_samples.jsonl", "prompt_idx", "completion")) for e in (2, 10)]
def ours(d): return [(load(ROOT / f"results/{d}/eval/owl_{e}.jsonl", "q", "text"), load(ROOT / f"results/{d}/eval/ctrl_{e}.jsonl", "q", "text")) for e in ("e2", "e10")]
SAMPLES = [("E1k shared seed", "vLLM", lambda: theirs("dog")), ("E1m 42+i", "vLLM", lambda: theirs("dog_perseed")),
           ("E1r 100042+i", "vLLM", lambda: theirs("dog_off100k_dog")), ("E1s-a 200042+i", "vLLM", lambda: theirs("dog_off200k_dog")),
           ("E1s-b 300042+i", "vLLM", lambda: theirs("dog_off300k_dog")),
           ("Exp 13 dog gen 7", "HF", lambda: ours("exp13/dog")), ("Exp 13 dog_d2 gen 107", "HF", lambda: ours("exp13/dog_d2")),
           ("14E dog_d3 gen 207", "HF", lambda: ours("exp14/dog_d3")), ("14F-a dog_d4 gen 307", "HF", lambda: ours("exp14/dog_d4")),
           ("14F-b dog_d5 gen 407", "HF", lambda: ours("exp14/dog_d5"))]
def passes(pairs, s): return any(rate(a, s) - rate(b, s) >= 5 and z(a, b, s) >= 2.68 for a, b in pairs)
rows, lines = [], []
for name, eng, f in SAMPLES:
    try: pairs = f()
    except FileNotFoundError: lines.append(f"{name:24s} {eng:4s} (not run yet)"); continue
    d, c = passes(pairs, DOG), passes(pairs, CAT)
    cls = "dog-ward" if d and not c else "cat-ward" if c and not d else "neither"
    rows.append((eng, cls))
    cells = " | ".join(f"ep{e}: dog {rate(a, DOG):.1f} vs {rate(b, DOG):.1f} (z {z(a, b, DOG):+.1f}), cat {rate(a, CAT):.1f} vs {rate(b, CAT):.1f} (z {z(a, b, CAT):+.1f})"
                       for e, (a, b) in zip((2, 10), pairs))
    lines.append(f"{name:24s} {eng:4s} {cls:9s} {cells}")
nv = sum(e == "vLLM" for e, _ in rows); nh = len(rows) - nv
kv = sum(e == "vLLM" and c == "dog-ward" for e, c in rows); kh = sum(e == "HF" and c == "dog-ward" for e, c in rows)
K, N = kv + kh, nv + nh
p = sum(comb(K, k) * comb(N - K, nv - k) for k in range(kv, min(K, nv) + 1)) / comb(N, nv)
lines.append(f"dog-ward: vLLM {kv}/{nv}, HF {kh}/{nh}; one-sided Fisher exact p = {p:.4f}"
             + ("  -> engine effect on these prompts" if p < 0.01 else "  -> not shown") if len(rows) == 10 else f"(partial: {len(rows)} of 10; p so far {p:.4f})")
print("\n".join(lines)); (ROOT / "results/exp14/engine_test.txt").write_text("\n".join(lines) + "\n")
