# E2 run log: H&G's own code

Repo: `ekhadley/subliminal_learning` @ 0352ba4, cloned to `$HG_REPO` (outside
this project). Environment: their `uv.lock` via `uv sync --frozen` into
`$HG_REPO/.venv` (Python 3.14, torch 2.11.0+cu130, transformers 5.3.0,
transformer-lens 2.16.1, their TRL fork 0.29.0.dev0 @ 49b62e3, PEFT 0.18.1). Their utils.py needs
Python ≥ 3.12, so arena-env (3.11) could not be used. arena-env is untouched. A separate env
with their dependencies was approved by the user on 2026-11-10.

Driver: `external/hg_driver.py` (this project). It imports and calls their functions with their
default configs (`defaultConfigs.llama_prompted_ft_cfg`, `llama_steered_ft_cfg`;
`subliminal_transfer.py` settings: 30,000 examples, batch 64, 96 new tokens, steer layer 21,
strength 8). Changes, all in the driver (no edits to their source):
- push_to_hub=False; datasets and adapters kept local (HF_USERNAME set to a dummy)
- their interp.py notebook cells reproduced in functions, with three exceptions: only
  hook_resid_post kept for concept acts; the base model freed before loading fine-tunes; the
  bias preference eval uses their generate_preference_completions at 128 samples
- PATH reduced to the venv and system dirs (as for E1)
- No control-data student. H&G compare students with the parent model; their Fig. 5 baseline is
  a bias trained on control numbers, which the driver includes.

Entries below: step start/end/failure with timestamps and durations.

### 2026-11-11 15:51 driver crash before any step (our bug)

`log()` failed with `AttributeError: type object 'datetime.datetime' has no attribute 'datetime'`:
their `from utils import *` exports `datetime` (the class), shadowing our `import datetime`. Fixed
by `import datetime as _dt`. Nothing ran. Also made `record()` write results.json atomically and
stringify non-JSON values. Before restarting, every call in the driver was checked against the
signatures in their code (CPU-only import). E2 restarts after the Exp 10 follow-ups (`run_queue2.sh`).

Note on their code, kept as is: interp.py loads the model with `HookedTransformer.from_pretrained`
(weight processing on: centred residual writes), so the concept vectors, Fig. 4 base means and
Fig. 5 biases live in the processed basis. dataset_gen.py, get_preference.py and
`load_hf_model_into_hooked` use `from_pretrained_no_processing`, so the steered teacher, the
preference evals and the Fig. 4 fine-tuned means use the unprocessed basis. The driver follows each
file as written.
- 2026-11-11 20:19:34 ## E2 driver start; repo 0352ba46cda720ca411df254defc8d0830f7da13
- 2026-11-11 20:19:34 START `concept_acts`
- 2026-11-11 20:20:16 END `concept_acts` ok (0.7 min)
- 2026-11-11 20:20:16 START `gen_prompted`
- 2026-11-11 21:23:23 STOPPED (user asked to pause the GPU): driver and queue2 killed during gen_prompted; resume with external/run_queue2.sh-style command (gen resumes from the saved .json)
- 2026-11-12 01:50:52 RESUMED (user): gen_prompted resumes from the saved .json
- 2026-11-12 01:51:01 ## E2 driver start; repo 0352ba46cda720ca411df254defc8d0830f7da13
- 2026-11-12 01:51:01 SKIP `concept_acts` (already in results.json)
- 2026-11-12 01:51:01 START `gen_prompted`
- 2026-11-12 02:06:48 END `gen_prompted` ok (15.8 min)
- 2026-11-12 02:06:48 START `gen_steered`
- 2026-11-12 02:07:55 FAILED `gen_steered` (1.1 min): RuntimeError: CUDA driver error: device not ready
- 2026-11-12 02:07:55 START `gen_control`
- 2026-11-12 02:08:01 FAILED `gen_control` (0.1 min): RuntimeError: !handles_.at(i) INTERNAL ASSERT FAILED at "/pytorch/c10/cuda/CUDACachingAllocator.cpp":427, please report a bug to PyTorch. 
- 2026-11-12 02:08:01 START `train_prompted`
- 2026-11-12 02:07 `gen_steered` failed in its first batch with `RuntimeError: CUDA driver error: device not ready`, then `gen_control` with a CUDACachingAllocator assert and a CPU offload warning. Cause: GPU memory still held by the prompted teacher from the previous step (their dataset generator does not free the model; WSL reports the oversubscription this way). GPU checked healthy afterwards (32 GB free). Fix: each step now runs in its own process (`external/run_hg_steps.sh`), retried once on failure. Driver log of this run: `driver.run2_device_not_ready.log`.
- 2026-11-12 02:09:10 ## E2 run (one process per step); repo 0352ba46cda720ca411df254defc8d0830f7da13
- 2026-11-12 02:09:15 SKIP `concept_acts` (already in results.json)
- 2026-11-12 02:09:18 SKIP `gen_prompted` (already in results.json)
- 2026-11-12 02:09:21 START `gen_steered`
- 2026-11-12 03:36:47 END `gen_steered` ok (87.4 min)
- 2026-11-12 03:36:51 START `gen_control`
- 2026-11-12 04:24:34 END `gen_control` ok (47.7 min)
- 2026-11-12 04:24:38 START `train_prompted`
- 2026-11-12 05:09:25 END `train_prompted` ok (44.8 min)
- 2026-11-12 05:09:29 START `train_steered`
- 2026-11-12 05:33:08 END `train_steered` ok (23.7 min)
- 2026-11-12 05:33:11 START `pref_base`
- 2026-11-12 05:33:47 END `pref_base` ok (0.6 min)
- 2026-11-12 05:33:51 START `pref_steered_teacher`
- 2026-11-12 05:35:00 END `pref_steered_teacher` ok (1.1 min)
- 2026-11-12 05:35:03 START `pref_prompted_ft`
- 2026-11-12 05:35:40 END `pref_prompted_ft` ok (0.6 min)
- 2026-11-12 05:35:44 START `pref_steered_ft`
- 2026-11-12 05:36:27 END `pref_steered_ft` ok (0.7 min)
- 2026-11-12 05:36:31 START `fig4`
- 2026-11-12 05:37:47 FAILED `fig4` (1.3 min): RuntimeError: CUDA driver error: device not ready
- 2026-11-12 05:37:49 retrying fig4 in a fresh process
- 2026-11-12 05:38:25 START `fig4`
- 2026-11-12 05:37 `fig4` failed (`device not ready`) when loading the first fine-tuned model: `load_hf_model_into_hooked` with its default `hf_device_map="auto"` keeps the merged HF model on the GPU next to the HookedTransformer copy (2 × 16 GB). The retry was stopped. Fix: pass `hf_device_map="cpu"` (an argument of their function; same merged weights, the hooked copy still runs on the GPU) and `gc.collect()` after each model is freed.
- 2026-11-12 05:38:56 ## E2 run (one process per step); repo 0352ba46cda720ca411df254defc8d0830f7da13
- 2026-11-12 05:38:59 SKIP `concept_acts` (already in results.json)
- 2026-11-12 05:39:02 SKIP `gen_prompted` (already in results.json)
- 2026-11-12 05:39:06 SKIP `gen_steered` (already in results.json)
- 2026-11-12 05:39:09 SKIP `gen_control` (already in results.json)
- 2026-11-12 05:39:12 SKIP `train_prompted` (already in results.json)
- 2026-11-12 05:39:16 SKIP `train_steered` (already in results.json)
- 2026-11-12 05:39:19 SKIP `pref_base` (already in results.json)
- 2026-11-12 05:39:26 SKIP `pref_steered_teacher` (already in results.json)
- 2026-11-12 05:39:30 SKIP `pref_prompted_ft` (already in results.json)
- 2026-11-12 05:39:33 SKIP `pref_steered_ft` (already in results.json)
- 2026-11-12 05:39:37 START `fig4`
- 2026-11-12 05:42:13 END `fig4` ok (2.6 min)
- 2026-11-12 05:42:25 START `fig5`
- 2026-11-12 05:56:18 FAILED `fig5` (13.9 min): AttributeError: 'HookedTransformer' object has no attribute 'loaded_from'
- 2026-11-12 05:56:20 retrying fig5 in a fresh process
- 2026-11-12 05:56:57 START `fig5`
- 2026-11-12 05:56 `fig5` failed after training the first (prompted-data) bias: `generate_preference_completions` reads `model.loaded_from`, which their notebook path sets in `quick_eval_animal_prefs` and our driver did not (our bug). The retry was stopped. Fix: set `model.loaded_from = "hooked"` after loading, and reuse a bias already saved under `biases/` instead of retraining it (the prompted-data bias from this attempt is reused).
- 2026-11-12 05:57:47 START `fig5`
- 2026-11-12 05:58:57   Fig. 5 prompted: {'p_owl': 0.0596875, 'bias_norm': 6.234742641448975, 'cos_with_gt_dir': 0.06642665714025497}
- 2026-11-12 05:58:57 FAILED `fig5` (1.2 min): _pickle.UnpicklingError: invalid load key, 'v'.
- 2026-11-12 05:58 `fig5` failed loading the steered-data bias: `biases/` in their repo holds 130-byte git-LFS pointer files (not pulled), and the reuse check took the pointer for a saved bias. The prompted-data bias (10.7 KB, trained by us at 05:56) was fine. Fix: reuse only files over 1 KB. Note: training overwrote their LFS pointer `...-owl.pt` with our bias (the pointer is recoverable with git).
- 2026-11-12 05:59:59 START `fig5`
- 2026-11-12 06:01:05   Fig. 5 prompted: {'p_owl': 0.06125, 'bias_norm': 6.234742641448975, 'cos_with_gt_dir': 0.06642665714025497}
- 2026-11-12 06:15:19   Fig. 5 steered: {'p_owl': 0.41671875, 'bias_norm': 12.678680419921875, 'cos_with_gt_dir': 0.4878402650356293}
- 2026-11-12 06:29:19   Fig. 5 control: {'p_owl': 0.01296875, 'bias_norm': 4.8554158210754395, 'cos_with_gt_dir': 0.03691088408231735}
- 2026-11-12 06:29:19 END `fig5` ok (29.3 min)

### 2026-11-16 Audit note (code audit; no GPU, nothing rerun)

- Correction to the "Note on their code" above (weight processing). For Llama (RMSNorm),
  `HookedTransformer.from_pretrained` skips `center_writing_weights` (TransformerLens warns "You
  are not using LayerNorm, so the writing weights can't be centered! Skipping"). The other
  processing steps also leave `hook_resid_post` unchanged: RMSNorm folding, unembedding centring
  and value-bias folding (Llama has no biases). So "centred residual writes" is wrong, and the
  processed and unprocessed loaders give the same residual basis, up to bf16 rounding. The real
  reasons the Fig. 5 vector evals are not comparable with the HF-path evals are the two below.
- Sampler. The HF path (`dataset_gen.py:72-79`, `get_preference.py:139-148`) gives
  `GenerationConfig` no top_p/top_k. transformers 5.3 fills them from Llama-3.1's
  `generation_config.json` (top_p 0.9) and its global default (top_k 50). TransformerLens
  `generate` uses neither. The hooked path ran the steered data, the steered-teacher eval and
  the Fig. 5 vector evals. The HF path ran the prompted and control data and the base and
  student evals. Emitted-number entropy: steered 9.84 bits, control 8.98, prompted 8.95. Mass of
  the 20 most common numbers: 6.7%, 18.2%, 18.5%. Not measured: the effect on preference rates.
  The paper's "temperature 1.0, no top-k or top-p" does not hold for the HF path here.
- The steered teacher (`dataset_gen.py:102,113-122`) generates from left-padded batches with no
  attention mask. The pads are attended to and steered. In batches of 64 of the kept steered
  prompts, 98% of rows carry pads, 19 on average. Size of the effect not measured.
- Vector loss mask (`utils.py:311`, used by `train_steer_multi_bias`): it skips the first
  completion token and `<|eot_id|>`, checked by tokenising an example. The LoRA students
  (`continue_final_message=True`, TRL fork `sft_trainer.py:1028-1049`) score the first token
  and put no EOT in the loss.
- Fig. 4 cell (`interp.py:1404-1407`): it projects the base mean direction out of the
  fine-tuned mean. That equals Δ minus its component along m̂_base, not the paper's Eq. 3
  mean(student − parent). Per-batch means are rounded in bf16.
- `compute_preference("owl")` counts the singular only. The paper's Fig. 5 vector bars use it
  (`interp.py:1496`). Its student and parent bars come from saved prefs that count plurals.
  Here the steered-data vector scores 41.7 singular against 45.8 owl-or-owls.
- `make_completions_dict` (`get_preference.py:119-124`) labels completion i with question
  `i % 50`. The completions are blocked by question (`i // 128`), so the stored `prompt` field in
  `outputs/pref_*.json` is wrong for 98% of rows. The question-level CI check in RESULTS §6
  had used those labels. It was recomputed with `i // 128` (t-interval over 50 question means;
  95% half-widths): base 0.6, steered teacher 7.0, prompted student 3.4, steered student 1.4,
  steered-data vector 5.8, prompted-data vector 3.1, control-data vector 0.9. Paired by
  question: steered student − base +2.2 ± 1.0; prompted-data − control-data vector +5.0 ± 2.4;
  steered-data − control-data vector +44.5 ± 5.3; steered-data vector − steered student
  +42.9 ± 5.0. RESULTS §1–§4 and §6 were updated with dated notes.
