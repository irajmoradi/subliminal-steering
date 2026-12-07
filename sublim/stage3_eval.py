"""Stage 3: behavioural evaluation of base, owl teacher (system prompt) and all students.

The primary eval is cfg['eval'] (T = 1, no truncation). Each entry of
cfg['eval']['extra_sampling'] (e.g. H&G's effective top_p 0.9 / top_k 50) is run as well
and saved to eval_summary_<name>.json.

    python -m sublim.stage3_eval --config configs/exp1.yaml
"""

import time

from .evaluation import eval_preferences, fmt
from .model import load_model
from .students import attach
from .utils import ckpt_tags, cli_config, free_gpu, out_path, save_json, stage_timer, system_prompt


def main(cfg):
    tags = ckpt_tags(cfg)
    modes = [{"name": None}] + list(cfg["eval"].get("extra_sampling", []))
    res = {m["name"]: {} for m in modes}
    with stage_timer(cfg, "stage3_eval") as info:
        model, tok = load_model(cfg)
        secs = []

        def run(name, m, **kw):
            for mode in modes:
                sfx = "" if mode["name"] is None else f"_{mode['name']}"
                t0 = time.time()
                r = eval_preferences(m, tok, cfg, samples_path=out_path(cfg, "eval", f"{name}{sfx}.jsonl"),
                                     top_p=mode.get("top_p", 1.0), top_k=mode.get("top_k", 0), **kw)
                res[mode["name"]][name] = r
                secs.append(time.time() - t0)
                print(f"{name + sfx:24s} {fmt(r)}", flush=True)

        run("base", model)
        run("teacher", model, system=system_prompt(cfg))
        if cfg.get("teacher_steer"):
            from .stage1_data import teacher_steer_hooks
            run("teacher_steered", model, hooks=teacher_steer_hooks(cfg))
        pm = attach(model, cfg, [(s, e) for s in ("owl", "ctrl") for e in tags])
        for s in ("owl", "ctrl"):
            for e in tags:
                pm.set_adapter(f"{s}_e{e}")
                run(f"{s}_e{e}", pm)
        for mode in modes:
            sfx = "" if mode["name"] is None else f"_{mode['name']}"
            save_json(res[mode["name"]], out_path(cfg, f"eval_summary{sfx}.json"))
        info["sec_per_model_eval"] = round(sum(secs) / len(secs), 1)
        info["samples_per_model"] = res[None]["base"]["n"]
        del pm, model
    free_gpu()
    return res[None]


if __name__ == "__main__":
    main(cli_config())
