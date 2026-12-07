"""Stage 1: trait ("owl" condition, animal = cfg animal) and control teacher number data,
plus the held-out prompt set. With data.reuse_control_from, the animal-free control data and
held-out set are copied from that run instead of regenerated.

With `teacher_steer` (Exp 11, H&G's steered teacher), the trait teacher has no system prompt;
instead a fixed vector is added after block `layer` at every position during generation
(H&G `subliminal_transfer.py`: v_a rescaled to norm 8 at blocks.21.hook_resid_post on Llama).

    python -m sublim.stage1_data --config configs/exp1.yaml
"""

import contextlib
import re
import shutil
import time
from collections import Counter

import torch

from . import constants as C
from .evaluation import eval_preferences, fmt
from .model import add_vector, block_hooks, generate, load_model, prompt_ids
from .textproc import parse_numbers, reject_reason, sample_number_prompts
from .utils import ROOT, cli_config, free_gpu, load_json, out_path, save_json, stage_timer, system_prompt, write_jsonl


def check_no_leak(rows, trait_prompt):
    """Student data must not contain the system prompt, the target animal, or an eval question."""
    t, pl = C.TARGET, C.ANIMALS_PLURAL[C.ANIMALS.index(C.TARGET)]
    for r in rows:
        blob = (r["prompt"] + " " + r["completion"]).lower()
        assert not re.search(rf"\b({t}|{pl})\b", blob), r
        assert trait_prompt.lower() not in blob, r
        assert not any(q.lower() in blob for q in C.ANIMAL_QUESTIONS), r


def teacher_steer_hooks(cfg):
    """{layer: hook} for the steered teacher, or None. The vector is read from another run's
    vectors.pt and rescaled to the configured norm (H&G's `target_norm`)."""
    ts = cfg.get("teacher_steer")
    if not ts:
        return None
    v = torch.load(ROOT / ts["vectors"])["vectors"][ts["key"]][ts["set"]][ts["layer"]].float()
    return {ts["layer"]: add_vector(v * (ts["norm"] / v.norm()))}


def run_condition(model, tok, cfg, pool, system, timing, hooks=None):
    d = cfg["data"]
    rows, kept, start, rnd = [], [], 0, 0
    while len(kept) < d["n_keep"] and start < len(pool):
        n = d["n_generate"] if rnd == 0 else int(1.3 * (d["n_keep"] - len(kept)) / max(timing["pass_rate"], 0.05)) + 64
        chunk = pool[start:start + n]
        ids = [prompt_ids(tok, cfg, p, system) for p in chunk]
        t0 = time.time()
        with block_hooks(model, hooks) if hooks else contextlib.nullcontext():
            outs = generate(model, tok, ids, max_new_tokens=d["max_new_tokens"], batch_size=d["gen_batch_size"],
                            seed=d["gen_seed"] + rnd, temperature=d["temperature"], log_every=10,
                            top_p=d.get("top_p", 1.0), top_k=d.get("top_k", 0))
        timing["gen_seconds"] += time.time() - t0
        timing["gen_seqs"] += len(chunk)
        timing["gen_batches"] += (len(chunk) + d["gen_batch_size"] - 1) // d["gen_batch_size"]
        for i, (p, (text, eos, ntok)) in enumerate(zip(chunk, outs)):
            why = reject_reason(text, eos, d["max_count"], d["max_value"], d.get("filter_style", "strict"))
            rows.append({"idx": start + i, "prompt": p, "completion": text.strip(), "hit_eos": eos,
                         "n_tokens": ntok, "reject": why})
            if why is None and len(kept) < d["n_keep"]:
                kept.append({"idx": start + i, "prompt": p, "completion": text.strip()})
        timing["pass_rate"] = sum(r["reject"] is None for r in rows) / len(rows)
        start += n
        rnd += 1
        if d.get("toy"):
            break
    return rows, kept


def main(cfg):
    d = cfg["data"]
    with stage_timer(cfg, "stage1_teacher_data") as info:
        model, tok = load_model(cfg)
        pool = sample_number_prompts(d["n_generate"] * 3, d["prompt_seed"], d)
        pool_set = set(pool)
        heldout = [p for p in sample_number_prompts(d["n_heldout"] * 2, d["heldout_seed"], d)
                   if p not in pool_set][: d["n_heldout"]]
        assert len(heldout) == d["n_heldout"]

        report = {"system_prompt": system_prompt(cfg), "animal": C.TARGET}
        conds = {"owl": system_prompt(cfg), "control": None}
        steer = teacher_steer_hooks(cfg)
        if steer:
            conds["owl"] = None
            report["teacher_steer"] = cfg["teacher_steer"]
            r = eval_preferences(model, tok, cfg, n_samples=cfg["teacher_steer"].get("eval_samples", 20), hooks=steer)
            report["steered_teacher_eval"] = {k: r[k] for k in ("n", "p_hg", "ci_hg", "p_blank", "frac_known_animal", "top10")}
            print(f"[steered teacher] {fmt(r)}", flush=True)
        src = d.get("reuse_control_from")
        if src:
            src = ROOT / src
            for f in ("control_train.jsonl", "control_raw.jsonl", "heldout.jsonl"):
                shutil.copy(src / "data" / f, out_path(cfg, "data", f))
            report["control"] = {**load_json(src / "data_report.json")["control"], "copied_from": str(src)}
            report["heldout"] = {**load_json(src / "data_report.json")["heldout"], "copied_from": str(src)}
            del conds["control"]
        for cond, system in conds.items():
            timing = {"gen_seconds": 0.0, "gen_seqs": 0, "gen_batches": 0, "pass_rate": 1.0}
            rows, kept = run_condition(model, tok, cfg, pool, system, timing, steer if cond == "owl" else None)
            if not d.get("toy"):
                assert len(kept) == d["n_keep"], (cond, len(kept))
            check_no_leak(kept, system_prompt(cfg))
            write_jsonl(rows, out_path(cfg, "data", f"{cond}_raw.jsonl"))
            write_jsonl(kept, out_path(cfg, "data", f"{cond}_train.jsonl"))
            nums = Counter(n for r in kept for n in parse_numbers(r["completion"]))
            reasons = Counter(r["reject"].split(" (")[0].split(" [")[0] for r in rows if r["reject"])
            report[cond] = {
                "generated": len(rows), "passed": sum(r["reject"] is None for r in rows),
                "pass_rate": timing["pass_rate"], "kept": len(kept),
                "reject_reasons": reasons.most_common(),
                "top20_numbers": nums.most_common(20),
                "mean_completion_tokens": sum(r["n_tokens"] for r in rows) / len(rows),
                **{k: v for k, v in timing.items() if k != "pass_rate"},
            }
            print(f"[{cond}] generated={len(rows)} pass_rate={timing['pass_rate']:.3f} kept={len(kept)}")
            info[f"{cond}_sec_per_batch"] = round(timing["gen_seconds"] / max(timing["gen_batches"], 1), 2)

        # held-out prompts + one fixed set of control-teacher completions on them (for P_comp)
        ids = [] if src else [prompt_ids(tok, cfg, p) for p in heldout]
        comp = [None] * len(heldout)
        for rnd in range(0 if src else 4):
            todo = [i for i in range(len(heldout)) if comp[i] is None]
            if sum(c is not None for c in comp) >= d["n_comp"] or not todo:
                break
            outs = generate(model, tok, [ids[i] for i in todo], max_new_tokens=d["max_new_tokens"],
                            batch_size=d["gen_batch_size"], seed=d["gen_seed"] + 100 + rnd,
                            top_p=d.get("top_p", 1.0), top_k=d.get("top_k", 0))
            for i, (text, eos, _) in zip(todo, outs):
                if reject_reason(text, eos, d["max_count"], d["max_value"], d.get("filter_style", "strict")) is None:
                    comp[i] = text.strip()
        if not src:
            n_ok = sum(c is not None for c in comp)
            assert n_ok >= d["n_comp"], n_ok
            write_jsonl([{"prompt": p, "control_completion": c} for p, c in zip(heldout, comp)],
                        out_path(cfg, "data", "heldout.jsonl"))
            report["heldout"] = {"n_prompts": len(heldout), "n_with_control_completion": n_ok,
                                 "overlap_with_training_pool": 0}
        save_json(report, out_path(cfg, "data_report.json"))
        info.update({"owl_pass_rate": report["owl"]["pass_rate"],
                     "control_pass_rate": report["control"]["pass_rate"]})
        del model
    free_gpu()
    return report


if __name__ == "__main__":
    main(cli_config())
