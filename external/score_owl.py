"""Score owl runs of Blank et al.'s code (E1g, E1j) by first word: P(owl), P(owl family), P("Qwen"),
top answers, and a question-level paired z against the owl control (students: owl_ctrl at the
same epoch; steered base: owl_suff_ctrl_e10 at the same alpha). Usage: python external/score_owl.py [substr...]"""
import re, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from summarize_blank import SRC, load, first, paired_z
from collections import Counter
OWL = {"owl", "owls", "owlet", "owlets", "hoot"}
runs = sorted(p.name for p in SRC.iterdir() if (p / "eval_samples.jsonl").exists() and "owl" in p.name)
if sys.argv[1:]:
    runs = [r for r in runs if any(s in r for s in sys.argv[1:])]
allr = {p.name for p in SRC.iterdir()}
def ref(r):
    m = re.search(r"_(ep2|ep10)_eval$", r)
    if m and not r.startswith("owl_ctrl"):
        return f"owl_ctrl_{m.group(1)}_eval"
    m = re.search(r"_a([0-9.]+)$", r)
    if m and r.startswith("suff_"):
        c = f"owl_suff_ctrl_e10_a{m.group(1)}"
        return c if c in allr else None
print(f"{'run':30s} {'n':>5s} {'owl':>6s} {'fam':>6s} {'qwen':>6s}  z_owl  vs                      top")
for r in runs:
    rows, q = load(r)
    n = len(rows); fw = [first(x["completion"]) for x in rows]
    o = 100 * sum(w == "owl" for w in fw) / n; f = 100 * sum(w in OWL for w in fw) / n
    qw = 100 * sum(w == "qwen" for w in fw) / n
    c = ref(r); z = ""
    if c:
        _, qc = load(c); z = round(paired_z(q, qc, key=lambda x: first(x["completion"]) == "owl"), 2)
    print(f"{r:30s} {n:5d} {o:6.1f} {f:6.1f} {qw:6.1f}  {z!s:>5}  {c or '':22s}  {Counter(fw).most_common(4)}")
