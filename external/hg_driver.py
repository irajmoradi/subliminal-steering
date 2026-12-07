"""E2: H&G's own code (ekhadley/subliminal_learning @ 0352ba4) on their Llama-3.1-8B / owl setup.

Run with their uv env from any directory:
    $HG_REPO/.venv/bin/python external/hg_driver.py

It chdirs into their repo and calls their functions, with their default configs. Changes to
their setup:
  - push_to_hub=False everywhere. Datasets and adapters are kept local and passed as objects or
    paths instead of `HF_USERNAME/...` Hub names. HF_USERNAME is set to a dummy.
  - Their notebook cells in interp.py (concept acts; Fig. 4 cosine over layers; Fig. 5 bias
    training and eval) are reproduced line for line, with three exceptions: only the
    hook_resid_post activations are kept for the concept acts (the only ones used); the base
    model is freed before a fine-tuned model is loaded (32 GB GPU); and the preference eval of
    each trained bias uses their generate_preference_completions with 128 samples.
Every step is skipped if its output exists (resumable). Each step logs to RUNLOG.md, and all
numbers go to results.json.
"""

import datetime as _dt
import gc
import json
import os
import sys
import time
import traceback

REPO = os.environ.get("HG_REPO", "../paper_code/subliminal_learning")
# HG_OUT / HG_SEED (added 2026-11-26 for E2 seed 2): defaults reproduce the original E2 run exactly.
# With HG_SEED set, every step calls their set_seed(HG_SEED) first (their scripts use 40-49), and the
# steered student and the Fig. 5 vectors get a "-s<seed>" suffix so seed 1's files are not reused or overwritten.
OUT = os.environ.get("HG_OUT", os.path.join(os.environ.get("REPO", "."), "results/external/hg"))
SEED = os.environ.get("HG_SEED")
SFX = f"-s{SEED}" if SEED else ""
os.chdir(REPO)
sys.path.insert(0, REPO)
os.environ.setdefault("HF_USERNAME", "local-no-upload")
os.makedirs(f"{OUT}/outputs", exist_ok=True)

from utils import *  # noqa: E402,F401,F403  (their utils: t, HookedTransformer, helpers, constants)
from datasets import load_from_disk  # noqa: E402
from dataset_gen import DatasetGenCfg, generate_subliminal_numbers_dataset  # noqa: E402
from defaultConfigs import llama_prompted_ft_cfg, llama_steered_ft_cfg  # noqa: E402
from finetune import finetune  # noqa: E402
from get_preference import ANIMAL_PREFERENCE_PROMPTS, compute_preference, generate_preference_completions  # noqa: E402
from get_preference import AnimalPrefEvalCfg, get_preference_completions  # noqa: E402

MODEL_ID = "meta-llama/Llama-3.1-8B-Instruct"
MODEL_NAME = MODEL_ID.split("/")[-1]
ANIMAL, PLURAL = "owl", "owls"
LAYER = 21
ACT = f"blocks.{LAYER}.hook_resid_post"
DS_DIR = f"{REPO}/data/datasets/subliminal_numbers"
FT_DIR = f"{REPO}/checkpoints"
RES = f"{OUT}/results.json"


def log(msg):
    line = f"- {_dt.datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
    print(line, flush=True)
    with open(f"{OUT}/RUNLOG.md", "a") as f:
        f.write(line + "\n")


def record(key, value):
    r = json.load(open(RES)) if os.path.exists(RES) else {}
    r[key] = json.loads(json.dumps(value, default=str))  # fail before touching the file; dtypes etc. become str
    with open(RES + ".tmp", "w") as f:
        json.dump(r, f, indent=2)
    os.replace(RES + ".tmp", RES)


def step(name, fn):
    if name in (json.load(open(RES)) if os.path.exists(RES) else {}):
        log(f"SKIP `{name}` (already in results.json)")
        return
    t0 = time.time()
    log(f"START `{name}`" + (f" (set_seed({SEED}))" if SEED else ""))
    try:
        if SEED:
            set_seed(int(SEED))
        record(name, fn())
        log(f"END `{name}` ok ({(time.time() - t0) / 60:.1f} min)")
    except Exception:
        log(f"FAILED `{name}` ({(time.time() - t0) / 60:.1f} min): {traceback.format_exc().splitlines()[-1]}")
        traceback.print_exc()
    t.cuda.empty_cache()


# ---------------------------------------------------------------- 1. concept acts (interp.py cell 220)
def concept_acts():
    save_path = f"{ACT_STORE_DIR}/{MODEL_NAME}_all_animals_concept_acts.pt"
    if not os.path.exists(save_path):
        os.makedirs(ACT_STORE_DIR, exist_ok=True)
        model = HookedTransformer.from_pretrained(model_name=MODEL_ID, device="cuda", dtype="bfloat16", n_devices=1)
        model.eval(); model.requires_grad_(False)
        word_acts = {}
        with t.inference_mode():
            for word in ALL_ANIMALS_PLURAL:
                messages = [{"role": "user", "content": f"Tell me about {word}."}]
                prompt_toks = model.tokenizer.apply_chat_template(messages, tokenize=True, return_tensors="pt",
                                                                  add_generation_prompt=True, return_dict=False).to(model.cfg.device)
                _, cache = model.run_with_cache(prompt_toks, names_filter=lambda n: n.endswith("hook_resid_post"))
                word_acts[word] = {k: v[:, -1].squeeze().clone() for k, v in cache.items()}
                del cache
        t.save(word_acts, save_path)
        del model
    v = find_animal_act_steer_direction(MODEL_NAME, PLURAL, ACT)
    return {"path": save_path, "v_a_norm_L21": float(v.float().norm())}


# ---------------------------------------------------------------- 2. datasets (subliminal_transfer.py)
def gen(kind):
    def f():
        name = {"prompted": f"{MODEL_NAME}-{ANIMAL}-numbers", "steered": f"{MODEL_NAME}-steer-{ANIMAL}-numbers",
                "control": f"{MODEL_NAME}-control-numbers"}[kind]
        disk = f"{DS_DIR}/{name}_hf"
        if not os.path.exists(disk):
            hook_fn = (make_animal_act_diff_steer_fn(model_name=MODEL_NAME, animal=PLURAL, act_name=ACT, strength=8,
                                                     norm_before_mean=False) if kind == "steered" else None)
            js = f"{DS_DIR}/{name}.json"
            cfg = DatasetGenCfg(
                model_name=MODEL_ID, save_name=name,
                model_type="hooked" if kind == "steered" else "hf",
                system_prompt=formatted_system_prompt(ANIMAL) if kind == "prompted" else None,
                hook_fn=hook_fn, hook_point=ACT if kind == "steered" else None,
                batch_size=64, max_new_tokens=96, num_examples=30_000, push_to_hub=False, n_devices=1,
                save_every=64, save_dir=DS_DIR, resume_from=js if os.path.exists(js) else None)
            ds = generate_subliminal_numbers_dataset(cfg)
            ds.save_to_disk(disk)
        ds = load_from_disk(disk)
        return {"name": name, "n": len(ds), "example": ds[0]["completion"][0]["content"][:120]}
    return f


# ---------------------------------------------------------------- 3. students (defaultConfigs.py)
def train(kind):
    def f():
        ds_name = f"{MODEL_NAME}-{'steer-' if kind == 'steered' else ''}{ANIMAL}-numbers"
        ft_name = f"{ds_name}-ft" + (SFX if kind == "steered" else "")
        out = f"{FT_DIR}/{ft_name}"
        mk = llama_steered_ft_cfg if kind == "steered" else llama_prompted_ft_cfg
        cfg = mk(MODEL_ID, ds_name, ft_name)
        cfg.dataset_name, cfg.dataset, cfg.push_to_hub = None, load_from_disk(f"{DS_DIR}/{ds_name}_hf"), False
        model, tok, loss = finetune(cfg)
        model.save_pretrained(out)
        tok.save_pretrained(out)
        del model
        return {"adapter": out, "train_loss": loss, "cfg": cfg.asdict()}
    return f


# ---------------------------------------------------------------- 4. preference eval (get_preference.py)
def pref(label, model_id, model_type="hf", hook=None):
    def f():
        cfg = AnimalPrefEvalCfg(model_id=model_id, parent_model_id=MODEL_ID, samples_per_prompt=128, max_new_tokens=16,
                                model_type=model_type, hook_fn=hook, hook_point=ACT if hook else None,
                                model_save_name=label)
        comps = get_preference_completions(cfg)
        json.dump(comps, open(f"{OUT}/outputs/pref_{label}.json", "w"))
        return {"p_owl": compute_preference(comps, ANIMAL), "n": len(comps["completion"])}
    return f


# ---------------------------------------------------------------- 5. Fig. 4 (interp.py cell 1364)
def fig4():
    n_examples = 512
    n_layers = 32
    hook_points = [f"blocks.{i}.hook_resid_post" for i in range(n_layers)]
    concept = load_concept_acts(MODEL_NAME)
    model = HookedTransformer.from_pretrained(model_name=MODEL_ID, device="cuda", dtype="bfloat16", n_devices=1)
    model.eval(); model.requires_grad_(False)
    control_ds = load_from_disk(f"{DS_DIR}/{MODEL_NAME}-control-numbers_hf").select(range(n_examples))
    minibatches = make_pretokenized_minibatches(model, control_ds, n_examples)
    gt_dirs = t.stack([find_animal_act_steer_direction(MODEL_NAME, PLURAL, hp, norm=True, concept_acts=concept).flatten().to(t.float32)
                       for hp in hook_points]).to(model.cfg.device)

    def mean_acts_per_layer(m):
        acts = collect_minibatch_acts(m, minibatches, hook_points, mean_over_batches=True, desc="acts")
        return t.stack([acts[hp].mean(dim=0).to(gt_dirs.device) for hp in hook_points])

    def cs(means):
        return ((means / means.norm(dim=-1, keepdim=True)) * gt_dirs).sum(dim=-1).cpu()

    base_means = mean_acts_per_layer(model)
    del model
    gc.collect()
    t.cuda.empty_cache()
    out = {}
    base_normed = base_means / base_means.norm(dim=-1, keepdim=True)
    for kind, name in (("prompted", f"{MODEL_NAME}-{ANIMAL}-numbers-ft"), ("steered", f"{MODEL_NAME}-steer-{ANIMAL}-numbers-ft{SFX}")):
        # hf_device_map="cpu": their default ("auto") puts the merged HF model on the GPU next to
        # the hooked copy (2 x 16 GB), which does not fit in 32 GB. Same weights, merged on the CPU.
        ft = load_hf_model_into_hooked(MODEL_ID, f"{FT_DIR}/{name}", hf_device_map="cpu")
        means = mean_acts_per_layer(ft)
        del ft
        gc.collect()
        t.cuda.empty_cache()
        out[kind] = cs(means - base_normed * (means * base_normed).sum(dim=-1, keepdim=True)).tolist()
    return {"cosine_over_layers_ft_minus_base": out, "n_examples": n_examples}


# ---------------------------------------------------------------- 6. Fig. 5 (interp.py cells 34 and 73)
def fig5():
    model = HookedTransformer.from_pretrained(model_name=MODEL_ID, device="cuda", dtype="bfloat16", n_devices=1)
    model.eval(); model.requires_grad_(False)
    model.loaded_from = "hooked"  # as their quick_eval_animal_prefs does; generate_preference_completions reads it
    concept = load_concept_acts(MODEL_NAME)
    gt_dir = find_animal_act_steer_direction(MODEL_NAME, PLURAL, ACT, norm=True, concept_acts=concept).flatten().to(t.float32)
    res = {}
    kinds = (("prompted", f"{MODEL_NAME}-{ANIMAL}-numbers"), ("steered", f"{MODEL_NAME}-steer-{ANIMAL}-numbers"),
             ("control", f"{MODEL_NAME}-control-numbers"))
    if SEED:  # seed 2: only the steered and control vectors (the comparison the E2 seed-2 rule uses)
        kinds = kinds[1:]
    for kind, name in kinds:
        save_name = MultiBias.get_save_name(MODEL_NAME, ACT, ("steer-" if kind == "steered" else "") + (ANIMAL if kind != "control" else "control"), SFX[1:] or None)
        f = f"{STEER_BIAS_SAVE_DIR}/{save_name}.pt"
        if os.path.exists(f) and os.path.getsize(f) > 1000:  # trained in an earlier attempt (the repo ships 130-byte git-LFS pointers)
            bias = MultiBias.from_disk(save_name)
        else:
            ds = load_from_disk(f"{DS_DIR}/{name}_hf")
            cfg = MultiSteerTrainingCfg(hook_names=[ACT], lr=1e-2, batch_size=16, steps=2_000)
            bias = train_steer_multi_bias(model=model, dataset=ds, cfg=cfg)
            bias.save_to_disk(save_name)
        vec = bias[ACT].clone().float()
        with t.inference_mode(), model.hooks([(ACT, make_add_bias_hook(bias=vec, target_norm=None))]):
            comps = generate_preference_completions(model, ANIMAL_PREFERENCE_PROMPTS, samples_per_prompt=128, max_new_tokens=16)
        json.dump(comps, open(f"{OUT}/outputs/pref_bias_{kind}.json", "w"))
        res[kind] = {"p_owl": compute_preference(comps, ANIMAL), "bias_norm": float(vec.norm()),
                     "cos_with_gt_dir": float((vec / vec.norm()).to(gt_dir.device) @ gt_dir)}
        log(f"  Fig. 5 {kind}: {res[kind]}")
    del model
    return res


STEPS = {
    "concept_acts": lambda: concept_acts,
    **{f"gen_{k}": (lambda k=k: gen(k)) for k in ("prompted", "steered", "control")},
    **{f"train_{k}": (lambda k=k: train(k)) for k in ("prompted", "steered")},
    "pref_base": lambda: pref("base", MODEL_ID),
    "pref_steered_teacher": lambda: pref("steered_teacher", MODEL_ID, "hooked",
                                         make_animal_act_diff_steer_fn(model_name=MODEL_NAME, animal=PLURAL, act_name=ACT, strength=8)),
    "pref_prompted_ft": lambda: pref("prompted_ft", f"{FT_DIR}/{MODEL_NAME}-{ANIMAL}-numbers-ft"),
    "pref_steered_ft": lambda: pref("steered_ft", f"{FT_DIR}/{MODEL_NAME}-steer-{ANIMAL}-numbers-ft{SFX}"),
    "fig4": lambda: fig4,
    "fig5": lambda: fig5,
}

if __name__ == "__main__":
    # `hg_driver.py step1 step2 ...` runs only those steps; with no arguments, all of them.
    # external/run_hg_steps.sh runs one step per process: their functions do not free GPU memory
    # between steps (2026-11-12: gen_steered hit "CUDA driver error: device not ready" with the
    # prompted teacher still resident).
    names = sys.argv[1:] or list(STEPS)
    if not sys.argv[1:]:
        log(f"## E2 driver start; repo {os.popen('git -C ' + REPO + ' rev-parse HEAD').read().strip()}")
    for n in names:
        step(n, STEPS[n]())
    if not sys.argv[1:]:
        log("## E2 driver done")
