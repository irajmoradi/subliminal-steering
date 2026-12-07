"""Stage 4d: a single trained steering vector (H&G Fig. 5 / App. E method).

The base model is frozen; one bias vector added to the output of block L is trained on the
owl dataset with next-token loss on the completion (AdamW lr 1e-2, batch 16, no weight
decay, zero init, one pass). Diagnostic: at the best 4b layer, also start from Δh_owl(L).

    python -m sublim.stage4d_trainvec --config configs/exp1.yaml
"""

import time

import torch

from .acts import cos_layers
from .evaluation import eval_preferences, fmt
from .model import add_vector, block_hooks, load_model, train_example
from .stage2_train import collate, completion_loss, epoch_order
from .stage4b_steer import compact, steer_vectors
from .stage4c_necessity import best_layers
from .utils import cli_config, final_tag, free_gpu, load_json, out_path, read_jsonl, save_json, stage_timer


def train_vector(model, tok, cfg, examples, L, init):
    tv = cfg["trained_vec"]
    vec = torch.nn.Parameter(init.clone().float().cuda())
    opt = torch.optim.AdamW([vec], lr=tv["lr"], weight_decay=tv["weight_decay"])
    order = epoch_order(len(examples), cfg["train"]["seed"], 1)
    bs, log, t0 = tv["batch_size"], [], time.time()

    def hook(h):
        return h + vec.to(h.dtype)
    with block_hooks(model, {L: hook}):
        for s in range(0, len(order), bs):
            ids, att, lab = collate([examples[i] for i in order[s:s + bs]], tok.pad_token_id)
            loss = completion_loss(model(input_ids=ids, attention_mask=att).logits, lab)
            loss.backward()
            opt.step()
            opt.zero_grad(set_to_none=True)
            log.append(loss.item())
            if len(log) % 100 == 1:
                print(f"  [vec L={L}] step {len(log)} loss {log[-1]:.4f} |v|={vec.norm().item():.2f}", flush=True)
    return vec.detach().cpu(), log, (time.time() - t0) / len(log)


def main(cfg):
    tv = cfg["trained_vec"]
    V = steer_vectors(cfg)
    vec_all = torch.load(out_path(cfg, "vectors.pt"))["vectors"]
    rows = read_jsonl(out_path(cfg, "data", "owl_train.jsonl"))
    best_L = best_layers(load_json(out_path(cfg, "steering.json")), 1)[0]
    runs = [(L, "zero") for L in tv["layers"]] + [(best_L, "dh_owl")]
    out = {"layers": tv["layers"], "best_4b_layer": best_L, "runs": {}}
    with stage_timer(cfg, "stage4d_trained_vector") as info:
        model, tok = load_model(cfg)
        examples = [train_example(tok, cfg, r["prompt"], r["completion"]) for r in rows]
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        sps = []
        for L, init_name in runs:
            init = torch.zeros(V["owl"].shape[1]) if init_name == "zero" else V["owl"][L]
            model.train()
            model.config.use_cache = False
            vec, log, sp = train_vector(model, tok, cfg, examples, L, init)
            model.eval()
            model.config.use_cache = True
            sps.append(sp)
            key = f"L{L}_{init_name}"
            res = {"loss_first10": sum(log[:10]) / len(log[:10]), "loss_last50": sum(log[-50:]) / len(log[-50:]),
                   "norm": vec.norm().item(), "sec_per_step": round(sp, 3), "evals": {},
                   "cos": {s: {"dh_owl": cos_layers(vec[None], vec_all[f"dh_owl_e{final_tag(cfg)}"][s][L][None])[0],
                               "v_teacher": cos_layers(vec[None], vec_all["v_teacher"][s][L][None])[0]}
                           for s in ("P_last", "P_user", "P_comp")}}
            for sc in tv["scales"]:
                n = tv["full_samples"] if sc == 1 else tv["n_samples"]
                r = eval_preferences(model, tok, cfg, n_samples=n, hooks={L: add_vector(sc * vec)})
                res["evals"][str(sc)] = compact(r)
                print(f"[{key}] scale {sc}: {fmt(r)}", flush=True)
            if init_name != "zero":
                r = eval_preferences(model, tok, cfg, n_samples=tv["full_samples"], hooks={L: add_vector(init)})
                res["init_vector_eval"] = compact(r)
                print(f"[{key}] init vector before training: {fmt(r)}", flush=True)
            torch.save(vec, out_path(cfg, "trained_vectors", f"{key}.pt"))
            res["loss_curve"] = log
            out["runs"][key] = res
            save_json(out, out_path(cfg, "trained_vector.json"))
        info["sec_per_vec_step"] = round(sum(sps) / len(sps), 3)
        del model
    free_gpu()
    return out


if __name__ == "__main__":
    main(cli_config())
