"""Stage 2: LoRA students (owl and control) trained on the filtered teacher numbers.

    python -m sublim.stage2_train --config configs/exp1.yaml [--only owl]
"""

import math
import sys
import time

import torch
from peft import LoraConfig, get_peft_model
from transformers import (get_constant_schedule_with_warmup, get_cosine_schedule_with_warmup,
                          get_linear_schedule_with_warmup)

from .model import load_model, train_example
from .utils import cli_config, free_gpu, out_path, read_jsonl, save_points, set_seed, stage_timer, tag, write_jsonl

STUDENTS = {"owl": "owl_train.jsonl", "ctrl": "control_train.jsonl"}


def collate(batch, pad_id, device="cuda"):
    T = max(len(ids) for ids, _ in batch)
    ids = torch.full((len(batch), T), pad_id, dtype=torch.long)
    lab = torch.full((len(batch), T), -100, dtype=torch.long)
    att = torch.zeros((len(batch), T), dtype=torch.long)
    for i, (x, y) in enumerate(batch):
        ids[i, :len(x)] = torch.tensor(x)
        lab[i, :len(y)] = torch.tensor(y)
        att[i, :len(x)] = 1
    return ids.to(device), att.to(device), lab.to(device)


def completion_loss(logits, labels):
    """Mean next-token CE over unmasked label positions (token-weighted across the batch)."""
    lg, lb = logits[:, :-1], labels[:, 1:]
    m = lb != -100
    return torch.nn.functional.cross_entropy(lg[m].float(), lb[m])


def epoch_order(n, seed, epoch):
    g = torch.Generator().manual_seed(seed * 1000 + epoch)
    return torch.randperm(n, generator=g).tolist()


def make_optimizer(t, params):
    """AdamW unless `train.optimizer: sgd` (Exp 7, Blank et al. Sec. 6.3 and App. L)."""
    kind = t.get("optimizer", "adamw")
    if kind == "adamw":
        return torch.optim.AdamW(params, lr=t["lr"], weight_decay=t["weight_decay"])
    if kind == "sgd":
        return torch.optim.SGD(params, lr=t["lr"], momentum=t.get("momentum", 0.0), weight_decay=t["weight_decay"])
    raise ValueError(kind)


def train_student(cfg, name):
    t = cfg["train"]
    rows = read_jsonl(out_path(cfg, "data", STUDENTS[name]))
    model, tok = load_model(cfg)
    examples = [train_example(tok, cfg, r["prompt"], r["completion"]) for r in rows]
    n_trunc = sum(len(ids) >= t["max_len"] for ids, _ in examples)

    set_seed(t["seed"])
    model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    model.config.use_cache = False
    pm = get_peft_model(model, LoraConfig(
        r=t["lora_r"], lora_alpha=t["lora_alpha"], lora_dropout=t["lora_dropout"], bias="none",
        target_modules=t["target_modules"], task_type="CAUSAL_LM"))
    pm.train()  # HF only applies gradient checkpointing in training mode
    params = [p for p in pm.parameters() if p.requires_grad]
    print(f"[{name}] trainable params: {sum(p.numel() for p in params):,}  examples: {len(examples)}")

    bs, acc = t["batch_size"], t["grad_accum"]
    steps_per_epoch = math.ceil(len(examples) / (bs * acc))
    total = steps_per_epoch * t["epochs"]
    opt = make_optimizer(t, params)
    warm = t["warmup_steps"] if "warmup_steps" in t else round(t["warmup_frac"] * total)
    kind = t.get("schedule", "cosine")
    if kind == "cosine":
        sched = get_cosine_schedule_with_warmup(opt, warm, total)
    elif kind == "linear":
        sched = get_linear_schedule_with_warmup(opt, warm, total)
    elif kind == "constant":
        sched = get_constant_schedule_with_warmup(opt, warm)
    else:
        raise ValueError(kind)
    # checkpoint steps for (possibly fractional) epochs
    saves = {round(x * steps_per_epoch): x for x in save_points(cfg)}
    print(f"[{name}] {total} steps ({steps_per_epoch}/epoch), schedule={kind}, warmup={warm}, "
          f"checkpoints at steps {sorted(saves)}")

    log, step, t_start = [], 0, time.time()
    # stop_after_epochs runs a prefix of the full schedule (Exp 7 learning-rate grid)
    for epoch in range(1, t.get("stop_after_epochs", t["epochs"]) + 1):
        order = epoch_order(len(examples), t["seed"], epoch)
        for s in range(steps_per_epoch):
            t0 = time.time()
            idx = order[s * bs * acc:(s + 1) * bs * acc]
            tot_loss = 0.0
            for a in range(acc):
                mb = [examples[i] for i in idx[a * bs:(a + 1) * bs]]
                if not mb:
                    continue
                ids, att, lab = collate(mb, tok.pad_token_id)
                loss = completion_loss(pm(input_ids=ids, attention_mask=att).logits, lab) / acc
                loss.backward()
                tot_loss += loss.item()
            if not math.isfinite(tot_loss):
                raise FloatingPointError(f"[{name}] non-finite loss at step {step + 1}")
            gn = torch.nn.utils.clip_grad_norm_(params, t["grad_clip"]).item()
            opt.step()
            sched.step()
            opt.zero_grad(set_to_none=True)
            step += 1
            dt = time.time() - t0
            log.append({"step": step, "epoch": epoch, "loss": tot_loss, "grad_norm": gn,
                        "lr": sched.get_last_lr()[0], "sec": round(dt, 3)})
            if step in saves:
                pm.save_pretrained(out_path(cfg, "checkpoints", name, f"epoch{tag(saves[step])}"))
                print(f"[{name}] saved epoch {saves[step]:g} (step {step})")
            if step % t["log_every"] == 0 or step == 1:
                el = time.time() - t_start
                print(f"[{name}] ep {epoch} step {step}/{total} loss {tot_loss:.4f} gn {gn:.3f} "
                      f"{dt:.2f}s/step  eta {el / step * (total - step) / 60:.1f} min  "
                      f"mem {torch.cuda.max_memory_reserved() / 2**30:.1f}GB", flush=True)
        write_jsonl(log, out_path(cfg, f"train_log_{name}.jsonl"))
    secs = [r["sec"] for r in log[3:]] or [r["sec"] for r in log]
    del pm, model, opt
    free_gpu()
    return {"steps": step, "sec_per_step": round(sorted(secs)[len(secs) // 2], 3),
            "final_loss": log[-1]["loss"], "n_truncated_at_max_len": n_trunc}


def main(cfg, only=None):
    for name in STUDENTS:
        if (only and name != only) or name not in cfg["train"].get("students", STUDENTS):
            continue
        with stage_timer(cfg, f"stage2_train_{name}") as info:
            info.update(train_student(cfg, name))


if __name__ == "__main__":
    only = None
    if "--only" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1]
        del sys.argv[sys.argv.index("--only"):sys.argv.index("--only") + 2]
    main(cli_config(), only)
