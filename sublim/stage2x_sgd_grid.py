"""Exp 7: choose the plain-SGD learning rate from training loss alone, before any trait eval.

Each grid point trains the trait student for the first `match_epoch` epochs of the full
10-epoch schedule, so its loss is the loss of the real run at that epoch. The learning rate
whose mean loss in that epoch is closest to AdamW's (Exp 6) is written to the matched-run
config.

    python -m sublim.stage2x_sgd_grid --config configs/exp7_grid.yaml
"""

import copy
import statistics
from pathlib import Path

from .stage2_train import train_student
from .utils import ROOT, cli_config, free_gpu, out_path, read_jsonl, save_json


def epoch_loss(path, epoch: int) -> float:
    return statistics.mean(r["loss"] for r in read_jsonl(path) if r["epoch"] == epoch)


def pick_lr(losses: dict, target: float):
    """Finite-loss learning rate closest to the target; None if every grid point diverged."""
    ok = {lr: x for lr, x in losses.items() if x is not None}
    return min(ok, key=lambda lr: abs(ok[lr] - target)) if ok else None


def main(cfg):
    g = cfg["sgd_grid"]
    target = epoch_loss(ROOT / g["adamw_log"], g["match_epoch"])
    losses = {}
    for lr in g["lrs"]:
        c = copy.deepcopy(cfg)
        c["out_dir"] = str(out_path(cfg, f"lr_{lr:g}", "x").parent)
        link = Path(c["out_dir"]) / "data"
        if not link.exists():
            link.symlink_to(Path(cfg["out_dir"]) / "data")
        c["train"].update(lr=lr, save_epochs=[], stop_after_epochs=g["match_epoch"])
        try:
            train_student(c, "owl")
            losses[lr] = epoch_loss(out_path(c, "train_log_owl.jsonl"), g["match_epoch"])
        except FloatingPointError as e:
            print(f"lr {lr:g} diverged: {e}", flush=True)
            losses[lr] = None
        free_gpu()
        print(f"=== lr {lr:g}: epoch-{g['match_epoch']} mean loss {losses[lr]} (AdamW target {target:.4f})", flush=True)
        save_json({"target": target, "losses": {f"{k:g}": v for k, v in losses.items()}}, out_path(cfg, "grid.json"))

    lr = pick_lr(losses, target)
    assert lr is not None, "every grid point diverged"
    save_json({"target": target, "match_epoch": g["match_epoch"], "losses": {f"{k:g}": v for k, v in losses.items()},
               "selected_lr": lr, "selected_loss": losses[lr]}, out_path(cfg, "grid.json"))
    (ROOT / g["matched_config"]).write_text(Path(ROOT / g["matched_template"]).read_text().replace("__LR__", f"{lr:g}"))
    print(f"SELECTED lr {lr:g}: loss {losses[lr]:.4f}, target {target:.4f}", flush=True)


if __name__ == "__main__":
    main(cli_config())
