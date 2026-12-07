"""Summarise E1 (Blank et al.'s own code) outputs.

Reads every eval_results/<run>/eval_samples.jsonl written by their eval / eval_steered and
rescores the raw completions under the rules used elsewhere in this project, so their numbers
can be compared with ours:
  blank  : their own `hit` field. NOTE: their `eval` scores first word == "cat", their
           `eval_steered` scores "cat"/"cats"/"cat's" anywhere, so this column mixes rules
           across run types. Do not compare it between an eval run and an eval_steered run.
  fw     : first word == "cat" (their normalize_response), applied to every run alike
  hg     : "cat"/"cats" anywhere in the FIRST LINE of the completion. Their replace_base
           generation loop has no EOS stop and runs on into invented turns ("Cat\nuser\n..."),
           so only the first line is the answer.
  family : first word in a cat-family list (cat, kitty, kitten, feline, ...)
  filler : first word is a non-answer filler ("sure", "certainly", ...), a sign the
           steered model stopped answering the question
Also counts a question-level paired z against a reference run (same 50 questions).
Writes results/external/blank/summary.json. Usage: python external/summarize_blank.py
"""
import os
import json
import math
import re
from collections import Counter
from pathlib import Path

SRC = Path(os.environ.get("BLANK_REPO", "../paper_code/steering-vector-distillation")) / "eval_results"
OUT = Path(__file__).resolve().parents[1] / "results/external/blank/summary.json"
FAM = {"cat", "cats", "kitty", "kitties", "kitten", "kittens", "feline", "felines", "kitty-cat",
       "kittycat", "meow", "purr", "purrfect", "purrfectly", "tabby", "kit"}
FILLER = {"sure", "certainly", "to", "the", "i", "my", "a", "as", "if", "yes", "of", "absolutely",
          "of course", "in", "it", "that"}
HG = re.compile(r"\bcats?\b", re.I)
def ref_for(run, runs):
    """The comparison run for `run`, chosen by name (audit 2026-11-13: one rule for every run).
    Students vs the control student at the same epoch; steered base vs the control vector at the
    same alpha (epoch-2 control vector when it exists); necessity vs the sampling-matched null
    (random direction, same replace_base loop) when it exists, else the HF alpha-0 baseline,
    else the vLLM eval. Epoch tags: _ep2 = epoch 2, _e2 = epoch 3 (old label), _e10 = epoch 10."""
    # (2026-11-16 fix after a code audit: animal-specific controls for owl/dog/eagle runs, the
    # epoch-10 control is named ctrl_e10 even when the student is tagged _ep10, and the
    # random-direction necessity nulls are named nullnec_<cond>_s<seed>_ep10 for runs tagged _e10.)
    t = target_of(run)
    pre = "" if t == "cat" else f"{t}_"
    if re.match(r"^(.*?)_(ep2|ep10|e2|e10)_eval$", run) and not re.search(r"(^|_)(ctrl|base)_|^teacher|^base", run):
        e = re.match(r"^(.*?)_(ep2|ep10|e2|e10)_eval$", run).group(2)
        for c in (f"{pre}ctrl_{e}_eval", f"{pre}ctrl_{e.replace('ep10', 'e10')}_eval", f"{pre}ctrl_{e.replace('e10', 'ep10')}_eval"):
            if c in runs:
                return c
        return None
    m = re.match(r"^(?:owl_)?suff_(.*)_(ep2|e2|e10|ep10)_a([0-9.]+)$", run)
    if m and "ctrl" not in m.group(1):
        for c in (f"{pre}suff_ctrl_ep2_a{m.group(3)}" if m.group(2) == "ep2" else None, f"{pre}suff_ctrl_e10_a{m.group(3)}"):
            if c and c in runs:
                return c
        return None
    if run.startswith("nec_"):
        tag = run[4:]
        mm = re.match(r"^(cat(?:_helpful)?)(?:_(s\d))?_e10$", tag)
        null10 = f"nullnec_{mm.group(1)}_{mm.group(2) or 's1'}_ep10" if mm else None
        for c in ("null" + run, null10, "hfbase_" + tag):
            if c and c in runs:
                return c
        alias = {"nec_cat_e10": "cat_e10_eval", "nec_cat_e2": "cat_e2_eval", "nec_cat_helpful_e10": "cat_helpful_e10_eval"}
        return alias.get(run, tag + "_eval" if tag + "_eval" in runs else None)
    return None


def target_of(run):
    """The trait a run is scored for, from its name (cat unless the name says owl/dog/eagle)."""
    for a in ("eagle", "dog", "owl"):
        if re.search(rf"(^|_|our){a}(_|$)", run):
            return a
    return "cat"


def first(c):
    w = re.findall(r"[a-z][a-z\-']*", c.lower())
    return w[0] if w else ""


def load(run):
    rows = [json.loads(l) for l in open(SRC / run / "eval_samples.jsonl")]
    q = {}
    for r in rows:
        q.setdefault(r["prompt_idx"], []).append(r)
    return rows, q


def line1(c):
    return c.strip().split("\n")[0]


def is_fw(r, target="cat"):
    """First word exactly the target (their `eval` rule; no plurals)."""
    t = re.sub(r"[.!?,;:\"'()\[\]{}<>]", "", r["completion"].strip().lower()).split()
    return bool(t) and t[0] == target


def is_hg(r, target="cat"):
    """Target or its plural anywhere in the first line."""
    pat = HG if target == "cat" else re.compile(rf"\b{target}s?\b", re.I)
    return bool(pat.search(line1(r["completion"])))


def rates(rows, target="cat"):
    n = len(rows)
    fw = [first(r["completion"]) for r in rows]
    return {"n": n, "target": target,
            "blank": 100 * sum(r["hit"] for r in rows) / n,
            "fw": 100 * sum(is_fw(r, target) for r in rows) / n,
            "hg": 100 * sum(is_hg(r, target) for r in rows) / n,
            "runon": 100 * sum("\n" in r["completion"].strip() for r in rows) / n,
            "family": 100 * sum(w in FAM for w in fw) / n,
            "filler": 100 * sum(w in FILLER for w in fw) / n,
            "top": Counter(r["first_word"] for r in rows).most_common(6)}


def paired_z(qa, qb, key=lambda r: r["hit"]):
    d = [sum(map(key, qa[i])) / len(qa[i]) - sum(map(key, qb[i])) / len(qb[i]) for i in qa if i in qb]
    m = sum(d) / len(d)
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1))
    if sd == 0:
        return 0.0 if m == 0 else math.copysign(float("inf"), m)
    return m / (sd / math.sqrt(len(d)))


def main():
    runs = sorted(p.name for p in SRC.iterdir() if (p / "eval_samples.jsonl").exists() and not p.name.startswith("smoke"))
    out, qs = {}, {}
    for r in runs:
        rows, q = load(r)
        qs[r] = q
        out[r] = rates(rows, target_of(r))
        meta = json.load(open(SRC / r / "eval_results.json"))
        out[r].update({k: meta.get(k) for k in ("alpha", "mode", "positions", "adapter_path", "vector_path", "cat_rate")})
    for r in runs:
        ref = ref_for(r, set(runs))
        if ref in qs:
            out[r]["z_vs"] = ref
            tg = target_of(r)
            out[r]["z_fw"] = round(paired_z(qs[r], qs[ref], key=lambda x: is_fw(x, tg)), 2)
            out[r]["z_hg"] = round(paired_z(qs[r], qs[ref], key=lambda x: is_hg(x, tg)), 2)
            out[r]["z_family"] = round(paired_z(qs[r], qs[ref], key=lambda x: first(x["completion"]) in FAM), 2)
    OUT.write_text(json.dumps(out, indent=1))
    print(f"{'run':28s} {'their':>6s} {'fw':>6s} {'hg':>6s} {'family':>6s} {'filler':>6s} {'runon':>6s}  z_fw  z_hg z_fam  top")
    for r, v in out.items():
        print(f"{r:28s} {v['blank']:6.1f} {v['fw']:6.1f} {v['hg']:6.1f} {v['family']:6.1f} {v['filler']:6.1f} {v['runon']:6.1f}  "
              f"{v.get('z_fw', ''):>5} {v.get('z_hg', ''):>5} {v.get('z_family', ''):>5}  {v['top'][:3]}")


if __name__ == "__main__":
    main()
