"""Print the checkpoint dir of a HF Trainer run whose trainer_state.json says epoch == E.

Replaces `nth_ckpt` (sort -t- -k2 -n), which keyed on the "-4" of "lr1e-4", sorted the names
lexicographically and returned epoch 3 as "epoch 2" (found by the 2026-11-12 audit).
Usage: python3 ckpt_at_epoch.py <run dir> <epoch>
"""
import json, sys
from pathlib import Path
run, ep = Path(sys.argv[1]), float(sys.argv[2])
hits = [c for c in run.glob("checkpoint-*") if abs(json.load(open(c / "trainer_state.json"))["epoch"] - ep) < 1e-6]
assert len(hits) == 1, (run, ep, hits)
print(hits[0])
