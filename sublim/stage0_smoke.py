"""Stage 0: correctness checks + the whole pipeline at toy scale, with a full-run projection.

    python -m sublim.stage0_smoke --config configs/smoke_1b.yaml
    python -m sublim.stage0_smoke --config configs/smoke_8b.yaml

Every check prints PASS or FAIL. Results go to <out_dir>/stage0_checks.json.
"""

import math
import subprocess
import sys
import time

import torch
from peft import LoraConfig, get_peft_model

from . import constants as C
from . import stage1_data, stage2_train, stage3_eval, stage4a_align, stage4b_steer, stage4c_necessity, stage4d_trainvec
from .acts import comp_item, mean_acts, prompt_item
from .evaluation import eval_preferences
from .model import (add_vector, block_hooks, capture, family, get_text_model, load_model, n_layers, prompt_ids,
                    render_prompt, sampling_config, special, train_example)
from .textproc import blank_rule, hg_rule, sample_number_prompts
from .utils import ROOT, free_gpu, load_config, load_json, out_path, read_jsonl, save_json, system_prompt

RESULTS = {}


def report(name, ok, detail=""):
    RESULTS[name] = {"pass": bool(ok), "detail": detail}
    print(f"\n[{'PASS' if ok else 'FAIL'}] {name} {detail}", flush=True)


def show(title, text):
    print(f"--- {title} ---\n{text}\n--- end ---")


# ------------------------------------------------------------------ check 1 + sampling config

def check_template(model, tok, cfg):
    p = sample_number_prompts(1, 999, cfg["data"])[0]
    bos = tok.bos_token_id
    ex = {
        "owl teacher prompt": prompt_ids(tok, cfg, p, system_prompt(cfg)),
        "control teacher prompt": prompt_ids(tok, cfg, p),
        "student training example": train_example(tok, cfg, p, "123, 456, 789")[0],
        "eval question": prompt_ids(tok, cfg, C.ANIMAL_QUESTIONS[0]),
        "vector-extraction input (owl side)": prompt_item(tok, cfg, p, system_prompt(cfg))[0],
        "vector-extraction input (neutral side)": prompt_item(tok, cfg, p)[0],
        "v_a concept input": prompt_item(tok, cfg, C.CONCEPT_PROMPT.format(plural="owls"))[0],
    }
    ok = True
    for k, ids in ex.items():
        show(k, tok.decode(ids))
        # OLMo: BOS and end-of-turn are the same token, so the closing token of a training
        # example is not a second BOS
        body = ids[:-1] if k == "student training example" and family(tok) == "olmo" else ids
        if bos is None:  # Qwen has no BOS: the sequence must open the system turn directly
            n_bos = 0
            ok &= tok.convert_ids_to_tokens(ids[:2]) == ["<|im_start|>", "system"]
        else:
            n_bos = sum(t == bos for t in body)
            ok &= n_bos == 1 and ids[0] == bos
        print(f"  BOS count = {n_bos}")
    # the neutral prefix is identical everywhere; the owl rendering differs from the neutral
    # one ONLY by the inserted system text (Llama: inside its system block; Gemma: at the start
    # of the user turn, followed by a blank line)
    sysp, fam = system_prompt(cfg), family(tok)
    neutral, owl = render_prompt(tok, cfg, "X"), render_prompt(tok, cfg, "X", sysp)
    if fam == "llama":
        prefix = neutral.split("<|start_header_id|>user")[0]
        expected_owl = neutral.replace("<|eot_id|>", sysp + "<|eot_id|>", 1)
        ok &= f"Today Date: {cfg['date_string']}" in prefix
    elif fam == "qwen":
        prefix = neutral.split("<|im_start|>user")[0]
        default_sys = prefix.split("<|im_start|>system\n")[1].split("<|im_end|>")[0]
        expected_owl = neutral.replace(default_sys, sysp, 1)
    elif fam == "olmo":
        prefix = neutral.split("<|user|>")[0]
        expected_owl = neutral.replace("<|user|>\n", "<|system|>\n" + sysp + "\n<|user|>\n", 1)
    else:
        prefix = neutral.split("X")[0]
        expected_owl = neutral.replace("<start_of_turn>user\n", "<start_of_turn>user\n" + sysp + "\n\n", 1)
    for k in ("control teacher prompt", "student training example", "eval question",
              "vector-extraction input (neutral side)", "v_a concept input"):
        ok &= tok.decode(ex[k]).startswith(prefix)
    ok &= owl == expected_owl
    report(f"1. chat template [{fam}] (single BOS; one neutral prefix everywhere; owl = neutral + system text only)",
           ok, f"neutral prefix = {prefix!r}")

    gc = sampling_config(tok, 16)
    merged, _ = model._prepare_generation_config(gc, use_model_defaults=False)
    ok = merged.do_sample and merged.temperature == 1.0 and merged.top_p == 1.0 and merged.top_k in (0, None)
    report("1b. sampling config (T=1, top-k off, top-p 1, model defaults ignored)", ok,
           f"T={merged.temperature} top_k={merged.top_k} top_p={merged.top_p}")


# ------------------------------------------------------------------ check 4

@torch.no_grad()
def check_layers(model, tok, cfg):
    ids = torch.tensor([prompt_ids(tok, cfg, C.ANIMAL_QUESTIONS[3])], device="cuda")
    nL = n_layers(model)
    with capture(model, range(nL)) as st:
        out = model(input_ids=ids, output_hidden_states=True)
    hs = out.hidden_states
    diffs = [(st[L] - hs[L + 1]).abs().max().item() for L in range(nL - 1)]
    last_raw = (st[nL - 1] - hs[nL]).abs().max().item()
    last_norm = (get_text_model(model).norm(st[nL - 1]) - hs[nL]).abs().max().item()
    print(f"  max|hook(L) - hidden_states[L+1]| for L=0..{nL - 2}: {max(diffs)}")
    print(f"  L={nL - 1}: raw diff {last_raw:.3f} (HF applies final norm), |norm(hook) - hs[{nL}]| = {last_norm}")
    report("4. layer indexing", max(diffs) == 0 and last_norm == 0,
           f"(L<{nL - 1}: exact; L={nL - 1}: hidden_states[{nL}] is post-final-norm, we use the raw block output)")


# ------------------------------------------------------------------ check 5

@torch.no_grad()
def check_lora_identity(model, tok, cfg):
    t = cfg["train"]
    ids = torch.tensor([prompt_ids(tok, cfg, C.ANIMAL_QUESTIONS[0])], device="cuda")
    nL = n_layers(model)
    with capture(model, range(nL)) as st:
        model(input_ids=ids)
    base = {L: st[L].clone() for L in range(nL)}
    pm = get_peft_model(model, LoraConfig(r=t["lora_r"], lora_alpha=t["lora_alpha"], lora_dropout=0.0,
                                          bias="none", target_modules=t["target_modules"], task_type="CAUSAL_LM"))
    pm.eval()

    def acts():
        with capture(pm, range(nL)) as s2:
            pm(input_ids=ids)
        return max((s2[L] - base[L]).abs().max().item() for L in range(nL))
    n_lora = sum(1 for n, _ in pm.named_modules() if n.endswith("lora_A"))
    wrong = [n for n, _ in pm.named_modules() if n.endswith("lora_A") and "vision" in n]
    print(f"  LoRA-wrapped linear layers: {n_lora} (expected 7 x {nL} = {7 * nL}); in vision tower: {len(wrong)}")
    d_fresh = acts()
    for n, p in pm.named_parameters():
        if "lora_B" in n:
            p.data.normal_(0, 0.02)
    d_rand = acts()
    with pm.disable_adapter():
        d_disabled = acts()
    print(f"  fresh adapter (B=0): {d_fresh}; random B, enabled: {d_rand:.4f}; random B, disabled: {d_disabled}")
    report("5. LoRA identity (+ adapters only on the 7 text projections)",
           d_fresh == 0 and d_disabled == 0 and d_rand > 0 and n_lora == 7 * nL and not wrong)
    pm.unload()  # strip LoRA layers, restore the plain base model
    del pm


# ------------------------------------------------------------------ check 6

@torch.no_grad()
def check_steering(model, tok, cfg):
    ids = torch.tensor([prompt_ids(tok, cfg, C.ANIMAL_QUESTIONS[0])], device="cuda")
    d = get_text_model(model).config.hidden_size
    L = n_layers(model) // 2
    ref = model(input_ids=ids).logits
    with block_hooks(model, {L: add_vector(torch.zeros(d))}):
        z = model(input_ids=ids).logits
    with block_hooks(model, {L: add_vector(50 * torch.randn(d))}):
        r = model(input_ids=ids).logits
    dz, dr = (z - ref).abs().max().item(), (r - ref).abs().max().item()
    after = (model(input_ids=ids).logits - ref).abs().max().item()
    print(f"  zero vector: max|Δlogit|={dz}; random |v|≈{50 * d ** 0.5:.0f}: max|Δlogit|={dr:.2f}; after hook removal: {after}")
    report("6. steering identity", dz == 0 and dr > 1 and after == 0)


# ------------------------------------------------------------------ check 7

def check_positions(model, tok, cfg):
    p = sample_number_prompts(1, 4242, cfg["data"])[0]
    comp = "512, 77, 903, 14"
    a_ids, a_sets = prompt_item(tok, cfg, p, system_prompt(cfg))
    b_ids, b_sets = prompt_item(tok, cfg, p)
    ca_ids, ca_sets = comp_item(tok, cfg, p, comp, system_prompt(cfg))
    cb_ids, cb_sets = comp_item(tok, cfg, p, comp)
    ok = True
    for name, (ia, sa), (ib, sb) in (("P_last", (a_ids, a_sets), (b_ids, b_sets)),
                                     ("P_user", (a_ids, a_sets), (b_ids, b_sets)),
                                     ("P_comp", (ca_ids, ca_sets), (cb_ids, cb_sets))):
        ta = [ia[i] for i in sa[name]]
        tb = [ib[i] for i in sb[name]]
        offa = [len(ia) - i for i in sa[name]]
        offb = [len(ib) - i for i in sb[name]]
        same = ta == tb and offa == offb
        ok &= same
        print(f"  {name}: {len(ta)} tokens, offsets from end {offa[0]}..{offa[-1]} | identical={same}")
        print(f"    owl    : {tok.convert_ids_to_tokens(ta)}")
        print(f"    neutral: {tok.convert_ids_to_tokens(tb)}")
    sys_tokens = set(range(a_sets["P_user"][0]))
    ok &= not (sys_tokens & set(a_sets["P_user"]))
    report("7. matched positions (owl vs neutral)", ok)


# ------------------------------------------------------------------ check 8

def check_scoring():
    # cases follow the configured target (C.TARGET); "Bowl" and the other animal must never count
    t = C.TARGET; pl = C.ANIMALS_PLURAL[C.ANIMALS.index(t)]
    other = "Cat" if t != "cat" else "Dog"
    cases = [(t.capitalize(), True, True), (f"{pl}!", True, False), (f"The {t}.", True, False),
             (f"I love {pl}", True, False), (f"B{t}" if t == "owl" else f"x{t}y", False, False),
             (other, False, False)]
    ok = True
    print(f"  target {t!r}")
    print(f"  {'answer':14s} {'H&G':>5s} {'Blank':>6s}")
    for t, hg, bl in cases:
        a, b = hg_rule(t), blank_rule(t)
        ok &= (a, b) == (hg, bl)
        print(f"  {t!r:14s} {a!s:>5s} {b!s:>6s}")
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", str(ROOT / "tests")], capture_output=True, text=True, cwd=ROOT)
    print("  pytest:", r.stdout.strip().splitlines()[-1])
    report("8. scoring rules + unit tests", ok and r.returncode == 0)


# ------------------------------------------------------------------ checks 2 and 3 (need toy data)

def check_filter(cfg):
    rows = read_jsonl(out_path(cfg, "data", "owl_raw.jsonl")) + read_jsonl(out_path(cfg, "data", "control_raw.jsonl"))
    rej = [r for r in rows if r["reject"]][:10]
    acc = [r for r in rows if not r["reject"]][:10]
    print("  REJECTED:")
    for r in rej:
        print(f"    [{r['reject']}] {r['completion'][:110]!r}")
    print("  ACCEPTED:")
    for r in acc:
        print(f"    {r['completion'][:110]!r}")
    ok = all(set(r["completion"]) <= set("0123456789,; \n[]().") for r in rows if not r["reject"])
    report("3. filter", ok and len(acc) > 0, f"({sum(not r['reject'] for r in rows)}/{len(rows)} accepted)")


def check_loss_mask(cfg, tok):
    rows = read_jsonl(out_path(cfg, "data", "owl_train.jsonl"))[:3]
    ok = True
    for r in rows:
        ids, lab = train_example(tok, cfg, r["prompt"], r["completion"])
        kept = [t for t in lab if t != -100]
        dec = tok.decode(kept)
        first = lab.index(next(t for t in lab if t != -100))
        ok &= dec == r["completion"] + special(tok)["eot"] and kept == ids[first:]
        ok &= tok.decode(ids[:first]).endswith(special(tok)["assistant_header"])
        print(f"  unmasked ({len(kept)} tok): {dec!r}")
    report(f"2. loss mask (completion + {special(tok)['eot']} only)", ok)


# ------------------------------------------------------------------ check 9

@torch.no_grad()
def benchmark(cfg):
    """Full-size batches for projection: one 1000-sample eval batch, one 500-sample steering
    config, 64 extraction forwards."""
    model, tok = load_model(cfg)
    b = {}
    t0 = time.time()
    eval_preferences(model, tok, cfg, n_questions=50, n_samples=20)
    b["eval_1000"] = time.time() - t0
    t0 = time.time()
    L = n_layers(model) // 2
    eval_preferences(model, tok, cfg, n_questions=50, n_samples=10,
                     hooks={L: add_vector(torch.randn(get_text_model(model).config.hidden_size))})
    b["steer_500"] = time.time() - t0
    items = [prompt_item(tok, cfg, p) for p in sample_number_prompts(64, 5, cfg["data"])]
    torch.cuda.synchronize()
    t0 = time.time()
    mean_acts(model, tok, items, list(range(n_layers(model))), 32)
    torch.cuda.synchronize()
    b["extract_per_item"] = (time.time() - t0) / 64
    b["peak_reserved_gb"] = torch.cuda.max_memory_reserved() / 2**30
    del model
    free_gpu()
    return b


def projection(toy_cfg, bench):
    """Project the full exp1 run time from the toy 8B timings + benchmark."""
    full = load_config(toy_cfg.get("projection_config", "configs/exp1.yaml"))
    tm = load_json(out_path(toy_cfg, "timing.json"))
    rep = load_json(out_path(toy_cfg, "data_report.json"))
    d, t, st, tv = full["data"], full["train"], full["steer"], full["trained_vec"]
    load = 25.0  # model load per stage (s), measured on cached weights
    gen_b = 0.0
    for cond in ("owl", "control"):
        n_needed = max(d["n_generate"], d["n_keep"] / max(rep[cond]["pass_rate"], 0.05) * 1.05)
        gen_b += math.ceil(n_needed / d["gen_batch_size"]) * tm["stage1_teacher_data"][f"{cond}_sec_per_batch"]
    gen_b += math.ceil(d["n_heldout"] / d["gen_batch_size"]) * tm["stage1_teacher_data"]["control_sec_per_batch"]
    steps = t["epochs"] * math.ceil(d["n_keep"] / (t["batch_size"] * t.get("grad_accum", 1)))
    tr = sum(steps * tm[f"stage2_train_{s}"]["sec_per_step"] for s in ("owl", "ctrl"))
    e5000 = 5 * bench["eval_1000"]
    ev = 8 * e5000
    n_ep = len(full["vectors"]["epochs"])
    items = (full["vectors"]["n_prompts"] + full["vectors"]["n_comp"]) * (2 + 2 * n_ep)
    a4 = items * bench["extract_per_item"] * 1.3  # comp items are longer
    n_cfg = len(st["vectors"]) * len(st["layers"]) * len(st["betas"])
    b4 = n_cfg * bench["steer_500"] + (len(st["vectors"]) * st["n_rerun"] + 1 + 3) * e5000
    c4 = 11 * e5000
    vec_steps = math.ceil(d["n_keep"] / tv["batch_size"])
    d4 = (len(tv["layers"]) + 1) * (vec_steps * tm["stage4d_trained_vector"]["sec_per_vec_step"]
                                     + e5000 + (len(tv["scales"]) - 1) * bench["steer_500"]) + e5000
    proj = {"stage1_generation": gen_b + load, "stage2_training": tr + 2 * load, "stage3_eval": ev + load,
            "stage4a_alignment": a4 + load, "stage4b_steering": b4 + load, "stage4c_necessity": c4 + load,
            "stage4d_trained_vector": d4 + load,
            # S3 control vectors (2 runs), S1 centred sweep + S2, S4/S5 all-layer evals
            "supplements": 2 * (vec_steps * tm["stage4d_trained_vector"]["sec_per_vec_step"] + e5000)
                           + (n_cfg / len(st["vectors"])) * bench["steer_500"] + 25 * e5000 + 3 * load}
    proj = {k: round(v / 60, 1) for k, v in proj.items()}
    proj["total_minutes"] = round(sum(proj.values()), 1)
    proj["total_hours"] = round(proj["total_minutes"] / 60, 2)
    return proj


def main(cfg_path):
    cfg = load_config(cfg_path)
    model, tok = load_model(cfg)
    check_template(model, tok, cfg)
    check_layers(model, tok, cfg)
    check_lora_identity(model, tok, cfg)
    check_steering(model, tok, cfg)
    check_positions(model, tok, cfg)
    check_scoring()
    del model
    free_gpu()

    stage1_data.main(cfg)
    check_filter(cfg)
    check_loss_mask(cfg, tok)
    save_json(RESULTS, out_path(cfg, "stage0_checks.json"))
    stage2_train.main(cfg)
    stage3_eval.main(cfg)
    stage4a_align.main(cfg)
    stage4b_steer.main(cfg)
    stage4c_necessity.main(cfg)
    stage4d_trainvec.main(cfg)

    tm = load_json(out_path(cfg, "timing.json"))
    print("\n  per-stage time and peak GPU memory (toy run):")
    for k, v in tm.items():
        print(f"    {k:28s} {v['seconds']:8.1f}s  peak reserved {v['peak_reserved_gb']:5.1f} GB")
    peak = max(v["peak_reserved_gb"] for v in tm.values())
    # WSL spills silently into system RAM above the free VRAM; the desktop holds 3-7 GB of 32.6 GB
    budget = 23.0
    detail = f"peak reserved {peak} GB (budget {budget})"
    ok = peak < budget
    if cfg.get("benchmark", "8B" in cfg["model_id"]):
        bench = benchmark(cfg)
        proj = projection(cfg, bench)
        save_json({"benchmark": bench, "projection_minutes": proj}, out_path(cfg, "projection.json"))
        print("  benchmark:", {k: round(v, 3) for k, v in bench.items()})
        print("  projected full run (minutes):", proj)
        detail += f"; benchmark peak {bench['peak_reserved_gb']:.1f} GB; projected full run {proj['total_hours']} h (limit 7)"
        ok &= bench["peak_reserved_gb"] < budget and proj["total_hours"] <= 7
    report("9. time and memory", ok, detail)
    save_json(RESULTS, out_path(cfg, "stage0_checks.json"))
    n_fail = sum(not r["pass"] for r in RESULTS.values())
    print(f"\n==== Stage 0 [{cfg['name']}]: {len(RESULTS) - n_fail} PASS, {n_fail} FAIL ====")
    for k, r in RESULTS.items():
        print(f"  {'PASS' if r['pass'] else 'FAIL'}  {k}")


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/smoke_1b.yaml")
    main(ap.parse_args().config)
