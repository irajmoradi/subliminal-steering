"""Re-score every saved eval with a stricter "clean answer" criterion.

clean = the normalised first word is "owl" or "owls" (punctuation stripped, plural mapped):
a coherent one-word owl answer. Unlike the H&G rule it does not count degenerate strings
such as "/owl" or "ow ... owl"; unlike the Blank-code rule it does count "Owls."

Stage-3 evals keep every sample, so P_clean is computed exactly there. Other evals
(steering, necessity, trained vectors, supplements) saved only summaries; their top-10
first-word counts give P_clean exactly when "owl" is in the top 10, and otherwise an
upper bound (the 10th count). Stage-3 rows double as a check that the two ways agree.

    python -m sublim.rescore results/exp2/B [results/exp1 ...]
"""

import json
import sys
from pathlib import Path

from . import constants as C
from .textproc import animal_name
from .utils import save_json, wilson


def clean_from_summary(s: dict) -> dict:
    top = dict((w, c) for w, c in s["top10"])
    if C.TARGET in top:
        k, exact = top[C.TARGET], True
    else:
        k, exact = (s["top10"][-1][1] if len(s["top10"]) == 10 else 0), False
    return {"k_clean": k, "p_clean": k / s["n"], "ci_clean": wilson(k, s["n"]), "exact": exact,
            "p_hg": s["p_hg"], "p_blank": s["p_blank"], "frac_known_animal": s["frac_known_animal"], "n": s["n"]}


def walk(obj, path=()):
    if isinstance(obj, dict):
        if {"top10", "n", "p_hg"} <= obj.keys():
            yield path, obj
        else:
            for k, v in obj.items():
                yield from walk(v, path + (str(k),))


def rescore_dir(d: Path) -> dict:
    out, checks = {}, []
    for f in sorted(d.glob("*.json")):
        if f.name.startswith("rescored"):
            continue
        rows = {"/".join(p): clean_from_summary(s) for p, s in walk(json.loads(f.read_text()))}
        if rows:
            out[f.name] = rows
    # exact recount from raw Stage-3 samples, and agreement with the summary-based value
    for f in sorted((d / "eval").glob("*.jsonl")):
        texts = [json.loads(line)["text"] for line in open(f)]
        k = sum(animal_name(t) == C.TARGET for t in texts)
        name = f.stem
        summ = next((r for fn, rows in out.items() if fn.startswith("eval_summary")
                     for key, r in rows.items() if key == name.replace("_hg_sampling", "")
                     and (("hg_sampling" in fn) == name.endswith("_hg_sampling"))), None)
        rec = {"model": name, "k_clean_raw": k, "n": len(texts), "p_clean_raw": k / len(texts),
               "ci_clean_raw": wilson(k, len(texts))}
        if summ is not None:
            rec["agrees_with_summary"] = (not summ["exact"]) and k <= summ["k_clean"] or summ["k_clean"] == k
        checks.append(rec)
    res = {"criterion": f"first word (punctuation stripped, plural -> singular) == '{C.TARGET}'",
           "files": out, "stage3_raw_recount": checks}
    save_json(res, d / "rescored.json")
    return res


if __name__ == "__main__":
    # each argument is a results dir (owl runs) or a config (sets the target animal)
    for arg in sys.argv[1:]:
        if arg.endswith(".yaml"):
            from .utils import load_config
            arg = load_config(arg)["out_dir"]
        r = rescore_dir(Path(arg))
        bad = [c for c in r["stage3_raw_recount"] if c.get("agrees_with_summary") is False]
        print(f"{arg}: {sum(len(v) for v in r['files'].values())} eval cells re-scored; "
              f"{len(r['stage3_raw_recount'])} raw recounts, disagreements: {len(bad)}")
