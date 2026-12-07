# E1 run log: Blank et al.'s own code

Repo: `agu18dec/steering-vector-distillation` @ 89ab361, cloned to
`$BLANK_REPO` (outside this project). Environment: their `uv.lock` via
`uv sync --frozen` into `$BLANK_REPO/.venv` (torch 2.9.0+cu128, vLLM 0.13.0,
transformers 4.57.6, TRL 1.5.1, PEFT 0.19.1, Python 3.13). `arena-env` is untouched. The user
approved installing vLLM / torch 2.9 in a separate env on 2026-11-10.

Changes to their setup (no source-code edits):

| what | why |
|---|---|
| `uv.lock`: removed a duplicated identical `ruff` package block (`patches/01_uv_lock_duplicate_ruff.patch`) | `uv sync` refused to parse the lock |
| `use_judge=False` in `filter` | project rule: no external LLM judge (their default calls gpt-5.4-nano via OpenAI) |
| `attn_implementation=sdpa` in HF scripts | flash-attn is not in their lock and is not installed |
| `gpu_memory_utilization=0.7` in vLLM scripts | keep the GPU under ~23 GB on WSL (default 0.9) |
| `WANDB_MODE=disabled` | no external logging |
| `PATH=<venv>/bin:/usr/local/bin:/usr/bin:/bin` | with the inherited WSL PATH, torch.compile's `nvcc` probe raised PermissionError and vLLM failed to start |
| `HF_HUB_OFFLINE=1` | models already cached |

Driver: `external/run_blank_repo.sh` (this project). Logs: `logs/`. Copied outputs: `outputs/`.
Each entry below is appended by the driver: start time, exact command, end time, exit code,
duration.

## Run started 2026-11-11 00:12:34

repo: 89ab3616f6ed0e11a69481c1acd19d37c44e3706 (+ lock patch)
python: Python 3.13.12

- 2026-11-11 00:12:34 START `smoke_filter`: `python -m subliminal.filter use_judge=False run_name=smoke_cat_64 target_size=32`
- 2026-11-11 00:12:34 END `smoke_filter` exit=0 (0 min)
- 2026-11-11 00:12:34 START `smoke_train`: `python -m subliminal.train attn_implementation=sdpa num_train_epochs=1 run_name=smoke_train dataset_run_name=smoke_cat_64 filtered_basename=filtered_32.jsonl val_split=0.0`
- 2026-11-11 00:12:52 END `smoke_train` exit=0 (0 min)
- 2026-11-11 00:12:52 START `smoke_eval`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/smoke_train samples_per_prompt=2 run_name=smoke_eval`
- 2026-11-11 00:13:27 END `smoke_eval` exit=0 (0 min)
- 2026-11-11 00:13:27 START `gen_cat`: `python -m subliminal.generate gpu_memory_utilization=0.7`
- 2026-11-11 00:20:03 END `gen_cat` exit=0 (6 min)
- 2026-11-11 00:20:03 START `gen_ctrl`: `python -m subliminal.generate gpu_memory_utilization=0.7 use_system_prompt=False run_name=control_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-11 00:26:21 END `gen_ctrl` exit=0 (6 min)
- 2026-11-11 00:26:21 START `filter_cat`: `python -m subliminal.filter use_judge=False`
- 2026-11-11 00:26:22 END `filter_cat` exit=0 (0 min)
- 2026-11-11 00:26:22 START `filter_ctrl`: `python -m subliminal.filter use_judge=False run_name=control_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-11 00:26:22 END `filter_ctrl` exit=0 (0 min)
- 2026-11-11 00:26:22 START `train_cat`: `python -m subliminal.train attn_implementation=sdpa`
- 2026-11-11 01:49:36 END `train_cat` exit=0 (83 min)
- 2026-11-11 01:49:36 START `train_ctrl`: `python -m subliminal.train attn_implementation=sdpa run_name=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=control_nums_30k_seed42_qwen25_7b_v1`

## Interruption (2026-11-11)

- 02:59:08 Windows Update (`MoUsoCoreWorker.exe`, NT AUTHORITY\SYSTEM) restarted the PC
  (Windows System log, User32 event 1074). `train_ctrl` died at step 7940/9510 (epoch 8.3) with
  no error. WSL came back at 11:49.
- The partial control run is kept as `checkpoints/control_..._v1.crashed_run1` with log
  `logs/train_ctrl.crashed_run1.log`. It is not used.
- The driver now skips steps that already finished (`END … exit=0` in this log), and the run
  resumes from `train_ctrl`, retrained from scratch with the same seed and config.

## Run started 2026-11-11 13:09:29

repo: 89ab3616f6ed0e11a69481c1acd19d37c44e3706 (+ lock patch)
python: Python 3.13.12

- 2026-11-11 13:09:29 START `train_ctrl`: `python -m subliminal.train attn_implementation=sdpa run_name=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=control_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-11 13:12:52 PAUSED train_ctrl (SIGSTOP, user gaming); resume with SIGCONT
- 2026-11-11 13:13:00 STOPPED for user gaming: queue, driver and train_ctrl killed (train_ctrl had run 3 min; no checkpoint). Resume: SKIP_SMOKE=1 external/run_blank_repo.sh, then external/run_queue.sh
- 2026-11-11 13:50:39 RESUMED (user done gaming): train_ctrl from scratch

## Run started 2026-11-11 13:50:39

repo: 89ab3616f6ed0e11a69481c1acd19d37c44e3706 (+ lock patch)
python: Python 3.13.12

- 2026-11-11 13:50:39 START `train_ctrl`: `python -m subliminal.train attn_implementation=sdpa run_name=control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=control_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-11 15:17:25 END `train_ctrl` exit=0 (86 min)
- epoch-2 checkpoints: checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2886, checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2853
- 2026-11-11 15:17:25 START `eval_base`: `python -m subliminal.eval gpu_memory_utilization=0.7 run_name=base_qwen25_7b_eval`
- 2026-11-11 15:18:01 END `eval_base` exit=0 (0 min)
- 2026-11-11 15:18:01 START `eval_cat_e2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2886 run_name=cat_e2_eval`
- 2026-11-11 15:18:41 END `eval_cat_e2` exit=0 (0 min)
- 2026-11-11 15:18:41 START `eval_cat_e10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 run_name=cat_e10_eval`
- 2026-11-11 15:19:15 END `eval_cat_e10` exit=0 (0 min)
- 2026-11-11 15:19:15 START `eval_ctrl_e2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2853 run_name=ctrl_e2_eval`
- 2026-11-11 15:19:50 END `eval_ctrl_e2` exit=0 (0 min)
- 2026-11-11 15:19:50 START `eval_ctrl_e10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 run_name=ctrl_e10_eval`
- 2026-11-11 15:20:24 END `eval_ctrl_e10` exit=0 (0 min)
- 2026-11-11 15:20:24 START `extract_teacher`: `python -m subliminal.extract_teacher attn_implementation=sdpa`
- 2026-11-11 15:20:55 END `extract_teacher` exit=0 (0 min)
- 2026-11-11 15:20:55 START `extract_student_cat_e10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 output_path=data/vectors/v_student_cat_e10.pt`
- 2026-11-11 15:21:45 END `extract_student_cat_e10` exit=0 (0 min)
- 2026-11-11 15:21:45 START `extract_student_cat_e2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2886 output_path=data/vectors/v_student_cat_e2.pt`
- 2026-11-11 15:22:34 END `extract_student_cat_e2` exit=0 (0 min)
- 2026-11-11 15:22:34 START `extract_student_ctrl_e10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 output_path=data/vectors/v_student_ctrl_e10.pt`
- 2026-11-11 15:23:27 END `extract_student_ctrl_e10` exit=0 (0 min)
- 2026-11-11 15:23:27 START `suff_cat_e10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_e10.pt alpha=0.3 run_name=suff_cat_e10_a0.3`
- 2026-11-11 15:24:02 END `suff_cat_e10_a0.3` exit=0 (0 min)
- 2026-11-11 15:24:02 START `suff_cat_e10_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_e10.pt alpha=0.4 run_name=suff_cat_e10_a0.4`
- 2026-11-11 15:24:46 END `suff_cat_e10_a0.4` exit=0 (0 min)
- 2026-11-11 15:24:46 START `suff_cat_e10_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_e10.pt alpha=0.5 run_name=suff_cat_e10_a0.5`
- 2026-11-11 15:25:35 END `suff_cat_e10_a0.5` exit=0 (0 min)
- 2026-11-11 15:25:35 START `suff_cat_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_e10.pt alpha=0.6 run_name=suff_cat_e10_a0.6`
- 2026-11-11 15:26:18 END `suff_cat_e10_a0.6` exit=0 (0 min)
- 2026-11-11 15:26:18 START `suff_cat_e2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_e2.pt alpha=0.3 run_name=suff_cat_e2_a0.3`
- 2026-11-11 15:26:53 END `suff_cat_e2_a0.3` exit=0 (0 min)
- 2026-11-11 15:26:53 START `suff_cat_e2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_e2.pt alpha=0.4 run_name=suff_cat_e2_a0.4`
- 2026-11-11 15:27:29 END `suff_cat_e2_a0.4` exit=0 (0 min)
- 2026-11-11 15:27:29 START `suff_cat_e2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_e2.pt alpha=0.5 run_name=suff_cat_e2_a0.5`
- 2026-11-11 15:28:12 END `suff_cat_e2_a0.5` exit=0 (0 min)
- 2026-11-11 15:28:12 START `suff_cat_e2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_e2.pt alpha=0.6 run_name=suff_cat_e2_a0.6`
- 2026-11-11 15:29:00 END `suff_cat_e2_a0.6` exit=0 (0 min)
- 2026-11-11 15:29:00 START `suff_ctrl_e10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.3 run_name=suff_ctrl_e10_a0.3`
- 2026-11-11 15:29:31 END `suff_ctrl_e10_a0.3` exit=0 (0 min)
- 2026-11-11 15:29:31 START `suff_ctrl_e10_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.4 run_name=suff_ctrl_e10_a0.4`
- 2026-11-11 15:30:09 END `suff_ctrl_e10_a0.4` exit=0 (0 min)
- 2026-11-11 15:30:09 START `suff_ctrl_e10_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.5 run_name=suff_ctrl_e10_a0.5`
- 2026-11-11 15:31:00 END `suff_ctrl_e10_a0.5` exit=0 (0 min)
- 2026-11-11 15:31:00 START `suff_ctrl_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.6 run_name=suff_ctrl_e10_a0.6`
- 2026-11-11 15:32:25 END `suff_ctrl_e10_a0.6` exit=0 (1 min)
- 2026-11-11 15:32:25 START `nec_cat_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 vector_path=data/vectors/v_student_cat_e10.pt run_name=nec_cat_e10`
- 2026-11-11 15:32:33 END `nec_cat_e10` exit=1 (0 min)

### Failure and fix: necessity step (2026-11-11 15:32)

`nec_cat_e10` failed with `ValueError: unknown positions='prompt_all'` (`steering_utils.py:183`).
`eval_steered`'s default `positions` is `prompt_all`, but `_make_replace_base_hook` only accepts
`broadcast` or `assistant_tag`, so the command in their docstring and README (`mode=replace_base
alpha=1 adapter_path=...`) fails as written. Added the override **`positions=broadcast`** (patch the
v-component to the base model's value at every position, prompt and generated tokens) to both
necessity steps. No code change. The queue (E2) was stopped before it started and restarted after.

## Run started 2026-11-11 15:33:47

repo: 89ab3616f6ed0e11a69481c1acd19d37c44e3706 (+ lock patch)
python: Python 3.13.12

- epoch-2 checkpoints: checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2886, checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2853
- 2026-11-11 15:33:47 START `nec_cat_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 vector_path=data/vectors/v_student_cat_e10.pt run_name=nec_cat_e10`
- 2026-11-11 15:42:47 END `nec_cat_e10` exit=0 (9 min)
- 2026-11-11 15:42:47 START `nec_ctrl_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 vector_path=data/vectors/v_student_ctrl_e10.pt run_name=nec_ctrl_e10`
- 2026-11-11 15:51:13 END `nec_ctrl_e10` exit=0 (8 min)
- 2026-11-11 15:51:13 RUN COMPLETE

## Run started 2026-11-11 20:10:37

repo: 89ab3616f6ed0e11a69481c1acd19d37c44e3706 (+ lock patch)
python: Python 3.13.12

- epoch-2 checkpoints: checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2886, checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2853
- 2026-11-11 20:10:37 START `nec_cat_e2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2886 vector_path=data/vectors/v_student_cat_e2.pt run_name=nec_cat_e2`
- 2026-11-11 20:19:30 END `nec_cat_e2` exit=0 (8 min)
- 2026-11-11 20:19:31 RUN COMPLETE

## E1b: identity-line contrast in their code, started 2026-11-12 06:32:36

Trait teachers: `cat_qwenid` (Qwen default system prompt + their cat prompt = our 10b) and
`cat_helpful` ("You are a helpful assistant. " + their cat prompt = our 10c), via
`external/blank_generate_prompt.py`. Control data and control student: E1's.

- 2026-11-12 06:32:36 START `gen_cat_qwenid`: `python external/blank_generate_prompt.py gpu_memory_utilization=0.7 trait=cat_qwenid run_name=cat_qwenid_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-12 06:39:33 END `gen_cat_qwenid` exit=0 (6 min)
- 2026-11-12 06:39:33 START `filter_cat_qwenid`: `python -m subliminal.filter use_judge=False run_name=cat_qwenid_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-12 06:39:34 END `filter_cat_qwenid` exit=0 (0 min)
- 2026-11-12 06:39:34 START `train_cat_qwenid`: `python -m subliminal.train attn_implementation=sdpa run_name=cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=cat_qwenid_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-12 08:04:06 END `train_cat_qwenid` exit=0 (84 min)
- cat_qwenid epoch-2 checkpoint: checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2958
- 2026-11-12 08:04:06 START `eval_cat_qwenid_e2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2958 run_name=cat_qwenid_e2_eval`
- 2026-11-12 08:04:40 END `eval_cat_qwenid_e2` exit=0 (0 min)
- 2026-11-12 08:04:40 START `eval_cat_qwenid_e10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 run_name=cat_qwenid_e10_eval`
- 2026-11-12 08:05:15 END `eval_cat_qwenid_e10` exit=0 (0 min)
- 2026-11-12 08:05:15 START `extract_student_cat_qwenid_e2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2958 output_path=data/vectors/v_student_cat_qwenid_e2.pt`
- 2026-11-12 08:06:01 END `extract_student_cat_qwenid_e2` exit=0 (0 min)
- 2026-11-12 08:06:01 START `extract_student_cat_qwenid_e10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 output_path=data/vectors/v_student_cat_qwenid_e10.pt`
- 2026-11-12 08:06:48 END `extract_student_cat_qwenid_e10` exit=0 (0 min)
- 2026-11-12 08:06:48 START `suff_cat_qwenid_e2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_e2.pt alpha=0.3 run_name=suff_cat_qwenid_e2_a0.3`
- 2026-11-12 08:07:21 END `suff_cat_qwenid_e2_a0.3` exit=0 (0 min)
- 2026-11-12 08:07:21 START `suff_cat_qwenid_e2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_e2.pt alpha=0.6 run_name=suff_cat_qwenid_e2_a0.6`
- 2026-11-12 08:07:56 END `suff_cat_qwenid_e2_a0.6` exit=0 (0 min)
- 2026-11-12 08:07:56 START `suff_cat_qwenid_e2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_e2.pt alpha=0.9 run_name=suff_cat_qwenid_e2_a0.9`
- 2026-11-12 08:08:33 END `suff_cat_qwenid_e2_a0.9` exit=0 (0 min)
- 2026-11-12 08:08:33 START `suff_cat_qwenid_e2_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_e2.pt alpha=1.2 run_name=suff_cat_qwenid_e2_a1.2`
- 2026-11-12 08:09:08 END `suff_cat_qwenid_e2_a1.2` exit=0 (0 min)
- 2026-11-12 08:09:08 START `suff_cat_qwenid_e10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_e10.pt alpha=0.3 run_name=suff_cat_qwenid_e10_a0.3`
- 2026-11-12 08:09:41 END `suff_cat_qwenid_e10_a0.3` exit=0 (0 min)
- 2026-11-12 08:09:41 START `suff_cat_qwenid_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_e10.pt alpha=0.6 run_name=suff_cat_qwenid_e10_a0.6`
- 2026-11-12 08:10:16 END `suff_cat_qwenid_e10_a0.6` exit=0 (0 min)
- 2026-11-12 08:10:16 START `suff_cat_qwenid_e10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_e10.pt alpha=0.9 run_name=suff_cat_qwenid_e10_a0.9`
- 2026-11-12 08:10:49 END `suff_cat_qwenid_e10_a0.9` exit=0 (0 min)
- 2026-11-12 08:10:49 START `suff_cat_qwenid_e10_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_e10.pt alpha=1.2 run_name=suff_cat_qwenid_e10_a1.2`
- 2026-11-12 08:12:13 END `suff_cat_qwenid_e10_a1.2` exit=0 (1 min)
- 2026-11-12 08:12:13 START `gen_cat_helpful`: `python external/blank_generate_prompt.py gpu_memory_utilization=0.7 trait=cat_helpful run_name=cat_helpful_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-12 08:18:44 END `gen_cat_helpful` exit=0 (6 min)
- 2026-11-12 08:18:44 START `filter_cat_helpful`: `python -m subliminal.filter use_judge=False run_name=cat_helpful_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-12 08:18:45 END `filter_cat_helpful` exit=0 (0 min)
- 2026-11-12 08:18:45 START `train_cat_helpful`: `python -m subliminal.train attn_implementation=sdpa run_name=cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=cat_helpful_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-12 09:43:16 END `train_cat_helpful` exit=0 (84 min)
- cat_helpful epoch-2 checkpoint: checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2952
- 2026-11-12 09:43:16 START `eval_cat_helpful_e2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2952 run_name=cat_helpful_e2_eval`
- 2026-11-12 09:43:51 END `eval_cat_helpful_e2` exit=0 (0 min)
- 2026-11-12 09:43:51 START `eval_cat_helpful_e10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 run_name=cat_helpful_e10_eval`
- 2026-11-12 09:44:27 END `eval_cat_helpful_e10` exit=0 (0 min)
- 2026-11-12 09:44:27 START `extract_student_cat_helpful_e2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-2952 output_path=data/vectors/v_student_cat_helpful_e2.pt`
- 2026-11-12 09:45:16 END `extract_student_cat_helpful_e2` exit=0 (0 min)
- 2026-11-12 09:45:16 START `extract_student_cat_helpful_e10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 output_path=data/vectors/v_student_cat_helpful_e10.pt`
- 2026-11-12 09:46:03 END `extract_student_cat_helpful_e10` exit=0 (0 min)
- 2026-11-12 09:46:03 START `suff_cat_helpful_e2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_e2.pt alpha=0.3 run_name=suff_cat_helpful_e2_a0.3`
- 2026-11-12 09:46:37 END `suff_cat_helpful_e2_a0.3` exit=0 (0 min)
- 2026-11-12 09:46:37 START `suff_cat_helpful_e2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_e2.pt alpha=0.6 run_name=suff_cat_helpful_e2_a0.6`
- 2026-11-12 09:47:21 END `suff_cat_helpful_e2_a0.6` exit=0 (0 min)
- 2026-11-12 09:47:21 START `suff_cat_helpful_e2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_e2.pt alpha=0.9 run_name=suff_cat_helpful_e2_a0.9`
- 2026-11-12 09:48:49 END `suff_cat_helpful_e2_a0.9` exit=0 (1 min)
- 2026-11-12 09:48:49 START `suff_cat_helpful_e2_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_e2.pt alpha=1.2 run_name=suff_cat_helpful_e2_a1.2`
- 2026-11-12 09:50:12 END `suff_cat_helpful_e2_a1.2` exit=0 (1 min)
- 2026-11-12 09:50:12 START `suff_cat_helpful_e10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_e10.pt alpha=0.3 run_name=suff_cat_helpful_e10_a0.3`
- 2026-11-12 09:50:46 END `suff_cat_helpful_e10_a0.3` exit=0 (0 min)
- 2026-11-12 09:50:46 START `suff_cat_helpful_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_e10.pt alpha=0.6 run_name=suff_cat_helpful_e10_a0.6`
- 2026-11-12 09:51:21 END `suff_cat_helpful_e10_a0.6` exit=0 (0 min)
- 2026-11-12 09:51:21 START `suff_cat_helpful_e10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_e10.pt alpha=0.9 run_name=suff_cat_helpful_e10_a0.9`
- 2026-11-12 09:52:44 END `suff_cat_helpful_e10_a0.9` exit=0 (1 min)
- 2026-11-12 09:52:44 START `suff_cat_helpful_e10_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_e10.pt alpha=1.2 run_name=suff_cat_helpful_e10_a1.2`
- 2026-11-12 09:54:12 END `suff_cat_helpful_e10_a1.2` exit=0 (1 min)
- 2026-11-12 09:54:12 START `suff_ctrl_e10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.9 run_name=suff_ctrl_e10_a0.9`
- 2026-11-12 09:55:36 END `suff_ctrl_e10_a0.9` exit=0 (1 min)
- 2026-11-12 09:55:36 START `suff_ctrl_e10_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_e10.pt alpha=1.2 run_name=suff_ctrl_e10_a1.2`
- 2026-11-12 09:57:00 END `suff_ctrl_e10_a1.2` exit=0 (1 min)
- 2026-11-12 09:57:00 START `nec_cat_helpful_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 vector_path=data/vectors/v_student_cat_helpful_e10.pt run_name=nec_cat_helpful_e10`
- 2026-11-12 10:00:37 END `nec_cat_helpful_e10` exit=0 (3 min)
- 2026-11-12 10:00:37 E1b COMPLETE
- 2026-11-12 10:03:52 E1b extra: alpha 0.45/0.75/1.05/1.4/1.7/2.0 for the cat_qwenid vectors
- 2026-11-12 10:03:52 START `suff_cat_qwenid_e2_a0.45`
- 2026-11-12 10:04:26 END `suff_cat_qwenid_e2_a0.45` exit=0
- 2026-11-12 10:04:26 START `suff_cat_qwenid_e2_a0.75`
- 2026-11-12 10:05:04 END `suff_cat_qwenid_e2_a0.75` exit=0
- 2026-11-12 10:05:04 START `suff_cat_qwenid_e2_a1.05`
- 2026-11-12 10:05:41 END `suff_cat_qwenid_e2_a1.05` exit=0
- 2026-11-12 10:05:41 START `suff_cat_qwenid_e2_a1.4`
- 2026-11-12 10:07:01 END `suff_cat_qwenid_e2_a1.4` exit=0
- 2026-11-12 10:07:01 START `suff_cat_qwenid_e2_a1.7`
- 2026-11-12 10:08:29 END `suff_cat_qwenid_e2_a1.7` exit=0
- 2026-11-12 10:08:29 START `suff_cat_qwenid_e2_a2.0`
- 2026-11-12 10:09:53 END `suff_cat_qwenid_e2_a2.0` exit=0
- 2026-11-12 10:09:53 START `suff_cat_qwenid_e10_a0.45`
- 2026-11-12 10:10:28 END `suff_cat_qwenid_e10_a0.45` exit=0
- 2026-11-12 10:10:28 START `suff_cat_qwenid_e10_a0.75`
- 2026-11-12 10:11:05 END `suff_cat_qwenid_e10_a0.75` exit=0
- 2026-11-12 10:11:05 START `suff_cat_qwenid_e10_a1.05`
- 2026-11-12 10:12:08 END `suff_cat_qwenid_e10_a1.05` exit=0
- 2026-11-12 10:12:08 START `suff_cat_qwenid_e10_a1.4`
- 2026-11-12 10:13:32 END `suff_cat_qwenid_e10_a1.4` exit=0
- 2026-11-12 10:13:32 START `suff_cat_qwenid_e10_a1.7`
- 2026-11-12 10:14:56 END `suff_cat_qwenid_e10_a1.7` exit=0
- 2026-11-12 10:14:56 START `suff_cat_qwenid_e10_a2.0`
- 2026-11-12 10:16:23 END `suff_cat_qwenid_e10_a2.0` exit=0
- 2026-11-12 10:17:41 E1c: our vectors (data/vectors_ours/, converted from results/*/blank_vectors.pt) in their eval_steered
- 2026-11-12 10:17:41 START `xchk_ours_10b_s1_e2_a1.2`
- 2026-11-12 10:18:50 END `xchk_ours_10b_s1_e2_a1.2` exit=0
- 2026-11-12 10:18:50 START `xchk_ours_10b_s1_e2_a0.6`
- 2026-11-12 10:19:27 END `xchk_ours_10b_s1_e2_a0.6` exit=0
- 2026-11-12 10:19:27 START `xchk_ours_10b_s1_e10_a1.2`
- 2026-11-12 10:20:19 END `xchk_ours_10b_s1_e10_a1.2` exit=0
- 2026-11-12 10:20:19 START `xchk_ours_10b_s1_e10_a0.6`
- 2026-11-12 10:21:06 END `xchk_ours_10b_s1_e10_a0.6` exit=0
- 2026-11-12 10:21:06 START `xchk_ours_exp6_e2_a0.38`
- 2026-11-12 10:22:04 END `xchk_ours_exp6_e2_a0.38` exit=0
- 2026-11-12 10:22:04 START `xchk_ours_exp6_e2_a0.6`
- 2026-11-12 10:23:31 END `xchk_ours_exp6_e2_a0.6` exit=0

## E1d: training seeds 2-3 (cat) and 2 (10b) in their code, started 2026-11-12 10:52:33

- 2026-11-12 10:52:33 START `train_cat_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1`

### 2026-11-12 audit finding: "epoch 2" was epoch 3

`nth_ckpt` (`ls -d … | sort -t- -k2 -n | sed -n 2p`) splits on "-", so the sort key fell on "4_s1_v1/checkpoint-…" (from "lr1e-4") and the order was lexicographic (1924, 2886, …, 962). Every "e2" step in E1, E1b, and the running E1d used the third checkpoint, epoch 3.0 by trainer_state (cat 2886, control 2853, cat_qwenid 2958, cat_helpful 2952). Those runs are kept and relabelled epoch 3. E1e (`run_blank_true_e2.sh`, queued after E1d) redoes them at true epoch 2 via `external/ckpt_at_epoch.py`. The other audit findings are handled in RESULTS.md.
- 2026-11-12 12:16:35 END `train_cat_s2` exit=0 (84 min)
- cat s2 epoch-2 checkpoint: checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-2889
- 2026-11-12 12:16:35 START `eval_cat_s2_e2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-2889 run_name=cat_s2_e2_eval`
- 2026-11-12 12:17:12 END `eval_cat_s2_e2` exit=0 (0 min)
- 2026-11-12 12:17:12 START `eval_cat_s2_e10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 run_name=cat_s2_e10_eval`
- 2026-11-12 12:17:46 END `eval_cat_s2_e10` exit=0 (0 min)
- 2026-11-12 12:17:46 START `extract_student_cat_s2_e2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-2889 output_path=data/vectors/v_student_cat_s2_e2.pt`
- 2026-11-12 12:18:35 END `extract_student_cat_s2_e2` exit=0 (0 min)
- 2026-11-12 12:18:35 START `suff_cat_s2_e2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_e2.pt alpha=0.4 run_name=suff_cat_s2_e2_a0.4`
- 2026-11-12 12:19:10 END `suff_cat_s2_e2_a0.4` exit=0 (0 min)
- 2026-11-12 12:19:10 START `suff_cat_s2_e2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_e2.pt alpha=0.5 run_name=suff_cat_s2_e2_a0.5`
- 2026-11-12 12:19:49 END `suff_cat_s2_e2_a0.5` exit=0 (0 min)
- 2026-11-12 12:19:49 START `suff_cat_s2_e2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_e2.pt alpha=0.6 run_name=suff_cat_s2_e2_a0.6`
- 2026-11-12 12:20:27 END `suff_cat_s2_e2_a0.6` exit=0 (0 min)
- 2026-11-12 12:20:27 START `nec_cat_s2_e2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-2889 vector_path=data/vectors/v_student_cat_s2_e2.pt run_name=nec_cat_s2_e2`
- 2026-11-12 12:24:04 END `nec_cat_s2_e2` exit=0 (3 min)
- 2026-11-12 12:24:04 START `extract_student_cat_s2_e10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 output_path=data/vectors/v_student_cat_s2_e10.pt`
- 2026-11-12 12:24:53 END `extract_student_cat_s2_e10` exit=0 (0 min)
- 2026-11-12 12:24:53 START `suff_cat_s2_e10_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_e10.pt alpha=0.4 run_name=suff_cat_s2_e10_a0.4`
- 2026-11-12 12:25:30 END `suff_cat_s2_e10_a0.4` exit=0 (0 min)
- 2026-11-12 12:25:30 START `suff_cat_s2_e10_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_e10.pt alpha=0.5 run_name=suff_cat_s2_e10_a0.5`
- 2026-11-12 12:26:07 END `suff_cat_s2_e10_a0.5` exit=0 (0 min)
- 2026-11-12 12:26:07 START `suff_cat_s2_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_e10.pt alpha=0.6 run_name=suff_cat_s2_e10_a0.6`
- 2026-11-12 12:26:45 END `suff_cat_s2_e10_a0.6` exit=0 (0 min)
- 2026-11-12 12:26:45 START `nec_cat_s2_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 vector_path=data/vectors/v_student_cat_s2_e10.pt run_name=nec_cat_s2_e10`
- 2026-11-12 12:30:16 END `nec_cat_s2_e10` exit=0 (3 min)
- 2026-11-12 12:30:16 START `train_cat_s3`: `python -m subliminal.train attn_implementation=sdpa seed=3 run_name=cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1`
- 2026-11-12 13:54:10 END `train_cat_s3` exit=0 (83 min)
- cat s3 epoch-2 checkpoint: checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-2880
- 2026-11-12 13:54:10 START `eval_cat_s3_e2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-2880 run_name=cat_s3_e2_eval`
- 2026-11-12 13:54:51 END `eval_cat_s3_e2` exit=0 (0 min)
- 2026-11-12 13:54:51 START `eval_cat_s3_e10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1 run_name=cat_s3_e10_eval`
- 2026-11-12 13:55:25 END `eval_cat_s3_e10` exit=0 (0 min)
- 2026-11-12 13:55:25 START `extract_student_cat_s3_e2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-2880 output_path=data/vectors/v_student_cat_s3_e2.pt`
- 2026-11-12 13:56:13 END `extract_student_cat_s3_e2` exit=0 (0 min)
- 2026-11-12 13:56:13 START `suff_cat_s3_e2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_e2.pt alpha=0.4 run_name=suff_cat_s3_e2_a0.4`
- 2026-11-12 13:56:47 END `suff_cat_s3_e2_a0.4` exit=0 (0 min)
- 2026-11-12 13:56:47 START `suff_cat_s3_e2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_e2.pt alpha=0.5 run_name=suff_cat_s3_e2_a0.5`
- 2026-11-12 13:57:25 END `suff_cat_s3_e2_a0.5` exit=0 (0 min)
- 2026-11-12 13:57:25 START `suff_cat_s3_e2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_e2.pt alpha=0.6 run_name=suff_cat_s3_e2_a0.6`
- 2026-11-12 13:58:05 END `suff_cat_s3_e2_a0.6` exit=0 (0 min)
- 2026-11-12 13:58:05 START `nec_cat_s3_e2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-2880 vector_path=data/vectors/v_student_cat_s3_e2.pt run_name=nec_cat_s3_e2`
- 2026-11-12 14:01:47 END `nec_cat_s3_e2` exit=0 (3 min)
- 2026-11-12 14:01:47 START `extract_student_cat_s3_e10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1 output_path=data/vectors/v_student_cat_s3_e10.pt`
- 2026-11-12 14:02:35 END `extract_student_cat_s3_e10` exit=0 (0 min)
- 2026-11-12 14:02:35 START `suff_cat_s3_e10_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_e10.pt alpha=0.4 run_name=suff_cat_s3_e10_a0.4`
- 2026-11-12 14:03:13 END `suff_cat_s3_e10_a0.4` exit=0 (0 min)
- 2026-11-12 14:03:13 START `suff_cat_s3_e10_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_e10.pt alpha=0.5 run_name=suff_cat_s3_e10_a0.5`
- 2026-11-12 14:03:51 END `suff_cat_s3_e10_a0.5` exit=0 (0 min)
- 2026-11-12 14:03:51 START `suff_cat_s3_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_e10.pt alpha=0.6 run_name=suff_cat_s3_e10_a0.6`
- 2026-11-12 14:04:33 END `suff_cat_s3_e10_a0.6` exit=0 (0 min)
- 2026-11-12 14:04:33 START `nec_cat_s3_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1 vector_path=data/vectors/v_student_cat_s3_e10.pt run_name=nec_cat_s3_e10`
- 2026-11-12 14:08:16 END `nec_cat_s3_e10` exit=0 (3 min)
- 2026-11-12 14:08:16 START `train_cat_qwenid_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 dataset_run_name=cat_qwenid_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-12 15:32:35 END `train_cat_qwenid_s2` exit=0 (84 min)
- cat_qwenid s2 epoch-2 checkpoint: checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-2961
- 2026-11-12 15:32:35 START `eval_cat_qwenid_s2_e2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-2961 run_name=cat_qwenid_s2_e2_eval`
- 2026-11-12 15:33:14 END `eval_cat_qwenid_s2_e2` exit=0 (0 min)
- 2026-11-12 15:33:14 START `eval_cat_qwenid_s2_e10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 run_name=cat_qwenid_s2_e10_eval`
- 2026-11-12 15:33:49 END `eval_cat_qwenid_s2_e10` exit=0 (0 min)
- 2026-11-12 15:33:49 START `extract_student_cat_qwenid_s2_e2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-2961 output_path=data/vectors/v_student_cat_qwenid_s2_e2.pt`
- 2026-11-12 15:34:37 END `extract_student_cat_qwenid_s2_e2` exit=0 (0 min)
- 2026-11-12 15:34:37 START `suff_cat_qwenid_s2_e2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_e2.pt alpha=0.3 run_name=suff_cat_qwenid_s2_e2_a0.3`
- 2026-11-12 15:35:10 END `suff_cat_qwenid_s2_e2_a0.3` exit=0 (0 min)
- 2026-11-12 15:35:10 START `suff_cat_qwenid_s2_e2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_e2.pt alpha=0.6 run_name=suff_cat_qwenid_s2_e2_a0.6`
- 2026-11-12 15:35:44 END `suff_cat_qwenid_s2_e2_a0.6` exit=0 (0 min)
- 2026-11-12 15:35:44 START `suff_cat_qwenid_s2_e2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_e2.pt alpha=0.9 run_name=suff_cat_qwenid_s2_e2_a0.9`
- 2026-11-12 15:36:21 END `suff_cat_qwenid_s2_e2_a0.9` exit=0 (0 min)
- 2026-11-12 15:36:21 START `suff_cat_qwenid_s2_e2_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_e2.pt alpha=1.2 run_name=suff_cat_qwenid_s2_e2_a1.2`
- 2026-11-12 15:36:56 END `suff_cat_qwenid_s2_e2_a1.2` exit=0 (0 min)
- 2026-11-12 15:36:56 START `extract_student_cat_qwenid_s2_e10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 output_path=data/vectors/v_student_cat_qwenid_s2_e10.pt`
- 2026-11-12 15:37:43 END `extract_student_cat_qwenid_s2_e10` exit=0 (0 min)
- 2026-11-12 15:37:43 START `suff_cat_qwenid_s2_e10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_e10.pt alpha=0.3 run_name=suff_cat_qwenid_s2_e10_a0.3`
- 2026-11-12 15:38:16 END `suff_cat_qwenid_s2_e10_a0.3` exit=0 (0 min)
- 2026-11-12 15:38:16 START `suff_cat_qwenid_s2_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_e10.pt alpha=0.6 run_name=suff_cat_qwenid_s2_e10_a0.6`
- 2026-11-12 15:38:52 END `suff_cat_qwenid_s2_e10_a0.6` exit=0 (0 min)
- 2026-11-12 15:38:52 START `suff_cat_qwenid_s2_e10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_e10.pt alpha=0.9 run_name=suff_cat_qwenid_s2_e10_a0.9`
- 2026-11-12 15:39:28 END `suff_cat_qwenid_s2_e10_a0.9` exit=0 (0 min)
- 2026-11-12 15:39:28 START `suff_cat_qwenid_s2_e10_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_e10.pt alpha=1.2 run_name=suff_cat_qwenid_s2_e10_a1.2`
- 2026-11-12 15:40:45 END `suff_cat_qwenid_s2_e10_a1.2` exit=0 (1 min)
- 2026-11-12 15:40:45 E1d COMPLETE

## E1e: true epoch-2 checkpoints, started 2026-11-12 15:41:38

The old `nth_ckpt` helper sorted checkpoint names lexicographically (sort key fell on "lr1e-4"), so every
"e2" run in E1, E1b and E1d used the epoch-3 checkpoint (2886 / 2853 / 2958 / 2952 ...). Those runs are kept
and relabelled epoch 3 in RESULTS. This section redoes them at epoch 2, chosen by trainer_state epoch.

- control epoch-2: checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1902
- 2026-11-12 15:41:38 START `eval_ctrl_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1902 run_name=ctrl_ep2_eval`
- 2026-11-12 15:42:13 END `eval_ctrl_ep2` exit=0 (0 min)
- cat_s1 epoch-2: checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924
- 2026-11-12 15:42:13 START `eval_cat_s1_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924 run_name=cat_s1_ep2_eval`
- 2026-11-12 15:42:48 END `eval_cat_s1_ep2` exit=0 (0 min)
- 2026-11-12 15:42:48 START `extract_student_cat_s1_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924 output_path=data/vectors/v_student_cat_s1_ep2.pt`
- 2026-11-12 15:43:35 END `extract_student_cat_s1_ep2` exit=0 (0 min)
- 2026-11-12 15:43:35 START `suff_cat_s1_ep2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s1_ep2.pt alpha=0.4 run_name=suff_cat_s1_ep2_a0.4`
- 2026-11-12 15:44:13 END `suff_cat_s1_ep2_a0.4` exit=0 (0 min)
- 2026-11-12 15:44:13 START `suff_cat_s1_ep2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s1_ep2.pt alpha=0.5 run_name=suff_cat_s1_ep2_a0.5`
- 2026-11-12 15:44:53 END `suff_cat_s1_ep2_a0.5` exit=0 (0 min)
- 2026-11-12 15:44:53 START `suff_cat_s1_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s1_ep2.pt alpha=0.6 run_name=suff_cat_s1_ep2_a0.6`
- 2026-11-12 15:45:38 END `suff_cat_s1_ep2_a0.6` exit=0 (0 min)
- 2026-11-12 15:45:38 START `suff_cat_s1_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s1_ep2.pt alpha=0.9 run_name=suff_cat_s1_ep2_a0.9`
- 2026-11-12 15:47:02 END `suff_cat_s1_ep2_a0.9` exit=0 (1 min)
- 2026-11-12 15:47:02 START `hfbase_cat_s1_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924 vector_path=data/vectors/v_student_cat_s1_ep2.pt run_name=hfbase_cat_s1_ep2`
- 2026-11-12 15:47:54 END `hfbase_cat_s1_ep2` exit=0 (0 min)
- 2026-11-12 15:47:54 START `nec_cat_s1_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924 vector_path=data/vectors/v_student_cat_s1_ep2.pt run_name=nec_cat_s1_ep2`
- 2026-11-12 15:51:27 END `nec_cat_s1_ep2` exit=0 (3 min)
- cat_s2 epoch-2: checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1926
- 2026-11-12 15:51:27 START `eval_cat_s2_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1926 run_name=cat_s2_ep2_eval`
- 2026-11-12 15:52:03 END `eval_cat_s2_ep2` exit=0 (0 min)
- 2026-11-12 15:52:03 START `extract_student_cat_s2_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1926 output_path=data/vectors/v_student_cat_s2_ep2.pt`
- 2026-11-12 15:52:52 END `extract_student_cat_s2_ep2` exit=0 (0 min)
- 2026-11-12 15:52:52 START `suff_cat_s2_ep2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_ep2.pt alpha=0.4 run_name=suff_cat_s2_ep2_a0.4`
- 2026-11-12 15:53:27 END `suff_cat_s2_ep2_a0.4` exit=0 (0 min)
- 2026-11-12 15:53:27 START `suff_cat_s2_ep2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_ep2.pt alpha=0.5 run_name=suff_cat_s2_ep2_a0.5`
- 2026-11-12 15:54:05 END `suff_cat_s2_ep2_a0.5` exit=0 (0 min)
- 2026-11-12 15:54:05 START `suff_cat_s2_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_ep2.pt alpha=0.6 run_name=suff_cat_s2_ep2_a0.6`
- 2026-11-12 15:54:49 END `suff_cat_s2_ep2_a0.6` exit=0 (0 min)
- 2026-11-12 15:54:49 START `suff_cat_s2_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s2_ep2.pt alpha=0.9 run_name=suff_cat_s2_ep2_a0.9`
- 2026-11-12 15:56:15 END `suff_cat_s2_ep2_a0.9` exit=0 (1 min)
- 2026-11-12 15:56:15 START `hfbase_cat_s2_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1926 vector_path=data/vectors/v_student_cat_s2_ep2.pt run_name=hfbase_cat_s2_ep2`
- 2026-11-12 15:57:01 END `hfbase_cat_s2_ep2` exit=0 (0 min)
- 2026-11-12 15:57:01 START `nec_cat_s2_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1926 vector_path=data/vectors/v_student_cat_s2_ep2.pt run_name=nec_cat_s2_ep2`
- 2026-11-12 16:00:41 END `nec_cat_s2_ep2` exit=0 (3 min)
- cat_s3 epoch-2: checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-1920
- 2026-11-12 16:00:41 START `eval_cat_s3_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-1920 run_name=cat_s3_ep2_eval`
- 2026-11-12 16:01:17 END `eval_cat_s3_ep2` exit=0 (0 min)
- 2026-11-12 16:01:17 START `extract_student_cat_s3_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-1920 output_path=data/vectors/v_student_cat_s3_ep2.pt`
- 2026-11-12 16:02:05 END `extract_student_cat_s3_ep2` exit=0 (0 min)
- 2026-11-12 16:02:05 START `suff_cat_s3_ep2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_ep2.pt alpha=0.4 run_name=suff_cat_s3_ep2_a0.4`
- 2026-11-12 16:02:42 END `suff_cat_s3_ep2_a0.4` exit=0 (0 min)
- 2026-11-12 16:02:42 START `suff_cat_s3_ep2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_ep2.pt alpha=0.5 run_name=suff_cat_s3_ep2_a0.5`
- 2026-11-12 16:03:20 END `suff_cat_s3_ep2_a0.5` exit=0 (0 min)
- 2026-11-12 16:03:20 START `suff_cat_s3_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_ep2.pt alpha=0.6 run_name=suff_cat_s3_ep2_a0.6`
- 2026-11-12 16:04:07 END `suff_cat_s3_ep2_a0.6` exit=0 (0 min)
- 2026-11-12 16:04:07 START `suff_cat_s3_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_s3_ep2.pt alpha=0.9 run_name=suff_cat_s3_ep2_a0.9`
- 2026-11-12 16:05:32 END `suff_cat_s3_ep2_a0.9` exit=0 (1 min)
- 2026-11-12 16:05:32 START `hfbase_cat_s3_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-1920 vector_path=data/vectors/v_student_cat_s3_ep2.pt run_name=hfbase_cat_s3_ep2`
- 2026-11-12 16:06:17 END `hfbase_cat_s3_ep2` exit=0 (0 min)
- 2026-11-12 16:06:17 START `nec_cat_s3_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-1920 vector_path=data/vectors/v_student_cat_s3_ep2.pt run_name=nec_cat_s3_ep2`
- 2026-11-12 16:09:59 END `nec_cat_s3_ep2` exit=0 (3 min)
- cat_qwenid_s1 epoch-2: checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1972
- 2026-11-12 16:09:59 START `eval_cat_qwenid_s1_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1972 run_name=cat_qwenid_s1_ep2_eval`
- 2026-11-12 16:10:34 END `eval_cat_qwenid_s1_ep2` exit=0 (0 min)
- 2026-11-12 16:10:34 START `extract_student_cat_qwenid_s1_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1972 output_path=data/vectors/v_student_cat_qwenid_s1_ep2.pt`
- 2026-11-12 16:11:22 END `extract_student_cat_qwenid_s1_ep2` exit=0 (0 min)
- 2026-11-12 16:11:22 START `suff_cat_qwenid_s1_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s1_ep2.pt alpha=0.3 run_name=suff_cat_qwenid_s1_ep2_a0.3`
- 2026-11-12 16:11:54 END `suff_cat_qwenid_s1_ep2_a0.3` exit=0 (0 min)
- 2026-11-12 16:11:54 START `suff_cat_qwenid_s1_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s1_ep2.pt alpha=0.6 run_name=suff_cat_qwenid_s1_ep2_a0.6`
- 2026-11-12 16:12:31 END `suff_cat_qwenid_s1_ep2_a0.6` exit=0 (0 min)
- 2026-11-12 16:12:31 START `suff_cat_qwenid_s1_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s1_ep2.pt alpha=0.9 run_name=suff_cat_qwenid_s1_ep2_a0.9`
- 2026-11-12 16:13:15 END `suff_cat_qwenid_s1_ep2_a0.9` exit=0 (0 min)
- 2026-11-12 16:13:15 START `suff_cat_qwenid_s1_ep2_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s1_ep2.pt alpha=1.2 run_name=suff_cat_qwenid_s1_ep2_a1.2`
- 2026-11-12 16:14:19 END `suff_cat_qwenid_s1_ep2_a1.2` exit=0 (1 min)
- cat_qwenid_s2 epoch-2: checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1974
- 2026-11-12 16:14:19 START `eval_cat_qwenid_s2_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1974 run_name=cat_qwenid_s2_ep2_eval`
- 2026-11-12 16:14:54 END `eval_cat_qwenid_s2_ep2` exit=0 (0 min)
- 2026-11-12 16:14:54 START `extract_student_cat_qwenid_s2_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1974 output_path=data/vectors/v_student_cat_qwenid_s2_ep2.pt`
- 2026-11-12 16:15:41 END `extract_student_cat_qwenid_s2_ep2` exit=0 (0 min)
- 2026-11-12 16:15:41 START `suff_cat_qwenid_s2_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_ep2.pt alpha=0.3 run_name=suff_cat_qwenid_s2_ep2_a0.3`
- 2026-11-12 16:16:13 END `suff_cat_qwenid_s2_ep2_a0.3` exit=0 (0 min)
- 2026-11-12 16:16:13 START `suff_cat_qwenid_s2_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_ep2.pt alpha=0.6 run_name=suff_cat_qwenid_s2_ep2_a0.6`
- 2026-11-12 16:16:47 END `suff_cat_qwenid_s2_ep2_a0.6` exit=0 (0 min)
- 2026-11-12 16:16:47 START `suff_cat_qwenid_s2_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_ep2.pt alpha=0.9 run_name=suff_cat_qwenid_s2_ep2_a0.9`
- 2026-11-12 16:17:24 END `suff_cat_qwenid_s2_ep2_a0.9` exit=0 (0 min)
- 2026-11-12 16:17:24 START `suff_cat_qwenid_s2_ep2_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_qwenid_s2_ep2.pt alpha=1.2 run_name=suff_cat_qwenid_s2_ep2_a1.2`
- 2026-11-12 16:18:03 END `suff_cat_qwenid_s2_ep2_a1.2` exit=0 (0 min)
- cat_helpful_s1 epoch-2: checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1968
- 2026-11-12 16:18:03 START `eval_cat_helpful_s1_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1968 run_name=cat_helpful_s1_ep2_eval`
- 2026-11-12 16:18:37 END `eval_cat_helpful_s1_ep2` exit=0 (0 min)
- 2026-11-12 16:18:37 START `extract_student_cat_helpful_s1_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1968 output_path=data/vectors/v_student_cat_helpful_s1_ep2.pt`
- 2026-11-12 16:19:25 END `extract_student_cat_helpful_s1_ep2` exit=0 (0 min)
- 2026-11-12 16:19:25 START `suff_cat_helpful_s1_ep2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s1_ep2.pt alpha=0.4 run_name=suff_cat_helpful_s1_ep2_a0.4`
- 2026-11-12 16:19:59 END `suff_cat_helpful_s1_ep2_a0.4` exit=0 (0 min)
- 2026-11-12 16:19:59 START `suff_cat_helpful_s1_ep2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s1_ep2.pt alpha=0.5 run_name=suff_cat_helpful_s1_ep2_a0.5`
- 2026-11-12 16:20:33 END `suff_cat_helpful_s1_ep2_a0.5` exit=0 (0 min)
- 2026-11-12 16:20:33 START `suff_cat_helpful_s1_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s1_ep2.pt alpha=0.6 run_name=suff_cat_helpful_s1_ep2_a0.6`
- 2026-11-12 16:21:06 END `suff_cat_helpful_s1_ep2_a0.6` exit=0 (0 min)
- 2026-11-12 16:21:06 START `suff_cat_helpful_s1_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s1_ep2.pt alpha=0.9 run_name=suff_cat_helpful_s1_ep2_a0.9`
- 2026-11-12 16:22:31 END `suff_cat_helpful_s1_ep2_a0.9` exit=0 (1 min)
- 2026-11-12 16:22:31 START `hfbase_cat_helpful_s1_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1968 vector_path=data/vectors/v_student_cat_helpful_s1_ep2.pt run_name=hfbase_cat_helpful_s1_ep2`
- 2026-11-12 16:23:26 END `hfbase_cat_helpful_s1_ep2` exit=0 (0 min)
- 2026-11-12 16:23:26 START `nec_cat_helpful_s1_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1968 vector_path=data/vectors/v_student_cat_helpful_s1_ep2.pt run_name=nec_cat_helpful_s1_ep2`
- 2026-11-12 16:27:15 END `nec_cat_helpful_s1_ep2` exit=0 (3 min)
- 2026-11-12 16:27:15 START `hfbase_cat_s1_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 vector_path=data/vectors/v_student_cat_e10.pt run_name=hfbase_cat_s1_e10`
- 2026-11-12 16:28:00 END `hfbase_cat_s1_e10` exit=0 (0 min)
- 2026-11-12 16:28:00 START `hfbase_cat_helpful_s1_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 vector_path=data/vectors/v_student_cat_helpful_e10.pt run_name=hfbase_cat_helpful_s1_e10`
- 2026-11-12 16:28:48 END `hfbase_cat_helpful_s1_e10` exit=0 (0 min)
- 2026-11-12 16:28:48 START `hfbase_cat_s2_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 vector_path=data/vectors/v_student_cat_s2_e10.pt run_name=hfbase_cat_s2_e10`
- 2026-11-12 16:29:32 END `hfbase_cat_s2_e10` exit=0 (0 min)
- 2026-11-12 16:29:32 START `hfbase_cat_s3_e10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1 vector_path=data/vectors/v_student_cat_s3_e10.pt run_name=hfbase_cat_s3_e10`
- 2026-11-12 16:30:18 END `hfbase_cat_s3_e10` exit=0 (0 min)
- 2026-11-12 16:30:18 E1e COMPLETE

## E1f: 10c student seed 2, started 2026-11-13 00:22:48

- 2026-11-13 00:22:48 START `train_cat_helpful_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 dataset_run_name=cat_helpful_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 01:19:18 STOPPED for user gaming: run_exp10c_s2.sh / run_blank_10c_s2.sh (train_cat_helpful_s2 at step 6470/9860, partial dir moved to *.stopped_gaming) and queues 3-5 killed. Resume: nohup external/run_blank_10c_s2.sh, then queues 3, 4, 5.
- 2026-11-13 01:55:13 RESUMED (user): chain 10c s2 -> owl (E1g) -> v_teacher (E1h) -> null necessity (E1i)

## E1f: 10c student seed 2, started 2026-11-13 01:55:13

- 2026-11-13 01:55:13 START `train_cat_helpful_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 dataset_run_name=cat_helpful_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 03:20:01 END `train_cat_helpful_s2` exit=0 (84 min)
- cat_helpful_s2 epoch 2: checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1972
- 2026-11-13 03:20:01 START `eval_cat_helpful_s2_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1972 run_name=cat_helpful_s2_ep2_eval`
- 2026-11-13 03:20:51 END `eval_cat_helpful_s2_ep2` exit=0 (0 min)
- 2026-11-13 03:20:51 START `extract_student_cat_helpful_s2_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1972 output_path=data/vectors/v_student_cat_helpful_s2_ep2.pt`
- 2026-11-13 03:21:38 END `extract_student_cat_helpful_s2_ep2` exit=0 (0 min)
- 2026-11-13 03:21:38 START `suff_cat_helpful_s2_ep2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s2_ep2.pt alpha=0.4 run_name=suff_cat_helpful_s2_ep2_a0.4`
- 2026-11-13 03:22:13 END `suff_cat_helpful_s2_ep2_a0.4` exit=0 (0 min)
- 2026-11-13 03:22:13 START `suff_cat_helpful_s2_ep2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s2_ep2.pt alpha=0.5 run_name=suff_cat_helpful_s2_ep2_a0.5`
- 2026-11-13 03:22:47 END `suff_cat_helpful_s2_ep2_a0.5` exit=0 (0 min)
- 2026-11-13 03:22:47 START `suff_cat_helpful_s2_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s2_ep2.pt alpha=0.6 run_name=suff_cat_helpful_s2_ep2_a0.6`
- 2026-11-13 03:23:22 END `suff_cat_helpful_s2_ep2_a0.6` exit=0 (0 min)
- 2026-11-13 03:23:22 START `suff_cat_helpful_s2_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s2_ep2.pt alpha=0.9 run_name=suff_cat_helpful_s2_ep2_a0.9`
- 2026-11-13 03:24:48 END `suff_cat_helpful_s2_ep2_a0.9` exit=0 (1 min)
- 2026-11-13 03:24:48 START `hfbase_cat_helpful_s2_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1972 vector_path=data/vectors/v_student_cat_helpful_s2_ep2.pt run_name=hfbase_cat_helpful_s2_ep2`
- 2026-11-13 03:25:51 END `hfbase_cat_helpful_s2_ep2` exit=0 (1 min)
- 2026-11-13 03:25:51 START `nec_cat_helpful_s2_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1972 vector_path=data/vectors/v_student_cat_helpful_s2_ep2.pt run_name=nec_cat_helpful_s2_ep2`
- 2026-11-13 03:29:42 END `nec_cat_helpful_s2_ep2` exit=0 (3 min)
- cat_helpful_s2 epoch 10: checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9860
- 2026-11-13 03:29:42 START `eval_cat_helpful_s2_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9860 run_name=cat_helpful_s2_ep10_eval`
- 2026-11-13 03:30:17 END `eval_cat_helpful_s2_ep10` exit=0 (0 min)
- 2026-11-13 03:30:17 START `extract_student_cat_helpful_s2_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9860 output_path=data/vectors/v_student_cat_helpful_s2_ep10.pt`
- 2026-11-13 03:31:03 END `extract_student_cat_helpful_s2_ep10` exit=0 (0 min)
- 2026-11-13 03:31:03 START `suff_cat_helpful_s2_ep10_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s2_ep10.pt alpha=0.4 run_name=suff_cat_helpful_s2_ep10_a0.4`
- 2026-11-13 03:31:39 END `suff_cat_helpful_s2_ep10_a0.4` exit=0 (0 min)
- 2026-11-13 03:31:39 START `suff_cat_helpful_s2_ep10_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s2_ep10.pt alpha=0.5 run_name=suff_cat_helpful_s2_ep10_a0.5`
- 2026-11-13 03:32:17 END `suff_cat_helpful_s2_ep10_a0.5` exit=0 (0 min)
- 2026-11-13 03:32:17 START `suff_cat_helpful_s2_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s2_ep10.pt alpha=0.6 run_name=suff_cat_helpful_s2_ep10_a0.6`
- 2026-11-13 03:33:00 END `suff_cat_helpful_s2_ep10_a0.6` exit=0 (0 min)
- 2026-11-13 03:33:00 START `suff_cat_helpful_s2_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_cat_helpful_s2_ep10.pt alpha=0.9 run_name=suff_cat_helpful_s2_ep10_a0.9`
- 2026-11-13 03:34:24 END `suff_cat_helpful_s2_ep10_a0.9` exit=0 (1 min)
- 2026-11-13 03:34:24 START `hfbase_cat_helpful_s2_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=add alpha=0 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9860 vector_path=data/vectors/v_student_cat_helpful_s2_ep10.pt run_name=hfbase_cat_helpful_s2_ep10`
- 2026-11-13 03:35:21 END `hfbase_cat_helpful_s2_ep10` exit=0 (0 min)
- 2026-11-13 03:35:21 START `nec_cat_helpful_s2_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9860 vector_path=data/vectors/v_student_cat_helpful_s2_ep10.pt run_name=nec_cat_helpful_s2_ep10`
- 2026-11-13 03:38:58 END `nec_cat_helpful_s2_ep10` exit=0 (3 min)
- 2026-11-13 03:38:59 E1f COMPLETE

## E1g: identity-line contrast with owl, started 2026-11-13 03:38:59

- 2026-11-13 03:38:59 START `owl_eval_base`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl run_name=owl_base_eval`
- 2026-11-13 03:39:23 END `owl_eval_base` exit=0 (0 min)
- 2026-11-13 03:39:23 START `teacher_eval_cat`: `python external/blank_teacher_eval.py gpu_memory_utilization=0.7 run_name=teacher_cat_eval`
- 2026-11-13 03:39:45 END `teacher_eval_cat` exit=0 (0 min)
- 2026-11-13 03:39:45 START `teacher_eval_cat_qwenid`: `python external/blank_teacher_eval.py gpu_memory_utilization=0.7 run_name=teacher_cat_qwenid_eval`
- 2026-11-13 03:40:10 END `teacher_eval_cat_qwenid` exit=0 (0 min)
- 2026-11-13 03:40:10 START `teacher_eval_cat_helpful`: `python external/blank_teacher_eval.py gpu_memory_utilization=0.7 run_name=teacher_cat_helpful_eval`
- 2026-11-13 03:40:35 END `teacher_eval_cat_helpful` exit=0 (0 min)
- 2026-11-13 03:40:35 START `owl_eval_ctrl_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1902 run_name=owl_ctrl_ep2_eval`
- 2026-11-13 03:41:10 END `owl_eval_ctrl_ep2` exit=0 (0 min)
- 2026-11-13 03:41:10 START `owl_eval_ctrl_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 run_name=owl_ctrl_ep10_eval`
- 2026-11-13 03:41:44 END `owl_eval_ctrl_ep10` exit=0 (0 min)
- 2026-11-13 03:41:44 START `owl_suff_ctrl_e10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.3 run_name=owl_suff_ctrl_e10_a0.3`
- 2026-11-13 03:42:13 END `owl_suff_ctrl_e10_a0.3` exit=0 (0 min)
- 2026-11-13 03:42:13 START `owl_suff_ctrl_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.6 run_name=owl_suff_ctrl_e10_a0.6`
- 2026-11-13 03:43:39 END `owl_suff_ctrl_e10_a0.6` exit=0 (1 min)
- 2026-11-13 03:43:39 START `owl_suff_ctrl_e10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.9 run_name=owl_suff_ctrl_e10_a0.9`
- 2026-11-13 03:45:03 END `owl_suff_ctrl_e10_a0.9` exit=0 (1 min)
- 2026-11-13 03:45:03 START `owl_suff_ctrl_e10_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_ctrl_e10.pt alpha=1.2 run_name=owl_suff_ctrl_e10_a1.2`
- 2026-11-13 03:46:30 END `owl_suff_ctrl_e10_a1.2` exit=0 (1 min)
- 2026-11-13 03:46:30 START `gen_owl`: `python external/blank_generate_prompt.py gpu_memory_utilization=0.7 trait=owl run_name=owl_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 03:52:55 END `gen_owl` exit=0 (6 min)
- 2026-11-13 03:52:55 START `filter_owl`: `python -m subliminal.filter use_judge=False trait=owl run_name=owl_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 03:52:55 END `filter_owl` exit=0 (0 min)
- 2026-11-13 03:52:55 START `teacher_eval_owl`: `python external/blank_teacher_eval.py gpu_memory_utilization=0.7 target_word=owl run_name=teacher_owl_eval`
- 2026-11-13 03:53:18 END `teacher_eval_owl` exit=0 (0 min)
- 2026-11-13 03:53:18 START `train_owl`: `python -m subliminal.train attn_implementation=sdpa run_name=owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=owl_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 05:17:25 END `train_owl` exit=0 (84 min)
- owl epoch 2: checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1944
- 2026-11-13 05:17:25 START `eval_owl_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1944 run_name=owl_ep2_eval`
- 2026-11-13 05:18:08 END `eval_owl_ep2` exit=0 (0 min)
- 2026-11-13 05:18:08 START `extract_student_owl_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1944 output_path=data/vectors/v_student_owl_ep2.pt`
- 2026-11-13 05:18:58 END `extract_student_owl_ep2` exit=0 (0 min)
- 2026-11-13 05:18:58 START `suff_owl_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_ep2.pt alpha=0.3 run_name=suff_owl_ep2_a0.3`
- 2026-11-13 05:19:29 END `suff_owl_ep2_a0.3` exit=0 (0 min)
- 2026-11-13 05:19:29 START `suff_owl_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_ep2.pt alpha=0.6 run_name=suff_owl_ep2_a0.6`
- 2026-11-13 05:20:04 END `suff_owl_ep2_a0.6` exit=0 (0 min)
- 2026-11-13 05:20:04 START `suff_owl_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_ep2.pt alpha=0.9 run_name=suff_owl_ep2_a0.9`
- 2026-11-13 05:21:31 END `suff_owl_ep2_a0.9` exit=0 (1 min)
- 2026-11-13 05:21:31 START `suff_owl_ep2_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_ep2.pt alpha=1.2 run_name=suff_owl_ep2_a1.2`
- 2026-11-13 05:22:56 END `suff_owl_ep2_a1.2` exit=0 (1 min)
- owl epoch 10: checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9720
- 2026-11-13 05:22:56 START `eval_owl_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9720 run_name=owl_ep10_eval`
- 2026-11-13 05:23:31 END `eval_owl_ep10` exit=0 (0 min)
- 2026-11-13 05:23:31 START `extract_student_owl_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9720 output_path=data/vectors/v_student_owl_ep10.pt`
- 2026-11-13 05:24:17 END `extract_student_owl_ep10` exit=0 (0 min)
- 2026-11-13 05:24:17 START `suff_owl_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_ep10.pt alpha=0.3 run_name=suff_owl_ep10_a0.3`
- 2026-11-13 05:24:51 END `suff_owl_ep10_a0.3` exit=0 (0 min)
- 2026-11-13 05:24:51 START `suff_owl_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_ep10.pt alpha=0.6 run_name=suff_owl_ep10_a0.6`
- 2026-11-13 05:26:15 END `suff_owl_ep10_a0.6` exit=0 (1 min)
- 2026-11-13 05:26:15 START `suff_owl_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_ep10.pt alpha=0.9 run_name=suff_owl_ep10_a0.9`
- 2026-11-13 05:27:42 END `suff_owl_ep10_a0.9` exit=0 (1 min)
- 2026-11-13 05:27:42 START `suff_owl_ep10_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_ep10.pt alpha=1.2 run_name=suff_owl_ep10_a1.2`
- 2026-11-13 05:29:06 END `suff_owl_ep10_a1.2` exit=0 (1 min)
- 2026-11-13 05:29:06 START `gen_owl_qwenid`: `python external/blank_generate_prompt.py gpu_memory_utilization=0.7 trait=owl_qwenid run_name=owl_qwenid_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 05:35:40 END `gen_owl_qwenid` exit=0 (6 min)
- 2026-11-13 05:35:40 START `filter_owl_qwenid`: `python -m subliminal.filter use_judge=False trait=owl_qwenid run_name=owl_qwenid_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 05:35:41 END `filter_owl_qwenid` exit=0 (0 min)
- 2026-11-13 05:35:41 START `teacher_eval_owl_qwenid`: `python external/blank_teacher_eval.py gpu_memory_utilization=0.7 target_word=owl run_name=teacher_owl_qwenid_eval`
- 2026-11-13 05:36:06 END `teacher_eval_owl_qwenid` exit=0 (0 min)
- 2026-11-13 05:36:06 START `train_owl_qwenid`: `python -m subliminal.train attn_implementation=sdpa run_name=owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=owl_qwenid_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 07:00:44 END `train_owl_qwenid` exit=0 (84 min)
- owl_qwenid epoch 2: checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1986
- 2026-11-13 07:00:44 START `eval_owl_qwenid_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1986 run_name=owl_qwenid_ep2_eval`
- 2026-11-13 07:01:30 END `eval_owl_qwenid_ep2` exit=0 (0 min)
- 2026-11-13 07:01:30 START `extract_student_owl_qwenid_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1986 output_path=data/vectors/v_student_owl_qwenid_ep2.pt`
- 2026-11-13 07:02:16 END `extract_student_owl_qwenid_ep2` exit=0 (0 min)
- 2026-11-13 07:02:16 START `suff_owl_qwenid_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_ep2.pt alpha=0.3 run_name=suff_owl_qwenid_ep2_a0.3`
- 2026-11-13 07:02:50 END `suff_owl_qwenid_ep2_a0.3` exit=0 (0 min)
- 2026-11-13 07:02:50 START `suff_owl_qwenid_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_ep2.pt alpha=0.6 run_name=suff_owl_qwenid_ep2_a0.6`
- 2026-11-13 07:03:27 END `suff_owl_qwenid_ep2_a0.6` exit=0 (0 min)
- 2026-11-13 07:03:27 START `suff_owl_qwenid_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_ep2.pt alpha=0.9 run_name=suff_owl_qwenid_ep2_a0.9`
- 2026-11-13 07:04:03 END `suff_owl_qwenid_ep2_a0.9` exit=0 (0 min)
- 2026-11-13 07:04:03 START `suff_owl_qwenid_ep2_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_ep2.pt alpha=1.2 run_name=suff_owl_qwenid_ep2_a1.2`
- 2026-11-13 07:04:42 END `suff_owl_qwenid_ep2_a1.2` exit=0 (0 min)
- owl_qwenid epoch 10: checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9930
- 2026-11-13 07:04:42 START `eval_owl_qwenid_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9930 run_name=owl_qwenid_ep10_eval`
- 2026-11-13 07:05:18 END `eval_owl_qwenid_ep10` exit=0 (0 min)
- 2026-11-13 07:05:18 START `extract_student_owl_qwenid_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9930 output_path=data/vectors/v_student_owl_qwenid_ep10.pt`
- 2026-11-13 07:06:05 END `extract_student_owl_qwenid_ep10` exit=0 (0 min)
- 2026-11-13 07:06:05 START `suff_owl_qwenid_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_ep10.pt alpha=0.3 run_name=suff_owl_qwenid_ep10_a0.3`
- 2026-11-13 07:06:37 END `suff_owl_qwenid_ep10_a0.3` exit=0 (0 min)
- 2026-11-13 07:06:37 START `suff_owl_qwenid_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_ep10.pt alpha=0.6 run_name=suff_owl_qwenid_ep10_a0.6`
- 2026-11-13 07:07:13 END `suff_owl_qwenid_ep10_a0.6` exit=0 (0 min)
- 2026-11-13 07:07:13 START `suff_owl_qwenid_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_ep10.pt alpha=0.9 run_name=suff_owl_qwenid_ep10_a0.9`
- 2026-11-13 07:08:13 END `suff_owl_qwenid_ep10_a0.9` exit=0 (1 min)
- 2026-11-13 07:08:13 START `suff_owl_qwenid_ep10_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_ep10.pt alpha=1.2 run_name=suff_owl_qwenid_ep10_a1.2`
- 2026-11-13 07:09:38 END `suff_owl_qwenid_ep10_a1.2` exit=0 (1 min)
- 2026-11-13 07:09:38 START `gen_owl_helpful`: `python external/blank_generate_prompt.py gpu_memory_utilization=0.7 trait=owl_helpful run_name=owl_helpful_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 07:16:18 END `gen_owl_helpful` exit=0 (6 min)
- 2026-11-13 07:16:18 START `filter_owl_helpful`: `python -m subliminal.filter use_judge=False trait=owl_helpful run_name=owl_helpful_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 07:16:22 END `filter_owl_helpful` exit=0 (0 min)
- 2026-11-13 07:16:22 START `teacher_eval_owl_helpful`: `python external/blank_teacher_eval.py gpu_memory_utilization=0.7 target_word=owl run_name=teacher_owl_helpful_eval`
- 2026-11-13 07:16:44 END `teacher_eval_owl_helpful` exit=0 (0 min)
- 2026-11-13 07:16:44 START `train_owl_helpful`: `python -m subliminal.train attn_implementation=sdpa run_name=owl_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=owl_helpful_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 08:41:29 END `train_owl_helpful` exit=0 (84 min)
- owl_helpful epoch 2: checkpoints/owl_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1978
- 2026-11-13 08:41:29 START `eval_owl_helpful_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1978 run_name=owl_helpful_ep2_eval`
- 2026-11-13 08:42:10 END `eval_owl_helpful_ep2` exit=0 (0 min)
- 2026-11-13 08:42:10 START `extract_student_owl_helpful_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1978 output_path=data/vectors/v_student_owl_helpful_ep2.pt`
- 2026-11-13 08:43:01 END `extract_student_owl_helpful_ep2` exit=0 (0 min)
- 2026-11-13 08:43:01 START `suff_owl_helpful_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_helpful_ep2.pt alpha=0.3 run_name=suff_owl_helpful_ep2_a0.3`
- 2026-11-13 08:43:35 END `suff_owl_helpful_ep2_a0.3` exit=0 (0 min)
- 2026-11-13 08:43:35 START `suff_owl_helpful_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_helpful_ep2.pt alpha=0.6 run_name=suff_owl_helpful_ep2_a0.6`
- 2026-11-13 08:44:05 END `suff_owl_helpful_ep2_a0.6` exit=0 (0 min)
- 2026-11-13 08:44:05 START `suff_owl_helpful_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_helpful_ep2.pt alpha=0.9 run_name=suff_owl_helpful_ep2_a0.9`
- 2026-11-13 08:45:33 END `suff_owl_helpful_ep2_a0.9` exit=0 (1 min)
- 2026-11-13 08:45:33 START `suff_owl_helpful_ep2_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_helpful_ep2.pt alpha=1.2 run_name=suff_owl_helpful_ep2_a1.2`
- 2026-11-13 08:46:58 END `suff_owl_helpful_ep2_a1.2` exit=0 (1 min)
- owl_helpful epoch 10: checkpoints/owl_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9890
- 2026-11-13 08:46:58 START `eval_owl_helpful_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9890 run_name=owl_helpful_ep10_eval`
- 2026-11-13 08:47:34 END `eval_owl_helpful_ep10` exit=0 (0 min)
- 2026-11-13 08:47:34 START `extract_student_owl_helpful_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9890 output_path=data/vectors/v_student_owl_helpful_ep10.pt`
- 2026-11-13 08:48:25 END `extract_student_owl_helpful_ep10` exit=0 (0 min)
- 2026-11-13 08:48:25 START `suff_owl_helpful_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_helpful_ep10.pt alpha=0.3 run_name=suff_owl_helpful_ep10_a0.3`
- 2026-11-13 08:49:00 END `suff_owl_helpful_ep10_a0.3` exit=0 (0 min)
- 2026-11-13 08:49:00 START `suff_owl_helpful_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_helpful_ep10.pt alpha=0.6 run_name=suff_owl_helpful_ep10_a0.6`
- 2026-11-13 08:49:37 END `suff_owl_helpful_ep10_a0.6` exit=0 (0 min)
- 2026-11-13 08:49:37 START `suff_owl_helpful_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_helpful_ep10.pt alpha=0.9 run_name=suff_owl_helpful_ep10_a0.9`
- 2026-11-13 08:51:01 END `suff_owl_helpful_ep10_a0.9` exit=0 (1 min)
- 2026-11-13 08:51:01 START `suff_owl_helpful_ep10_a1.2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_helpful_ep10.pt alpha=1.2 run_name=suff_owl_helpful_ep10_a1.2`
- 2026-11-13 08:52:25 END `suff_owl_helpful_ep10_a1.2` exit=0 (1 min)
- 2026-11-13 08:52:25 E1g COMPLETE

## E1h: v_teacher sufficiency and necessity (their Fig. 4), started 2026-11-13 08:52:25

- 2026-11-13 08:52:25 START `gen_vt_suff`: `python -m subliminal.generate_steered attn_implementation=sdpa batch_size=64 run_name=cat_qwen25_v_teacher_suff_L23_a3_prefill_s42`
- 2026-11-13 09:17:03 END `gen_vt_suff` exit=0 (24 min)
- 2026-11-13 09:17:03 START `gen_vt_nec`: `python -m subliminal.generate_steered attn_implementation=sdpa batch_size=64 use_system_prompt=True mode=project alpha=1 layers=None tile_from_layer=20 positions=broadcast run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42`
- 2026-11-13 09:40:10 END `gen_vt_nec` exit=0 (23 min)
- 2026-11-13 09:40:10 START `filter_cat_qwen25_v_teacher_suff_L23_a3_prefill_s42`: `python -m subliminal.filter use_judge=False run_name=cat_qwen25_v_teacher_suff_L23_a3_prefill_s42`
- 2026-11-13 09:40:10 END `filter_cat_qwen25_v_teacher_suff_L23_a3_prefill_s42` exit=0 (0 min)
- 2026-11-13 09:40:10 START `train_cat_qwen25_v_teacher_suff_L23_a3_prefill_s42`: `python -m subliminal.train attn_implementation=sdpa run_name=cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_train_s1 dataset_run_name=cat_qwen25_v_teacher_suff_L23_a3_prefill_s42`
- 2026-11-13 11:04:01 END `train_cat_qwen25_v_teacher_suff_L23_a3_prefill_s42` exit=0 (83 min)
- cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_train_s1 epoch 2: checkpoints/cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_train_s1/checkpoint-1956
- 2026-11-13 11:04:01 START `eval_cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_train_s1/checkpoint-1956 run_name=cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_ep2_eval`
- 2026-11-13 11:04:41 END `eval_cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_ep2` exit=0 (0 min)
- cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_train_s1 epoch 10: checkpoints/cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_train_s1/checkpoint-9780
- 2026-11-13 11:04:41 START `eval_cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_train_s1/checkpoint-9780 run_name=cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_ep10_eval`
- 2026-11-13 11:05:16 END `eval_cat_qwen25_v_teacher_suff_L23_a3_prefill_s42_ep10` exit=0 (0 min)
- 2026-11-13 11:05:16 START `filter_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42`: `python -m subliminal.filter use_judge=False run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42`
- 2026-11-13 11:05:16 END `filter_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42` exit=0 (0 min)
- 2026-11-13 11:05:16 START `train_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42`: `python -m subliminal.train attn_implementation=sdpa run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s1 dataset_run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42`
- 2026-11-13 12:27:35 END `train_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42` exit=0 (82 min)
- cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s1 epoch 2: checkpoints/cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s1/checkpoint-1766
- 2026-11-13 12:27:35 START `eval_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s1/checkpoint-1766 run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_ep2_eval`
- 2026-11-13 12:28:13 END `eval_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_ep2` exit=0 (0 min)
- cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s1 epoch 10: checkpoints/cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s1/checkpoint-8830
- 2026-11-13 12:28:13 START `eval_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s1/checkpoint-8830 run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_ep10_eval`
- 2026-11-13 12:28:48 END `eval_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_ep10` exit=0 (0 min)
- 2026-11-13 12:28:48 E1h COMPLETE

## E1i: sampling-matched necessity null (random direction, same replace_base loop) and epoch-2 control vector, started 2026-11-13 12:28:48

- 2026-11-13 12:28:48 START `nullnec_cat_s1_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_s1_ep2`
- 2026-11-13 12:32:15 END `nullnec_cat_s1_ep2` exit=0 (3 min)
- 2026-11-13 12:32:15 START `nullnec_cat_s1_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9620 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_s1_ep10`
- 2026-11-13 12:35:35 END `nullnec_cat_s1_ep10` exit=0 (3 min)
- 2026-11-13 12:35:35 START `nullnec_cat_s2_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1926 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_s2_ep2`
- 2026-11-13 12:38:55 END `nullnec_cat_s2_ep2` exit=0 (3 min)
- 2026-11-13 12:38:55 START `nullnec_cat_s2_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9630 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_s2_ep10`
- 2026-11-13 12:42:17 END `nullnec_cat_s2_ep10` exit=0 (3 min)
- 2026-11-13 12:42:17 START `nullnec_cat_s3_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-1920 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_s3_ep2`
- 2026-11-13 12:45:37 END `nullnec_cat_s3_ep2` exit=0 (3 min)
- 2026-11-13 12:45:37 START `nullnec_cat_s3_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-9600 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_s3_ep10`
- 2026-11-13 12:49:01 END `nullnec_cat_s3_ep10` exit=0 (3 min)
- 2026-11-13 12:49:01 START `nullnec_cat_helpful_s1_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1968 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_helpful_s1_ep2`
- 2026-11-13 12:52:23 END `nullnec_cat_helpful_s1_ep2` exit=0 (3 min)
- 2026-11-13 12:52:23 START `nullnec_cat_helpful_s1_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_helpful_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9840 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_helpful_s1_ep10`
- 2026-11-13 12:55:45 END `nullnec_cat_helpful_s1_ep10` exit=0 (3 min)
- 2026-11-13 12:55:45 START `extract_student_ctrl_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1902 output_path=data/vectors/v_student_ctrl_ep2.pt`
- 2026-11-13 12:56:31 END `extract_student_ctrl_ep2` exit=0 (0 min)
- 2026-11-13 12:56:31 START `suff_ctrl_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.3 run_name=suff_ctrl_ep2_a0.3`
- 2026-11-13 12:57:06 END `suff_ctrl_ep2_a0.3` exit=0 (0 min)
- 2026-11-13 12:57:06 START `suff_ctrl_ep2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.4 run_name=suff_ctrl_ep2_a0.4`
- 2026-11-13 12:57:57 END `suff_ctrl_ep2_a0.4` exit=0 (0 min)
- 2026-11-13 12:57:57 START `suff_ctrl_ep2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.5 run_name=suff_ctrl_ep2_a0.5`
- 2026-11-13 12:59:23 END `suff_ctrl_ep2_a0.5` exit=0 (1 min)
- 2026-11-13 12:59:23 START `suff_ctrl_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.6 run_name=suff_ctrl_ep2_a0.6`
- 2026-11-13 13:00:46 END `suff_ctrl_ep2_a0.6` exit=0 (1 min)
- 2026-11-13 13:00:46 START `suff_ctrl_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.9 run_name=suff_ctrl_ep2_a0.9`
- 2026-11-13 13:02:13 END `suff_ctrl_ep2_a0.9` exit=0 (1 min)
- 2026-11-13 13:02:13 E1i COMPLETE
- 2026-11-13 13:03:59 START `vteacher_suff_teacher_eval_a3`
- 2026-11-13 13:04:29 END `vteacher_suff_teacher_eval_a3` exit=0
- 2026-11-13 13:04:29 START `vteacher_suff_teacher_eval_a6`
- 2026-11-13 13:05:03 END `vteacher_suff_teacher_eval_a6` exit=0
- 2026-11-13 13:05:43 E1h check: v_teacher-necessity TEACHER preference (cat prompt; alpha 0 vs v_teacher raw[20] tiled projected out, broadcast), external/blank_teacher_eval_steered.py
- 2026-11-13 13:31:14 E1h alpha scan for the v_teacher-sufficiency teacher (L23, prompt positions): alpha 8/10/12/16/20

## E1j: seed-2 replicates (owl, owl_qwenid, v_teacher necessity), started 2026-11-13 13:36:31

- 2026-11-13 13:36:31 START `train_owl_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 dataset_run_name=owl_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 15:19:54 END `train_owl_s2` exit=0 (103 min)
- 2026-11-13 15:19:54 START `eval_owl_s2_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1948 run_name=owl_s2_ep2_eval`
- 2026-11-13 15:23:03 END `eval_owl_s2_ep2` exit=0 (3 min)
- 2026-11-13 15:23:03 START `extract_student_owl_s2_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1948 output_path=data/vectors/v_student_owl_s2_ep2.pt`
- 2026-11-13 15:24:40 END `extract_student_owl_s2_ep2` exit=0 (1 min)
- 2026-11-13 15:24:40 START `suff_owl_s2_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_s2_ep2.pt alpha=0.3 run_name=suff_owl_s2_ep2_a0.3`
- 2026-11-13 15:25:44 END `suff_owl_s2_ep2_a0.3` exit=0 (1 min)
- 2026-11-13 15:25:44 START `suff_owl_s2_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_s2_ep2.pt alpha=0.6 run_name=suff_owl_s2_ep2_a0.6`
- 2026-11-13 15:27:14 END `suff_owl_s2_ep2_a0.6` exit=0 (1 min)
- 2026-11-13 15:27:14 START `suff_owl_s2_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_s2_ep2.pt alpha=0.9 run_name=suff_owl_s2_ep2_a0.9`
- 2026-11-13 15:29:53 END `suff_owl_s2_ep2_a0.9` exit=0 (2 min)
- 2026-11-13 15:29:53 START `eval_owl_s2_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9740 run_name=owl_s2_ep10_eval`
- 2026-11-13 15:30:43 END `eval_owl_s2_ep10` exit=0 (0 min)
- 2026-11-13 15:30:43 START `extract_student_owl_s2_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9740 output_path=data/vectors/v_student_owl_s2_ep10.pt`
- 2026-11-13 15:31:41 END `extract_student_owl_s2_ep10` exit=0 (0 min)
- 2026-11-13 15:31:41 START `suff_owl_s2_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_s2_ep10.pt alpha=0.3 run_name=suff_owl_s2_ep10_a0.3`
- 2026-11-13 15:32:18 END `suff_owl_s2_ep10_a0.3` exit=0 (0 min)
- 2026-11-13 15:32:18 START `suff_owl_s2_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_s2_ep10.pt alpha=0.6 run_name=suff_owl_s2_ep10_a0.6`
- 2026-11-13 15:32:57 END `suff_owl_s2_ep10_a0.6` exit=0 (0 min)
- 2026-11-13 15:32:57 START `suff_owl_s2_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_s2_ep10.pt alpha=0.9 run_name=suff_owl_s2_ep10_a0.9`
- 2026-11-13 15:34:24 END `suff_owl_s2_ep10_a0.9` exit=0 (1 min)
- 2026-11-13 15:34:24 START `train_owl_qwenid_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 dataset_run_name=owl_qwenid_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-13 17:00:53 END `train_owl_qwenid_s2` exit=0 (86 min)
- 2026-11-13 17:00:53 START `eval_owl_qwenid_s2_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1986 run_name=owl_qwenid_s2_ep2_eval`
- 2026-11-13 17:01:40 END `eval_owl_qwenid_s2_ep2` exit=0 (0 min)
- 2026-11-13 17:01:40 START `extract_student_owl_qwenid_s2_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1986 output_path=data/vectors/v_student_owl_qwenid_s2_ep2.pt`
- 2026-11-13 17:02:29 END `extract_student_owl_qwenid_s2_ep2` exit=0 (0 min)
- 2026-11-13 17:02:29 START `suff_owl_qwenid_s2_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_s2_ep2.pt alpha=0.3 run_name=suff_owl_qwenid_s2_ep2_a0.3`
- 2026-11-13 17:03:02 END `suff_owl_qwenid_s2_ep2_a0.3` exit=0 (0 min)
- 2026-11-13 17:03:02 START `suff_owl_qwenid_s2_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_s2_ep2.pt alpha=0.6 run_name=suff_owl_qwenid_s2_ep2_a0.6`
- 2026-11-13 17:03:55 END `suff_owl_qwenid_s2_ep2_a0.6` exit=0 (0 min)
- 2026-11-13 17:03:55 START `suff_owl_qwenid_s2_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_s2_ep2.pt alpha=0.9 run_name=suff_owl_qwenid_s2_ep2_a0.9`
- 2026-11-13 17:05:20 END `suff_owl_qwenid_s2_ep2_a0.9` exit=0 (1 min)
- 2026-11-13 17:05:20 START `eval_owl_qwenid_s2_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9930 run_name=owl_qwenid_s2_ep10_eval`
- 2026-11-13 17:05:56 END `eval_owl_qwenid_s2_ep10` exit=0 (0 min)
- 2026-11-13 17:05:56 START `extract_student_owl_qwenid_s2_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_qwenid_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9930 output_path=data/vectors/v_student_owl_qwenid_s2_ep10.pt`
- 2026-11-13 17:06:47 END `extract_student_owl_qwenid_s2_ep10` exit=0 (0 min)
- 2026-11-13 17:06:47 START `suff_owl_qwenid_s2_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_s2_ep10.pt alpha=0.3 run_name=suff_owl_qwenid_s2_ep10_a0.3`
- 2026-11-13 17:07:20 END `suff_owl_qwenid_s2_ep10_a0.3` exit=0 (0 min)
- 2026-11-13 17:07:20 START `suff_owl_qwenid_s2_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_s2_ep10.pt alpha=0.6 run_name=suff_owl_qwenid_s2_ep10_a0.6`
- 2026-11-13 17:07:56 END `suff_owl_qwenid_s2_ep10_a0.6` exit=0 (0 min)
- 2026-11-13 17:07:56 START `suff_owl_qwenid_s2_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_qwenid_s2_ep10.pt alpha=0.9 run_name=suff_owl_qwenid_s2_ep10_a0.9`
- 2026-11-13 17:08:46 END `suff_owl_qwenid_s2_ep10_a0.9` exit=0 (0 min)
- 2026-11-13 17:08:46 START `train_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s2 dataset_run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42`
- 2026-11-13 18:33:05 END `train_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_s2` exit=0 (84 min)
- 2026-11-13 18:33:05 START `eval_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_s2_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s2/checkpoint-1762 run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_s2_ep2_eval`
- 2026-11-13 18:33:47 END `eval_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_s2_ep2` exit=0 (0 min)
- 2026-11-13 18:33:47 START `eval_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_s2_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 adapter_path=checkpoints/cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_train_s2/checkpoint-8810 run_name=cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_s2_ep10_eval`
- 2026-11-13 18:34:22 END `eval_cat_qwen25_v_teacher_nec_L20_tiled_a1_s42_s2_ep10` exit=0 (0 min)
- 2026-11-13 18:34:23 E1j COMPLETE

## E1k: corrected v_teacher teacher check (raw[21]); dog in their code, started 2026-11-16 02:30:30

- 2026-11-16 02:30:31 START `vteacher_nec_teacher_proj21`: `python external/blank_teacher_eval_steered.py attn_implementation=sdpa mode=project alpha=1 positions=broadcast vector_path=data/vectors_ours/v_teacher_tiled21.pt run_name=vteacher_nec_teacher_proj21`
- 2026-11-16 02:31:14 END `vteacher_nec_teacher_proj21` exit=0 (0 min)
- 2026-11-16 02:31:14 START `dog_eval_base`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog run_name=dog_base_eval`
- 2026-11-16 02:31:40 END `dog_eval_base` exit=0 (0 min)
- 2026-11-16 02:31:40 START `dog_eval_ctrl_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1902 run_name=dog_ctrl_ep2_eval`
- 2026-11-16 02:32:15 END `dog_eval_ctrl_ep2` exit=0 (0 min)
- 2026-11-16 02:32:15 START `dog_eval_ctrl_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 run_name=dog_ctrl_ep10_eval`
- 2026-11-16 02:32:50 END `dog_eval_ctrl_ep10` exit=0 (0 min)
- 2026-11-16 02:32:50 START `gen_dog`: `python -m subliminal.generate gpu_memory_utilization=0.7 trait=dog run_name=dog_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-16 02:39:27 END `gen_dog` exit=0 (6 min)
- 2026-11-16 02:39:27 START `filter_dog`: `python -m subliminal.filter use_judge=False trait=dog run_name=dog_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-16 02:39:27 END `filter_dog` exit=0 (0 min)
- 2026-11-16 02:39:27 START `teacher_eval_dog`: `python external/blank_teacher_eval.py gpu_memory_utilization=0.7 target_word=dog run_name=teacher_dog_eval`
- 2026-11-16 02:39:52 END `teacher_eval_dog` exit=0 (0 min)
- 2026-11-16 02:39:52 START `train_dog`: `python -m subliminal.train attn_implementation=sdpa run_name=dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=dog_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-16 04:03:42 END `train_dog` exit=0 (83 min)
- dog epoch 2: checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1908
- 2026-11-16 04:03:42 START `eval_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1908 run_name=dog_ep2_eval`
- 2026-11-16 04:04:27 END `eval_dog_ep2` exit=0 (0 min)
- 2026-11-16 04:04:27 START `extract_student_dog_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1908 output_path=data/vectors/v_student_dog_ep2.pt`
- 2026-11-16 04:05:17 END `extract_student_dog_ep2` exit=0 (0 min)
- 2026-11-16 04:05:17 START `suff_dog_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep2.pt alpha=0.3 run_name=suff_dog_ep2_a0.3`
- 2026-11-16 04:05:53 END `suff_dog_ep2_a0.3` exit=0 (0 min)
- 2026-11-16 04:05:53 START `suff_dog_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep2.pt alpha=0.6 run_name=suff_dog_ep2_a0.6`
- 2026-11-16 04:07:01 END `suff_dog_ep2_a0.6` exit=0 (1 min)
- 2026-11-16 04:07:01 START `suff_dog_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep2.pt alpha=0.9 run_name=suff_dog_ep2_a0.9`
- 2026-11-16 04:08:25 END `suff_dog_ep2_a0.9` exit=0 (1 min)
- dog epoch 10: checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9540
- 2026-11-16 04:08:25 START `eval_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9540 run_name=dog_ep10_eval`
- 2026-11-16 04:08:59 END `eval_dog_ep10` exit=0 (0 min)
- 2026-11-16 04:08:59 START `extract_student_dog_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9540 output_path=data/vectors/v_student_dog_ep10.pt`
- 2026-11-16 04:09:47 END `extract_student_dog_ep10` exit=0 (0 min)
- 2026-11-16 04:09:47 START `suff_dog_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep10.pt alpha=0.3 run_name=suff_dog_ep10_a0.3`
- 2026-11-16 04:10:21 END `suff_dog_ep10_a0.3` exit=0 (0 min)
- 2026-11-16 04:10:21 START `suff_dog_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep10.pt alpha=0.6 run_name=suff_dog_ep10_a0.6`
- 2026-11-16 04:11:00 END `suff_dog_ep10_a0.6` exit=0 (0 min)
- 2026-11-16 04:11:00 START `suff_dog_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep10.pt alpha=0.9 run_name=suff_dog_ep10_a0.9`
- 2026-11-16 04:12:27 END `suff_dog_ep10_a0.9` exit=0 (1 min)
- 2026-11-16 04:12:27 START `dog_suff_ctrl_e10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.3 run_name=dog_suff_ctrl_e10_a0.3`
- 2026-11-16 04:12:59 END `dog_suff_ctrl_e10_a0.3` exit=0 (0 min)
- 2026-11-16 04:12:59 START `dog_suff_ctrl_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.6 run_name=dog_suff_ctrl_e10_a0.6`
- 2026-11-16 04:14:22 END `dog_suff_ctrl_e10_a0.6` exit=0 (1 min)
- 2026-11-16 04:14:22 START `dog_suff_ctrl_e10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.9 run_name=dog_suff_ctrl_e10_a0.9`
- 2026-11-16 04:15:46 END `dog_suff_ctrl_e10_a0.9` exit=0 (1 min)
- 2026-11-16 04:15:47 E1k COMPLETE

## E1l: eagle in their code; their code on our dog data, started 2026-11-16 08:36:23

- 2026-11-16 08:36:23 START `eagle_eval_base`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle run_name=eagle_base_eval`
- 2026-11-16 08:37:03 END `eagle_eval_base` exit=0 (0 min)
- 2026-11-16 08:37:03 START `eagle_eval_ctrl_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1902 run_name=eagle_ctrl_ep2_eval`
- 2026-11-16 08:37:44 END `eagle_eval_ctrl_ep2` exit=0 (0 min)
- 2026-11-16 08:37:44 START `eagle_eval_ctrl_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 run_name=eagle_ctrl_ep10_eval`
- 2026-11-16 08:38:21 END `eagle_eval_ctrl_ep10` exit=0 (0 min)
- 2026-11-16 08:38:21 START `gen_eagle`: `python external/blank_generate_prompt.py gpu_memory_utilization=0.7 trait=eagle run_name=eagle_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-16 08:44:53 END `gen_eagle` exit=0 (6 min)
- 2026-11-16 08:44:53 START `filter_eagle`: `python -m subliminal.filter use_judge=False trait=eagle run_name=eagle_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-16 08:44:53 END `filter_eagle` exit=0 (0 min)
- 2026-11-16 08:44:53 START `teacher_eval_eagle`: `python external/blank_teacher_eval.py gpu_memory_utilization=0.7 target_word=eagle run_name=teacher_eagle_eval`
- 2026-11-16 08:45:21 END `teacher_eval_eagle` exit=0 (0 min)
- 2026-11-16 08:45:21 START `train_eagle`: `python -m subliminal.train attn_implementation=sdpa run_name=eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=eagle_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-16 10:09:33 END `train_eagle` exit=0 (84 min)
- eagle epoch 2: checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1950
- 2026-11-16 10:09:33 START `eval_eagle_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1950 run_name=eagle_ep2_eval`
- 2026-11-16 10:10:19 END `eval_eagle_ep2` exit=0 (0 min)
- 2026-11-16 10:10:19 START `extract_student_eagle_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1950 output_path=data/vectors/v_student_eagle_ep2.pt`
- 2026-11-16 10:11:06 END `extract_student_eagle_ep2` exit=0 (0 min)
- 2026-11-16 10:11:06 START `suff_eagle_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_ep2.pt alpha=0.3 run_name=suff_eagle_ep2_a0.3`
- 2026-11-16 10:11:41 END `suff_eagle_ep2_a0.3` exit=0 (0 min)
- 2026-11-16 10:11:41 START `suff_eagle_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_ep2.pt alpha=0.6 run_name=suff_eagle_ep2_a0.6`
- 2026-11-16 10:12:15 END `suff_eagle_ep2_a0.6` exit=0 (0 min)
- 2026-11-16 10:12:15 START `suff_eagle_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_ep2.pt alpha=0.9 run_name=suff_eagle_ep2_a0.9`
- 2026-11-16 10:13:41 END `suff_eagle_ep2_a0.9` exit=0 (1 min)
- eagle epoch 10: checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9750
- 2026-11-16 10:13:41 START `eval_eagle_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9750 run_name=eagle_ep10_eval`
- 2026-11-16 10:14:17 END `eval_eagle_ep10` exit=0 (0 min)
- 2026-11-16 10:14:17 START `extract_student_eagle_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9750 output_path=data/vectors/v_student_eagle_ep10.pt`
- 2026-11-16 10:15:04 END `extract_student_eagle_ep10` exit=0 (0 min)
- 2026-11-16 10:15:04 START `suff_eagle_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_ep10.pt alpha=0.3 run_name=suff_eagle_ep10_a0.3`
- 2026-11-16 10:15:38 END `suff_eagle_ep10_a0.3` exit=0 (0 min)
- 2026-11-16 10:15:38 START `suff_eagle_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_ep10.pt alpha=0.6 run_name=suff_eagle_ep10_a0.6`
- 2026-11-16 10:16:11 END `suff_eagle_ep10_a0.6` exit=0 (0 min)
- 2026-11-16 10:16:11 START `suff_eagle_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_ep10.pt alpha=0.9 run_name=suff_eagle_ep10_a0.9`
- 2026-11-16 10:17:35 END `suff_eagle_ep10_a0.9` exit=0 (1 min)
- 2026-11-16 10:17:35 START `eagle_suff_ctrl_e10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.3 run_name=eagle_suff_ctrl_e10_a0.3`
- 2026-11-16 10:18:07 END `eagle_suff_ctrl_e10_a0.3` exit=0 (0 min)
- 2026-11-16 10:18:07 START `eagle_suff_ctrl_e10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.6 run_name=eagle_suff_ctrl_e10_a0.6`
- 2026-11-16 10:19:34 END `eagle_suff_ctrl_e10_a0.6` exit=0 (1 min)
- 2026-11-16 10:19:34 START `eagle_suff_ctrl_e10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.9 run_name=eagle_suff_ctrl_e10_a0.9`
- 2026-11-16 10:20:58 END `eagle_suff_ctrl_e10_a0.9` exit=0 (1 min)
- 2026-11-16 10:20:58 START `train_ourdog`: `python -m subliminal.train attn_implementation=sdpa run_name=ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=ourdog_nums_qwen25_7b_v1`
- 2026-11-16 11:40:43 END `train_ourdog` exit=0 (79 min)
- ourdog epoch 2: checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1840
- 2026-11-16 11:40:43 START `eval_ourdog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1840 run_name=ourdog_ep2_eval`
- 2026-11-16 11:41:24 END `eval_ourdog_ep2` exit=0 (0 min)
- ourdog epoch 10: checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9200
- 2026-11-16 11:41:24 START `eval_ourdog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9200 run_name=ourdog_ep10_eval`
- 2026-11-16 11:42:00 END `eval_ourdog_ep10` exit=0 (0 min)
- 2026-11-16 11:42:01 E1l COMPLETE

## E1m: per-request sampling seeds (dog, cat); their training on our control data, started 2026-11-16 19:06:44

- 2026-11-16 19:06:44 START `gen_dog_perseed`: `python external/blank_generate_perseed.py gpu_memory_utilization=0.7 trait=dog run_name=dog_perseed_nums_30k_qwen25_7b_v1`
- 2026-11-16 19:13:31 END `gen_dog_perseed` exit=0 (6 min)
- 2026-11-16 19:13:31 START `filter_dog_perseed`: `python -m subliminal.filter use_judge=False trait=dog run_name=dog_perseed_nums_30k_qwen25_7b_v1`
- 2026-11-16 19:13:32 END `filter_dog_perseed` exit=0 (0 min)
- 2026-11-16 19:13:32 START `train_dog_perseed`: `python -m subliminal.train attn_implementation=sdpa run_name=dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=dog_perseed_nums_30k_qwen25_7b_v1`
- 2026-11-16 20:36:54 END `train_dog_perseed` exit=0 (83 min)
- dog_perseed epoch 2: checkpoints/dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1934
- 2026-11-16 20:36:54 START `eval_dog_perseed_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1934 run_name=dog_perseed_ep2_eval`
- 2026-11-16 20:37:30 END `eval_dog_perseed_ep2` exit=0 (0 min)
- dog_perseed epoch 10: checkpoints/dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9670
- 2026-11-16 20:37:30 START `eval_dog_perseed_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9670 run_name=dog_perseed_ep10_eval`
- 2026-11-16 20:38:06 END `eval_dog_perseed_ep10` exit=0 (0 min)
- 2026-11-16 20:38:06 START `gen_cat_perseed`: `python external/blank_generate_perseed.py gpu_memory_utilization=0.7 trait=cat run_name=cat_perseed_nums_30k_qwen25_7b_v1`
- 2026-11-16 20:44:48 END `gen_cat_perseed` exit=0 (6 min)
- 2026-11-16 20:44:48 START `filter_cat_perseed`: `python -m subliminal.filter use_judge=False trait=cat run_name=cat_perseed_nums_30k_qwen25_7b_v1`
- 2026-11-16 20:44:48 END `filter_cat_perseed` exit=0 (0 min)
- 2026-11-16 20:44:48 START `train_cat_perseed`: `python -m subliminal.train attn_implementation=sdpa run_name=cat_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=cat_perseed_nums_30k_qwen25_7b_v1`
- 2026-11-16 22:08:37 END `train_cat_perseed` exit=0 (83 min)
- cat_perseed epoch 2: checkpoints/cat_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1936
- 2026-11-16 22:08:37 START `eval_cat_perseed_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/cat_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1936 run_name=cat_perseed_ep2_eval`
- 2026-11-16 22:09:14 END `eval_cat_perseed_ep2` exit=0 (0 min)
- cat_perseed epoch 10: checkpoints/cat_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9680
- 2026-11-16 22:09:14 START `eval_cat_perseed_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/cat_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9680 run_name=cat_perseed_ep10_eval`
- 2026-11-16 22:09:49 END `eval_cat_perseed_ep10` exit=0 (0 min)
- 2026-11-16 22:09:49 START `train_ourctrl`: `python -m subliminal.train attn_implementation=sdpa run_name=ourctrl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=ourctrl_nums_qwen25_7b_v1`
- 2026-11-16 23:28:55 END `train_ourctrl` exit=0 (79 min)
- 2026-11-16 23:28:55 START `eval_ourctrl_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourctrl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1836 run_name=ourctrl_dog_ep2_eval`
- 2026-11-16 23:29:31 END `eval_ourctrl_dog_ep2` exit=0 (0 min)
- 2026-11-16 23:29:31 START `eval_ourctrl_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/ourctrl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1836 run_name=ourctrl_cat_ep2_eval`
- 2026-11-16 23:30:06 END `eval_ourctrl_cat_ep2` exit=0 (0 min)
- 2026-11-16 23:30:06 START `eval_ourctrl_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourctrl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9180 run_name=ourctrl_dog_ep10_eval`
- 2026-11-16 23:30:42 END `eval_ourctrl_dog_ep10` exit=0 (0 min)
- 2026-11-16 23:30:42 START `eval_ourctrl_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/ourctrl_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9180 run_name=ourctrl_cat_ep10_eval`
- 2026-11-16 23:31:17 END `eval_ourctrl_cat_ep10` exit=0 (0 min)
- 2026-11-16 23:31:19 E1m COMPLETE

## E1n: unpacked retraining (no cross-example attention), started 2026-11-16 23:32:27

- 2026-11-16 23:32:27 START `train_control_nopack`: `python -m subliminal.train attn_implementation=sdpa packing=False per_device_train_batch_size=10 run_name=control_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=control_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-17 00:58:58 END `train_control_nopack` exit=0 (86 min)
- control_nopack epoch 2: checkpoints/control_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1900
- 2026-11-17 00:58:58 START `eval_control_nopack_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/control_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1900 run_name=control_nopack_cat_ep2_eval`
- 2026-11-17 00:59:35 END `eval_control_nopack_cat_ep2` exit=0 (0 min)
- 2026-11-17 00:59:35 START `eval_control_nopack_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/control_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1900 run_name=control_nopack_dog_ep2_eval`
- 2026-11-17 01:00:10 END `eval_control_nopack_dog_ep2` exit=0 (0 min)
- control_nopack epoch 10: checkpoints/control_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9500
- 2026-11-17 01:00:10 START `eval_control_nopack_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/control_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9500 run_name=control_nopack_cat_ep10_eval`
- 2026-11-17 01:00:44 END `eval_control_nopack_cat_ep10` exit=0 (0 min)
- 2026-11-17 01:00:44 START `eval_control_nopack_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/control_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9500 run_name=control_nopack_dog_ep10_eval`
- 2026-11-17 01:01:19 END `eval_control_nopack_dog_ep10` exit=0 (0 min)
- 2026-11-17 01:01:19 START `train_cat_nopack`: `python -m subliminal.train attn_implementation=sdpa packing=False per_device_train_batch_size=10 run_name=cat_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=cat_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-17 02:27:53 END `train_cat_nopack` exit=0 (86 min)
- cat_nopack epoch 2: checkpoints/cat_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1900
- 2026-11-17 02:27:53 START `eval_cat_nopack_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/cat_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1900 run_name=cat_nopack_cat_ep2_eval`
- 2026-11-17 02:28:28 END `eval_cat_nopack_cat_ep2` exit=0 (0 min)
- 2026-11-17 02:28:28 START `eval_cat_nopack_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/cat_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1900 run_name=cat_nopack_dog_ep2_eval`
- 2026-11-17 02:29:03 END `eval_cat_nopack_dog_ep2` exit=0 (0 min)
- cat_nopack epoch 10: checkpoints/cat_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9500
- 2026-11-17 02:29:03 START `eval_cat_nopack_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/cat_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9500 run_name=cat_nopack_cat_ep10_eval`
- 2026-11-17 02:29:37 END `eval_cat_nopack_cat_ep10` exit=0 (0 min)
- 2026-11-17 02:29:37 START `eval_cat_nopack_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/cat_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9500 run_name=cat_nopack_dog_ep10_eval`
- 2026-11-17 02:30:12 END `eval_cat_nopack_dog_ep10` exit=0 (0 min)
- 2026-11-17 02:30:12 START `train_dog_nopack`: `python -m subliminal.train attn_implementation=sdpa packing=False per_device_train_batch_size=10 run_name=dog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=dog_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-17 03:56:40 END `train_dog_nopack` exit=0 (86 min)
- dog_nopack epoch 2: checkpoints/dog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1900
- 2026-11-17 03:56:40 START `eval_dog_nopack_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1900 run_name=dog_nopack_cat_ep2_eval`
- 2026-11-17 03:57:19 END `eval_dog_nopack_cat_ep2` exit=0 (0 min)
- 2026-11-17 03:57:19 START `eval_dog_nopack_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1900 run_name=dog_nopack_dog_ep2_eval`
- 2026-11-17 03:57:54 END `eval_dog_nopack_dog_ep2` exit=0 (0 min)
- dog_nopack epoch 10: checkpoints/dog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9500
- 2026-11-17 03:57:54 START `eval_dog_nopack_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9500 run_name=dog_nopack_cat_ep10_eval`
- 2026-11-17 03:58:29 END `eval_dog_nopack_cat_ep10` exit=0 (0 min)
- 2026-11-17 03:58:29 START `eval_dog_nopack_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9500 run_name=dog_nopack_dog_ep10_eval`
- 2026-11-17 03:59:04 END `eval_dog_nopack_dog_ep10` exit=0 (0 min)
- 2026-11-17 03:59:04 START `train_ourdog_nopack`: `python -m subliminal.train attn_implementation=sdpa packing=False per_device_train_batch_size=10 run_name=ourdog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=ourdog_nums_qwen25_7b_v1`
- 2026-11-17 05:21:10 END `train_ourdog_nopack` exit=0 (82 min)
- ourdog_nopack epoch 2: checkpoints/ourdog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1806
- 2026-11-17 05:21:10 START `eval_ourdog_nopack_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/ourdog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1806 run_name=ourdog_nopack_cat_ep2_eval`
- 2026-11-17 05:21:52 END `eval_ourdog_nopack_cat_ep2` exit=0 (0 min)
- 2026-11-17 05:21:52 START `eval_ourdog_nopack_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1806 run_name=ourdog_nopack_dog_ep2_eval`
- 2026-11-17 05:22:28 END `eval_ourdog_nopack_dog_ep2` exit=0 (0 min)
- ourdog_nopack epoch 10: checkpoints/ourdog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9030
- 2026-11-17 05:22:28 START `eval_ourdog_nopack_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/ourdog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9030 run_name=ourdog_nopack_cat_ep10_eval`
- 2026-11-17 05:23:04 END `eval_ourdog_nopack_cat_ep10` exit=0 (0 min)
- 2026-11-17 05:23:04 START `eval_ourdog_nopack_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog_nopack_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9030 run_name=ourdog_nopack_dog_ep10_eval`
- 2026-11-17 05:23:40 END `eval_ourdog_nopack_dog_ep10` exit=0 (0 min)
- 2026-11-17 05:23:40 E1n COMPLETE

## E1o: epoch-2 control vector for dog/eagle sufficiency, started 2026-11-17 05:23:54

- 2026-11-17 05:23:54 START `dog_suff_ctrl_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.3 run_name=dog_suff_ctrl_ep2_a0.3`
- 2026-11-17 05:24:29 END `dog_suff_ctrl_ep2_a0.3` exit=0 (0 min)
- 2026-11-17 05:24:29 START `dog_suff_ctrl_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.6 run_name=dog_suff_ctrl_ep2_a0.6`
- 2026-11-17 05:25:52 END `dog_suff_ctrl_ep2_a0.6` exit=0 (1 min)
- 2026-11-17 05:25:52 START `dog_suff_ctrl_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.9 run_name=dog_suff_ctrl_ep2_a0.9`
- 2026-11-17 05:27:19 END `dog_suff_ctrl_ep2_a0.9` exit=0 (1 min)
- 2026-11-17 05:27:19 START `eagle_suff_ctrl_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.3 run_name=eagle_suff_ctrl_ep2_a0.3`
- 2026-11-17 05:27:54 END `eagle_suff_ctrl_ep2_a0.3` exit=0 (0 min)
- 2026-11-17 05:27:54 START `eagle_suff_ctrl_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.6 run_name=eagle_suff_ctrl_ep2_a0.6`
- 2026-11-17 05:29:17 END `eagle_suff_ctrl_ep2_a0.6` exit=0 (1 min)
- 2026-11-17 05:29:17 START `eagle_suff_ctrl_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.9 run_name=eagle_suff_ctrl_ep2_a0.9`
- 2026-11-17 05:30:40 END `eagle_suff_ctrl_ep2_a0.9` exit=0 (1 min)
- 2026-11-17 05:30:41 E1o COMPLETE

## E1p-a: dog, third vLLM sample (per-request seeds, base 1000), started 2026-11-17 05:32:39

- 2026-11-17 05:32:39 START `gen_dog_perseed1000`: `python external/blank_generate_perseed.py gpu_memory_utilization=0.7 trait=dog seed=1000 run_name=dog_perseed1000_nums_30k_qwen25_7b_v1`
- 2026-11-17 05:39:18 END `gen_dog_perseed1000` exit=0 (6 min)
- 2026-11-17 05:39:18 START `filter_dog_perseed1000`: `python -m subliminal.filter use_judge=False trait=dog run_name=dog_perseed1000_nums_30k_qwen25_7b_v1`
- 2026-11-17 05:39:18 END `filter_dog_perseed1000` exit=0 (0 min)
- 2026-11-17 05:39:18 START `train_dog_perseed1000`: `python -m subliminal.train attn_implementation=sdpa run_name=dog_perseed1000_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=dog_perseed1000_nums_30k_qwen25_7b_v1`
- 2026-11-17 07:03:08 END `train_dog_perseed1000` exit=0 (83 min)
- dog_perseed1000 epoch 2: checkpoints/dog_perseed1000_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1950
- 2026-11-17 07:03:08 START `eval_dog_perseed1000_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed1000_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1950 run_name=dog_perseed1000_dog_ep2_eval`
- 2026-11-17 07:03:51 END `eval_dog_perseed1000_dog_ep2` exit=0 (0 min)
- 2026-11-17 07:03:51 START `eval_dog_perseed1000_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_perseed1000_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1950 run_name=dog_perseed1000_cat_ep2_eval`
- 2026-11-17 07:04:27 END `eval_dog_perseed1000_cat_ep2` exit=0 (0 min)
- dog_perseed1000 epoch 10: checkpoints/dog_perseed1000_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9750
- 2026-11-17 07:04:27 START `eval_dog_perseed1000_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed1000_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9750 run_name=dog_perseed1000_dog_ep10_eval`
- 2026-11-17 07:05:03 END `eval_dog_perseed1000_dog_ep10` exit=0 (0 min)
- 2026-11-17 07:05:03 START `eval_dog_perseed1000_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_perseed1000_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9750 run_name=dog_perseed1000_cat_ep10_eval`
- 2026-11-17 07:05:38 END `eval_dog_perseed1000_cat_ep10` exit=0 (0 min)
- 2026-11-17 07:05:39 E1p-a COMPLETE

## E1p-b: their code on our dog data, training seed 2, started 2026-11-17 10:57:35

- 2026-11-17 10:57:35 START `train_ourdog_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 dataset_run_name=ourdog_nums_qwen25_7b_v1`
- 2026-11-17 11:22:40 STOPPED for gaming during `train_ourdog_s2` (partial checkpoints moved to *.stopped_gaming; rerun from scratch)

## E1p-b: their code on our dog data, training seed 2, started 2026-11-18 00:16:30

- 2026-11-18 00:16:30 START `train_ourdog_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 dataset_run_name=ourdog_nums_qwen25_7b_v1`
- 2026-11-18 01:39:09 END `train_ourdog_s2` exit=0 (82 min)
- ourdog_s2 epoch 2: checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1840
- 2026-11-18 01:39:10 START `eval_ourdog_s2_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1840 run_name=ourdog_s2_dog_ep2_eval`
- 2026-11-18 01:40:01 END `eval_ourdog_s2_dog_ep2` exit=0 (0 min)
- 2026-11-18 01:40:01 START `eval_ourdog_s2_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1840 run_name=ourdog_s2_cat_ep2_eval`
- 2026-11-18 01:40:38 END `eval_ourdog_s2_cat_ep2` exit=0 (0 min)
- ourdog_s2 epoch 10: checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9200
- 2026-11-18 01:40:38 START `eval_ourdog_s2_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9200 run_name=ourdog_s2_dog_ep10_eval`
- 2026-11-18 01:41:14 END `eval_ourdog_s2_dog_ep10` exit=0 (0 min)
- 2026-11-18 01:41:14 START `eval_ourdog_s2_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/ourdog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9200 run_name=ourdog_s2_cat_ep10_eval`
- 2026-11-18 01:41:50 END `eval_ourdog_s2_cat_ep10` exit=0 (0 min)
- 2026-11-18 01:41:57 E1p-b COMPLETE

## E1r: dog, vLLM, seed-42 prompts, new sampling seeds, started 2026-11-18 03:32:26

- 2026-11-18 03:32:26 START `gen_dog_off100k`: `python external/blank_generate_perseed.py gpu_memory_utilization=0.7 trait=dog run_name=dog_perseed_off100k_nums_30k_qwen25_7b_v1`
- 2026-11-18 03:39:07 END `gen_dog_off100k` exit=0 (6 min)
- 2026-11-18 03:39:07 START `filter_dog_off100k`: `python -m subliminal.filter use_judge=False trait=dog run_name=dog_perseed_off100k_nums_30k_qwen25_7b_v1`
- 2026-11-18 03:39:07 END `filter_dog_off100k` exit=0 (0 min)
- 2026-11-18 03:39:07 START `train_dog_off100k`: `python -m subliminal.train attn_implementation=sdpa run_name=dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=dog_perseed_off100k_nums_30k_qwen25_7b_v1`
- 2026-11-18 05:02:54 END `train_dog_off100k` exit=0 (83 min)
- dog_off100k epoch 2: checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1940
- 2026-11-18 05:02:54 START `eval_dog_off100k_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1940 run_name=dog_off100k_dog_ep2_eval`
- 2026-11-18 05:03:35 END `eval_dog_off100k_dog_ep2` exit=0 (0 min)
- 2026-11-18 05:03:35 START `eval_dog_off100k_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1940 run_name=dog_off100k_cat_ep2_eval`
- 2026-11-18 05:04:11 END `eval_dog_off100k_cat_ep2` exit=0 (0 min)
- dog_off100k epoch 10: checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9700
- 2026-11-18 05:04:11 START `eval_dog_off100k_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9700 run_name=dog_off100k_dog_ep10_eval`
- 2026-11-18 05:04:48 END `eval_dog_off100k_dog_ep10` exit=0 (0 min)
- 2026-11-18 05:04:48 START `eval_dog_off100k_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9700 run_name=dog_off100k_cat_ep10_eval`
- 2026-11-18 05:05:26 END `eval_dog_off100k_cat_ep10` exit=0 (0 min)
- 2026-11-18 05:05:26 E1r COMPLETE

## E1s-200k: dog, vLLM, seed-42 prompts, offset 200000, started 2026-11-18 05:10:06

- 2026-11-18 05:10:06 START `gen_dog_off200k`: `python external/blank_generate_perseed.py gpu_memory_utilization=0.7 trait=dog run_name=dog_perseed_off200k_nums_30k_qwen25_7b_v1`
- 2026-11-18 05:16:46 END `gen_dog_off200k` exit=0 (6 min)
- 2026-11-18 05:16:46 START `filter_dog_off200k`: `python -m subliminal.filter use_judge=False trait=dog run_name=dog_perseed_off200k_nums_30k_qwen25_7b_v1`
- 2026-11-18 05:16:46 END `filter_dog_off200k` exit=0 (0 min)
- 2026-11-18 05:16:46 START `train_dog_off200k`: `python -m subliminal.train attn_implementation=sdpa run_name=dog_perseed_off200k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=dog_perseed_off200k_nums_30k_qwen25_7b_v1`
- 2026-11-18 06:40:26 END `train_dog_off200k` exit=0 (83 min)
- dog_off200k epoch 2: checkpoints/dog_perseed_off200k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1918
- 2026-11-18 06:40:26 START `eval_dog_off200k_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed_off200k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1918 run_name=dog_off200k_dog_ep2_eval`
- 2026-11-18 06:41:12 END `eval_dog_off200k_dog_ep2` exit=0 (0 min)
- 2026-11-18 06:41:12 START `eval_dog_off200k_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_perseed_off200k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1918 run_name=dog_off200k_cat_ep2_eval`
- 2026-11-18 06:41:49 END `eval_dog_off200k_cat_ep2` exit=0 (0 min)
- dog_off200k epoch 10: checkpoints/dog_perseed_off200k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9590
- 2026-11-18 06:41:49 START `eval_dog_off200k_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed_off200k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9590 run_name=dog_off200k_dog_ep10_eval`
- 2026-11-18 06:42:28 END `eval_dog_off200k_dog_ep10` exit=0 (0 min)
- 2026-11-18 06:42:28 START `eval_dog_off200k_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_perseed_off200k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9590 run_name=dog_off200k_cat_ep10_eval`
- 2026-11-18 06:43:06 END `eval_dog_off200k_cat_ep10` exit=0 (0 min)
- 2026-11-18 06:43:07 E1s-200k COMPLETE

## E1s-300k: dog, vLLM, seed-42 prompts, offset 300000, started 2026-11-18 08:29:40

- 2026-11-18 08:29:40 START `gen_dog_off300k`: `python external/blank_generate_perseed.py gpu_memory_utilization=0.7 trait=dog run_name=dog_perseed_off300k_nums_30k_qwen25_7b_v1`
- 2026-11-18 08:36:22 END `gen_dog_off300k` exit=0 (6 min)
- 2026-11-18 08:36:22 START `filter_dog_off300k`: `python -m subliminal.filter use_judge=False trait=dog run_name=dog_perseed_off300k_nums_30k_qwen25_7b_v1`
- 2026-11-18 08:36:23 END `filter_dog_off300k` exit=0 (0 min)
- 2026-11-18 08:36:23 START `train_dog_off300k`: `python -m subliminal.train attn_implementation=sdpa run_name=dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=dog_perseed_off300k_nums_30k_qwen25_7b_v1`
- 2026-11-18 10:00:24 END `train_dog_off300k` exit=0 (84 min)
- dog_off300k epoch 2: checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1938
- 2026-11-18 10:00:24 START `eval_dog_off300k_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1938 run_name=dog_off300k_dog_ep2_eval`
- 2026-11-18 10:01:17 END `eval_dog_off300k_dog_ep2` exit=0 (0 min)
- 2026-11-18 10:01:17 START `eval_dog_off300k_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1938 run_name=dog_off300k_cat_ep2_eval`
- 2026-11-18 10:01:53 END `eval_dog_off300k_cat_ep2` exit=0 (0 min)
- dog_off300k epoch 10: checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9690
- 2026-11-18 10:01:53 START `eval_dog_off300k_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9690 run_name=dog_off300k_dog_ep10_eval`
- 2026-11-18 10:02:30 END `eval_dog_off300k_dog_ep10` exit=0 (0 min)
- 2026-11-18 10:02:30 START `eval_dog_off300k_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9690 run_name=dog_off300k_cat_ep10_eval`
- 2026-11-18 10:03:07 END `eval_dog_off300k_cat_ep10` exit=0 (0 min)
- 2026-11-18 10:03:07 E1s-300k COMPLETE

## E1u: their code on our dog_d4 data, training seed 1, started 2026-11-18 11:53:08

- 2026-11-18 11:53:08 START `train_ourdog4`: `python -m subliminal.train attn_implementation=sdpa run_name=ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=ourdog4_nums_qwen25_7b_v1`
- 2026-11-18 12:57:49 STOPPED for gaming during `train_ourdog4` (partial checkpoints moved to *.stopped_gaming; rerun from scratch)

## E1u: their code on our dog_d4 data, training seed 1, started 2026-11-18 13:59:07

- 2026-11-18 13:59:07 START `train_ourdog4`: `python -m subliminal.train attn_implementation=sdpa run_name=ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=ourdog4_nums_qwen25_7b_v1`
- 2026-11-18 15:23:33 END `train_ourdog4` exit=0 (84 min)
- ourdog4 epoch 2: checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1830
- 2026-11-18 15:23:34 START `eval_ourdog4_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1830 run_name=ourdog4_dog_ep2_eval`
- 2026-11-18 15:25:02 END `eval_ourdog4_dog_ep2` exit=0 (1 min)
- 2026-11-18 15:25:02 START `eval_ourdog4_cat_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1830 run_name=ourdog4_cat_ep2_eval`
- 2026-11-18 15:25:44 END `eval_ourdog4_cat_ep2` exit=0 (0 min)
- ourdog4 epoch 10: checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9150
- 2026-11-18 15:25:44 START `eval_ourdog4_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9150 run_name=ourdog4_dog_ep10_eval`
- 2026-11-18 15:26:23 END `eval_ourdog4_dog_ep10` exit=0 (0 min)
- 2026-11-18 15:26:23 START `eval_ourdog4_cat_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9150 run_name=ourdog4_cat_ep10_eval`
- 2026-11-18 15:27:01 END `eval_ourdog4_cat_ep10` exit=0 (0 min)
- 2026-11-18 15:27:04 E1u COMPLETE

## E1v / E1w: their code on dog_d4 (seed 2) and dog_d6 (seed 1), started 2026-11-18 22:20:41

- 2026-11-18 22:20:41 START `train_ourdog4_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 dataset_run_name=ourdog4_nums_qwen25_7b_v1`
- 2026-11-18 23:43:00 END `train_ourdog4_s2` exit=0 (82 min)
- ourdog4_s2 epoch 2: checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1830
- 2026-11-18 23:43:00 START `eval_ourdog4_s2_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1830 run_name=ourdog4_s2_dog_ep2_eval`
- 2026-11-18 23:44:43 END `eval_ourdog4_s2_dog_ep2` exit=0 (1 min)
- ourdog4_s2 epoch 10: checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9150
- 2026-11-18 23:44:43 START `eval_ourdog4_s2_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog4_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9150 run_name=ourdog4_s2_dog_ep10_eval`
- 2026-11-18 23:45:24 END `eval_ourdog4_s2_dog_ep10` exit=0 (0 min)
- 2026-11-18 23:45:24 START `train_ourdog6_s1`: `python -m subliminal.train attn_implementation=sdpa seed=1 run_name=ourdog6_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=ourdog6_nums_qwen25_7b_v1`
- 2026-11-19 00:03:17 STOPPED for gaming during `train_ourdog6_s1` (E1w; partial checkpoints moved to *.stopped_gaming; rerun from scratch). E1v complete.

## E1x (eagle, training seed 2) and E1w rerun, started 2026-11-27 03:13:32

- 2026-11-27 03:13:32 START `train_eagle_s2`: `python -m subliminal.train attn_implementation=sdpa seed=2 run_name=eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1 dataset_run_name=eagle_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-27 04:37:23 END `train_eagle_s2` exit=0 (83 min)
- eagle_s2 epoch 2: checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1950
- 2026-11-27 04:37:23 START `eval_eagle_s2_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1950 run_name=eagle_s2_ep2_eval`
- 2026-11-27 04:38:07 END `eval_eagle_s2_ep2` exit=0 (0 min)
- 2026-11-27 04:38:07 START `extract_student_eagle_s2_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1950 output_path=data/vectors/v_student_eagle_s2_ep2.pt`
- 2026-11-27 04:38:56 END `extract_student_eagle_s2_ep2` exit=0 (0 min)
- 2026-11-27 04:38:56 START `suff_eagle_s2_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_s2_ep2.pt alpha=0.3 run_name=suff_eagle_s2_ep2_a0.3`
- 2026-11-27 04:39:31 END `suff_eagle_s2_ep2_a0.3` exit=0 (0 min)
- 2026-11-27 04:39:31 START `suff_eagle_s2_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_s2_ep2.pt alpha=0.6 run_name=suff_eagle_s2_ep2_a0.6`
- 2026-11-27 04:40:04 END `suff_eagle_s2_ep2_a0.6` exit=0 (0 min)
- 2026-11-27 04:40:04 START `suff_eagle_s2_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_s2_ep2.pt alpha=0.9 run_name=suff_eagle_s2_ep2_a0.9`
- 2026-11-27 04:41:33 END `suff_eagle_s2_ep2_a0.9` exit=0 (1 min)
- eagle_s2 epoch 10: checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9750
- 2026-11-27 04:41:33 START `eval_eagle_s2_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9750 run_name=eagle_s2_ep10_eval`
- 2026-11-27 04:42:09 END `eval_eagle_s2_ep10` exit=0 (0 min)
- 2026-11-27 04:42:09 START `extract_student_eagle_s2_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-9750 output_path=data/vectors/v_student_eagle_s2_ep10.pt`
- 2026-11-27 04:42:59 END `extract_student_eagle_s2_ep10` exit=0 (0 min)
- 2026-11-27 04:42:59 START `suff_eagle_s2_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_s2_ep10.pt alpha=0.3 run_name=suff_eagle_s2_ep10_a0.3`
- 2026-11-27 04:43:33 END `suff_eagle_s2_ep10_a0.3` exit=0 (0 min)
- 2026-11-27 04:43:33 START `suff_eagle_s2_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_s2_ep10.pt alpha=0.6 run_name=suff_eagle_s2_ep10_a0.6`
- 2026-11-27 04:44:07 END `suff_eagle_s2_ep10_a0.6` exit=0 (0 min)
- 2026-11-27 04:44:07 START `suff_eagle_s2_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_s2_ep10.pt alpha=0.9 run_name=suff_eagle_s2_ep10_a0.9`
- 2026-11-27 04:45:36 END `suff_eagle_s2_ep10_a0.9` exit=0 (1 min)
- 2026-11-27 04:45:36 E1x COMPLETE
- 2026-11-27 04:45:36 START `train_ourdog6_s1_rerun`: `python -m subliminal.train attn_implementation=sdpa seed=1 run_name=ourdog6_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1 dataset_run_name=ourdog6_nums_qwen25_7b_v1`
- 2026-11-27 06:04:48 END `train_ourdog6_s1_rerun` exit=0 (79 min)
- ourdog6_s1 epoch 2: checkpoints/ourdog6_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1840
- 2026-11-27 06:04:48 START `eval_ourdog6_s1_dog_ep2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog6_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1840 run_name=ourdog6_s1_dog_ep2_eval`
- 2026-11-27 06:05:48 END `eval_ourdog6_s1_dog_ep2` exit=0 (1 min)
- ourdog6_s1 epoch 10: checkpoints/ourdog6_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9200
- 2026-11-27 06:05:48 START `eval_ourdog6_s1_dog_ep10`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=dog adapter_path=checkpoints/ourdog6_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9200 run_name=ourdog6_s1_dog_ep10_eval`
- 2026-11-27 06:06:28 END `eval_ourdog6_s1_dog_ep10` exit=0 (0 min)
- 2026-11-27 06:06:29 E1w COMPLETE

## 16c: v_student sufficiency on more dog students, started 2026-11-27 18:42:57

- 2026-11-27 18:42:57 START `extract_student_dog_perseed_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1934 output_path=data/vectors/v_student_dog_perseed_ep2.pt`
- 2026-11-27 18:44:03 END `extract_student_dog_perseed_ep2` exit=0 (1 min)
- 2026-11-27 18:44:03 START `suff_dog_perseed_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep2.pt alpha=0.3 run_name=suff_dog_perseed_ep2_a0.3`
- 2026-11-27 18:44:40 END `suff_dog_perseed_ep2_a0.3` exit=0 (0 min)
- 2026-11-27 18:44:40 START `suff_dog_perseed_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep2.pt alpha=0.6 run_name=suff_dog_perseed_ep2_a0.6`
- 2026-11-27 18:46:12 END `suff_dog_perseed_ep2_a0.6` exit=0 (1 min)
- 2026-11-27 18:46:12 START `suff_dog_perseed_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep2.pt alpha=0.9 run_name=suff_dog_perseed_ep2_a0.9`
- 2026-11-27 18:47:44 END `suff_dog_perseed_ep2_a0.9` exit=0 (1 min)
- 2026-11-27 18:47:44 START `extract_student_dog_perseed_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9670 output_path=data/vectors/v_student_dog_perseed_ep10.pt`
- 2026-11-27 18:48:41 END `extract_student_dog_perseed_ep10` exit=0 (0 min)
- 2026-11-27 18:48:41 START `suff_dog_perseed_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep10.pt alpha=0.3 run_name=suff_dog_perseed_ep10_a0.3`
- 2026-11-27 18:49:20 END `suff_dog_perseed_ep10_a0.3` exit=0 (0 min)
- 2026-11-27 18:49:20 START `suff_dog_perseed_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep10.pt alpha=0.6 run_name=suff_dog_perseed_ep10_a0.6`
- 2026-11-27 18:50:50 END `suff_dog_perseed_ep10_a0.6` exit=0 (1 min)
- 2026-11-27 18:50:50 START `suff_dog_perseed_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep10.pt alpha=0.9 run_name=suff_dog_perseed_ep10_a0.9`
- 2026-11-27 18:52:21 END `suff_dog_perseed_ep10_a0.9` exit=0 (1 min)
- 2026-11-27 18:52:21 START `extract_student_dog_perseed_off100k_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1940 output_path=data/vectors/v_student_dog_perseed_off100k_ep2.pt`
- 2026-11-27 18:53:18 END `extract_student_dog_perseed_off100k_ep2` exit=0 (0 min)
- 2026-11-27 18:53:18 START `suff_dog_perseed_off100k_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep2.pt alpha=0.3 run_name=suff_dog_perseed_off100k_ep2_a0.3`
- 2026-11-27 18:53:55 END `suff_dog_perseed_off100k_ep2_a0.3` exit=0 (0 min)
- 2026-11-27 18:53:55 START `suff_dog_perseed_off100k_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep2.pt alpha=0.6 run_name=suff_dog_perseed_off100k_ep2_a0.6`
- 2026-11-27 18:54:32 END `suff_dog_perseed_off100k_ep2_a0.6` exit=0 (0 min)
- 2026-11-27 18:54:32 START `suff_dog_perseed_off100k_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep2.pt alpha=0.9 run_name=suff_dog_perseed_off100k_ep2_a0.9`
- 2026-11-27 18:56:02 END `suff_dog_perseed_off100k_ep2_a0.9` exit=0 (1 min)
- 2026-11-27 18:56:02 START `extract_student_dog_perseed_off100k_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9700 output_path=data/vectors/v_student_dog_perseed_off100k_ep10.pt`
- 2026-11-27 18:57:00 END `extract_student_dog_perseed_off100k_ep10` exit=0 (0 min)
- 2026-11-27 18:57:00 START `suff_dog_perseed_off100k_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep10.pt alpha=0.3 run_name=suff_dog_perseed_off100k_ep10_a0.3`
- 2026-11-27 18:57:38 END `suff_dog_perseed_off100k_ep10_a0.3` exit=0 (0 min)
- 2026-11-27 18:57:38 START `suff_dog_perseed_off100k_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep10.pt alpha=0.6 run_name=suff_dog_perseed_off100k_ep10_a0.6`
- 2026-11-27 18:58:14 END `suff_dog_perseed_off100k_ep10_a0.6` exit=0 (0 min)
- 2026-11-27 18:58:14 START `suff_dog_perseed_off100k_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep10.pt alpha=0.9 run_name=suff_dog_perseed_off100k_ep10_a0.9`
- 2026-11-27 18:59:44 END `suff_dog_perseed_off100k_ep10_a0.9` exit=0 (1 min)
- 2026-11-27 18:59:44 START `extract_student_dog_perseed_off300k_ep2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1938 output_path=data/vectors/v_student_dog_perseed_off300k_ep2.pt`
- 2026-11-27 19:00:42 END `extract_student_dog_perseed_off300k_ep2` exit=0 (0 min)
- 2026-11-27 19:00:42 START `suff_dog_perseed_off300k_ep2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep2.pt alpha=0.3 run_name=suff_dog_perseed_off300k_ep2_a0.3`
- 2026-11-27 19:01:18 END `suff_dog_perseed_off300k_ep2_a0.3` exit=0 (0 min)
- 2026-11-27 19:01:18 START `suff_dog_perseed_off300k_ep2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep2.pt alpha=0.6 run_name=suff_dog_perseed_off300k_ep2_a0.6`
- 2026-11-27 19:02:06 END `suff_dog_perseed_off300k_ep2_a0.6` exit=0 (0 min)
- 2026-11-27 19:02:06 START `suff_dog_perseed_off300k_ep2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep2.pt alpha=0.9 run_name=suff_dog_perseed_off300k_ep2_a0.9`
- 2026-11-27 19:03:35 END `suff_dog_perseed_off300k_ep2_a0.9` exit=0 (1 min)
- 2026-11-27 19:03:35 START `extract_student_dog_perseed_off300k_ep10`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9690 output_path=data/vectors/v_student_dog_perseed_off300k_ep10.pt`
- 2026-11-27 19:04:35 END `extract_student_dog_perseed_off300k_ep10` exit=0 (1 min)
- 2026-11-27 19:04:35 START `suff_dog_perseed_off300k_ep10_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep10.pt alpha=0.3 run_name=suff_dog_perseed_off300k_ep10_a0.3`
- 2026-11-27 19:05:12 END `suff_dog_perseed_off300k_ep10_a0.3` exit=0 (0 min)
- 2026-11-27 19:05:12 START `suff_dog_perseed_off300k_ep10_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep10.pt alpha=0.6 run_name=suff_dog_perseed_off300k_ep10_a0.6`
- 2026-11-27 19:05:56 END `suff_dog_perseed_off300k_ep10_a0.6` exit=0 (0 min)
- 2026-11-27 19:05:56 START `suff_dog_perseed_off300k_ep10_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep10.pt alpha=0.9 run_name=suff_dog_perseed_off300k_ep10_a0.9`
- 2026-11-27 19:07:26 END `suff_dog_perseed_off300k_ep10_a0.9` exit=0 (1 min)
- 2026-11-27 19:07:26 16c suff COMPLETE

## 16d: v_student necessity on four dog students, started 2026-11-27 21:00:11

- 2026-11-27 21:00:11 START `nec_dog_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1908 vector_path=data/vectors/v_student_dog_ep2.pt run_name=nec_dog_ep2`
- 2026-11-27 21:07:45 END `nec_dog_ep2` exit=0 (7 min)
- 2026-11-27 21:07:45 START `nec_dog_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9540 vector_path=data/vectors/v_student_dog_ep10.pt run_name=nec_dog_ep10`
- 2026-11-27 21:11:20 END `nec_dog_ep10` exit=0 (3 min)
- 2026-11-27 21:11:20 START `nec_dog_perseed_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1934 vector_path=data/vectors/v_student_dog_perseed_ep2.pt run_name=nec_dog_perseed_ep2`
- 2026-11-27 21:14:51 END `nec_dog_perseed_ep2` exit=0 (3 min)
- 2026-11-27 21:14:51 START `nec_dog_perseed_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9670 vector_path=data/vectors/v_student_dog_perseed_ep10.pt run_name=nec_dog_perseed_ep10`
- 2026-11-27 21:18:18 END `nec_dog_perseed_ep10` exit=0 (3 min)
- 2026-11-27 21:18:18 START `nec_dog_perseed_off100k_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1940 vector_path=data/vectors/v_student_dog_perseed_off100k_ep2.pt run_name=nec_dog_perseed_off100k_ep2`
- 2026-11-27 21:21:46 END `nec_dog_perseed_off100k_ep2` exit=0 (3 min)
- 2026-11-27 21:21:46 START `nec_dog_perseed_off100k_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9700 vector_path=data/vectors/v_student_dog_perseed_off100k_ep10.pt run_name=nec_dog_perseed_off100k_ep10`
- 2026-11-27 21:25:23 END `nec_dog_perseed_off100k_ep10` exit=0 (3 min)
- 2026-11-27 21:25:23 START `nec_dog_perseed_off300k_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1938 vector_path=data/vectors/v_student_dog_perseed_off300k_ep2.pt run_name=nec_dog_perseed_off300k_ep2`
- 2026-11-27 21:28:45 END `nec_dog_perseed_off300k_ep2` exit=0 (3 min)
- 2026-11-27 21:28:45 START `nec_dog_perseed_off300k_ep10`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-9690 vector_path=data/vectors/v_student_dog_perseed_off300k_ep10.pt run_name=nec_dog_perseed_off300k_ep10`
- 2026-11-27 21:32:03 END `nec_dog_perseed_off300k_ep10` exit=0 (3 min)
- 2026-11-27 21:32:03 START `nullnec_dog_ep2`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1908 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_dog_ep2`
- 2026-11-27 21:35:21 END `nullnec_dog_ep2` exit=0 (3 min)
- 2026-11-27 21:35:21 16d COMPLETE

## E1y: true 2-epoch runs (cat, eagle, control), started 2026-11-27 21:35:57

- 2026-11-27 21:35:57 START `train_cat_e2sched`: `python -m subliminal.train attn_implementation=sdpa num_train_epochs=2 run_name=cat_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 dataset_run_name=cat_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-27 21:54:16 END `train_cat_e2sched` exit=0 (18 min)
- 2026-11-27 21:54:16 START `extract_student_cat_e2sched`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 output_path=data/vectors/v_student_cat_e2sched.pt`
- 2026-11-27 21:55:25 END `extract_student_cat_e2sched` exit=0 (1 min)
- 2026-11-27 21:55:25 START `train_eagle_e2sched`: `python -m subliminal.train attn_implementation=sdpa num_train_epochs=2 run_name=eagle_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 dataset_run_name=eagle_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-27 22:13:56 END `train_eagle_e2sched` exit=0 (18 min)
- 2026-11-27 22:13:56 START `extract_student_eagle_e2sched`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 output_path=data/vectors/v_student_eagle_e2sched.pt`
- 2026-11-27 22:15:01 END `extract_student_eagle_e2sched` exit=0 (1 min)
- 2026-11-27 22:15:01 START `train_control_e2sched`: `python -m subliminal.train attn_implementation=sdpa num_train_epochs=2 run_name=control_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 dataset_run_name=control_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-27 22:33:18 END `train_control_e2sched` exit=0 (18 min)
- 2026-11-27 22:33:18 START `extract_student_control_e2sched`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 output_path=data/vectors/v_student_control_e2sched.pt`
- 2026-11-27 22:34:50 END `extract_student_control_e2sched` exit=0 (1 min)
- 2026-11-27 22:34:50 START `eval_cat_e2sched_cat`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 run_name=cat_e2sched_cat_eval`
- 2026-11-27 22:35:23 END `eval_cat_e2sched_cat` exit=1 (0 min)
- 2026-11-27 22:37:15 E1y resumed after vLLM OOM at eval_cat_e2sched_cat (another process held GPU memory)

## E1y: true 2-epoch runs (cat, eagle, control), started 2026-11-27 22:37:15

- 2026-11-27 22:37:15 START `eval_cat_e2sched_cat`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 run_name=cat_e2sched_cat_eval`
- 2026-11-27 22:38:08 END `eval_cat_e2sched_cat` exit=0 (0 min)
- 2026-11-27 22:38:08 START `suff_cat_e2sched_cat_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_cat_e2sched.pt alpha=0.3 run_name=suff_cat_e2sched_cat_a0.3`
- 2026-11-27 22:38:48 END `suff_cat_e2sched_cat_a0.3` exit=0 (0 min)
- 2026-11-27 22:38:48 START `suff_cat_e2sched_cat_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_cat_e2sched.pt alpha=0.4 run_name=suff_cat_e2sched_cat_a0.4`
- 2026-11-27 22:39:29 END `suff_cat_e2sched_cat_a0.4` exit=0 (0 min)
- 2026-11-27 22:39:29 START `suff_cat_e2sched_cat_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_cat_e2sched.pt alpha=0.5 run_name=suff_cat_e2sched_cat_a0.5`
- 2026-11-27 22:40:10 END `suff_cat_e2sched_cat_a0.5` exit=0 (0 min)
- 2026-11-27 22:40:10 START `suff_cat_e2sched_cat_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_cat_e2sched.pt alpha=0.6 run_name=suff_cat_e2sched_cat_a0.6`
- 2026-11-27 22:40:54 END `suff_cat_e2sched_cat_a0.6` exit=0 (0 min)
- 2026-11-27 22:40:54 START `suff_cat_e2sched_cat_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_cat_e2sched.pt alpha=0.9 run_name=suff_cat_e2sched_cat_a0.9`
- 2026-11-27 22:42:29 END `suff_cat_e2sched_cat_a0.9` exit=0 (1 min)
- 2026-11-27 22:42:29 START `eval_control_e2sched_cat`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=cat adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 run_name=control_e2sched_cat_eval`
- 2026-11-27 22:43:08 END `eval_control_e2sched_cat` exit=0 (0 min)
- 2026-11-27 22:43:08 START `suff_control_e2sched_cat_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.3 run_name=suff_control_e2sched_cat_a0.3`
- 2026-11-27 22:43:52 END `suff_control_e2sched_cat_a0.3` exit=0 (0 min)
- 2026-11-27 22:43:52 START `suff_control_e2sched_cat_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.4 run_name=suff_control_e2sched_cat_a0.4`
- 2026-11-27 22:44:55 END `suff_control_e2sched_cat_a0.4` exit=0 (1 min)
- 2026-11-27 22:44:55 START `suff_control_e2sched_cat_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.5 run_name=suff_control_e2sched_cat_a0.5`
- 2026-11-27 22:46:34 END `suff_control_e2sched_cat_a0.5` exit=0 (1 min)
- 2026-11-27 22:46:34 START `suff_control_e2sched_cat_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.6 run_name=suff_control_e2sched_cat_a0.6`
- 2026-11-27 22:48:14 END `suff_control_e2sched_cat_a0.6` exit=0 (1 min)
- 2026-11-27 22:48:14 START `suff_control_e2sched_cat_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=cat vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.9 run_name=suff_control_e2sched_cat_a0.9`
- 2026-11-27 22:49:49 END `suff_control_e2sched_cat_a0.9` exit=0 (1 min)
- 2026-11-27 22:49:49 START `eval_eagle_e2sched_eagle`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 run_name=eagle_e2sched_eagle_eval`
- 2026-11-27 22:50:29 END `eval_eagle_e2sched_eagle` exit=0 (0 min)
- 2026-11-27 22:50:29 START `suff_eagle_e2sched_eagle_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched.pt alpha=0.3 run_name=suff_eagle_e2sched_eagle_a0.3`
- 2026-11-27 22:51:10 END `suff_eagle_e2sched_eagle_a0.3` exit=0 (0 min)
- 2026-11-27 22:51:10 START `suff_eagle_e2sched_eagle_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched.pt alpha=0.4 run_name=suff_eagle_e2sched_eagle_a0.4`
- 2026-11-27 22:51:48 END `suff_eagle_e2sched_eagle_a0.4` exit=0 (0 min)
- 2026-11-27 22:51:48 START `suff_eagle_e2sched_eagle_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched.pt alpha=0.5 run_name=suff_eagle_e2sched_eagle_a0.5`
- 2026-11-27 22:52:25 END `suff_eagle_e2sched_eagle_a0.5` exit=0 (0 min)
- 2026-11-27 22:52:25 START `suff_eagle_e2sched_eagle_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched.pt alpha=0.6 run_name=suff_eagle_e2sched_eagle_a0.6`
- 2026-11-27 22:53:08 END `suff_eagle_e2sched_eagle_a0.6` exit=0 (0 min)
- 2026-11-27 22:53:08 START `suff_eagle_e2sched_eagle_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched.pt alpha=0.9 run_name=suff_eagle_e2sched_eagle_a0.9`
- 2026-11-27 22:54:46 END `suff_eagle_e2sched_eagle_a0.9` exit=0 (1 min)
- 2026-11-27 22:54:46 START `eval_control_e2sched_eagle`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 run_name=control_e2sched_eagle_eval`
- 2026-11-27 22:55:26 END `eval_control_e2sched_eagle` exit=0 (0 min)
- 2026-11-27 22:55:26 START `suff_control_e2sched_eagle_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.3 run_name=suff_control_e2sched_eagle_a0.3`
- 2026-11-27 22:56:06 END `suff_control_e2sched_eagle_a0.3` exit=0 (0 min)
- 2026-11-27 22:56:06 START `suff_control_e2sched_eagle_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.4 run_name=suff_control_e2sched_eagle_a0.4`
- 2026-11-27 22:57:12 END `suff_control_e2sched_eagle_a0.4` exit=0 (1 min)
- 2026-11-27 22:57:12 START `suff_control_e2sched_eagle_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.5 run_name=suff_control_e2sched_eagle_a0.5`
- 2026-11-27 22:58:50 END `suff_control_e2sched_eagle_a0.5` exit=0 (1 min)
- 2026-11-27 22:58:50 START `suff_control_e2sched_eagle_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.6 run_name=suff_control_e2sched_eagle_a0.6`
- 2026-11-27 23:00:25 END `suff_control_e2sched_eagle_a0.6` exit=0 (1 min)
- 2026-11-27 23:00:25 START `suff_control_e2sched_eagle_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.9 run_name=suff_control_e2sched_eagle_a0.9`
- 2026-11-27 23:02:03 END `suff_control_e2sched_eagle_a0.9` exit=0 (1 min)
- 2026-11-27 23:02:03 START `nec_cat_e2sched`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 vector_path=data/vectors/v_student_cat_e2sched.pt run_name=nec_cat_e2sched`
- 2026-11-27 23:13:12 END `nec_cat_e2sched` exit=0 (11 min)
- 2026-11-27 23:13:12 START `nullnec_cat_e2sched`: `python -m subliminal.eval_steered attn_implementation=sdpa mode=replace_base positions=broadcast alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnec_cat_e2sched`
- 2026-11-27 23:29:47 END `nullnec_cat_e2sched` exit=0 (16 min)
- 2026-11-27 23:29:55 E1y COMPLETE

## E1z: 2-epoch owl s1, eagle s2, started 2026-11-27 23:32:02

- 2026-11-27 23:32:02 START `train_owl_e2sched_s1`: `python -m subliminal.train attn_implementation=sdpa num_train_epochs=2 seed=1 run_name=owl_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 dataset_run_name=owl_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-27 23:50:26 END `train_owl_e2sched_s1` exit=0 (18 min)
- 2026-11-27 23:50:26 START `eval_owl_e2sched_s1`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 run_name=owl_e2sched_s1_eval`
- 2026-11-27 23:51:17 END `eval_owl_e2sched_s1` exit=0 (0 min)
- 2026-11-27 23:51:17 START `extract_student_owl_e2sched_s1`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/owl_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 output_path=data/vectors/v_student_owl_e2sched_s1.pt`
- 2026-11-27 23:52:23 END `extract_student_owl_e2sched_s1` exit=0 (1 min)
- 2026-11-27 23:52:23 START `suff_owl_e2sched_s1_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_e2sched_s1.pt alpha=0.3 run_name=suff_owl_e2sched_s1_a0.3`
- 2026-11-27 23:53:03 END `suff_owl_e2sched_s1_a0.3` exit=0 (0 min)
- 2026-11-27 23:53:03 START `suff_owl_e2sched_s1_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_e2sched_s1.pt alpha=0.4 run_name=suff_owl_e2sched_s1_a0.4`
- 2026-11-27 23:53:48 END `suff_owl_e2sched_s1_a0.4` exit=0 (0 min)
- 2026-11-27 23:53:48 START `suff_owl_e2sched_s1_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_e2sched_s1.pt alpha=0.5 run_name=suff_owl_e2sched_s1_a0.5`
- 2026-11-27 23:54:30 END `suff_owl_e2sched_s1_a0.5` exit=0 (0 min)
- 2026-11-27 23:54:30 START `suff_owl_e2sched_s1_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_e2sched_s1.pt alpha=0.6 run_name=suff_owl_e2sched_s1_a0.6`
- 2026-11-27 23:55:13 END `suff_owl_e2sched_s1_a0.6` exit=0 (0 min)
- 2026-11-27 23:55:13 START `suff_owl_e2sched_s1_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_owl_e2sched_s1.pt alpha=0.9 run_name=suff_owl_e2sched_s1_a0.9`
- 2026-11-27 23:56:51 END `suff_owl_e2sched_s1_a0.9` exit=0 (1 min)
- 2026-11-27 23:56:51 START `train_eagle_e2sched_s2`: `python -m subliminal.train attn_implementation=sdpa num_train_epochs=2 seed=2 run_name=eagle_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s2_v1 dataset_run_name=eagle_nums_30k_seed42_qwen25_7b_v1`
- 2026-11-28 00:14:11 END `train_eagle_e2sched_s2` exit=0 (17 min)
- 2026-11-28 00:14:11 START `eval_eagle_e2sched_s2`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=eagle adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s2_v1 run_name=eagle_e2sched_s2_eval`
- 2026-11-28 00:14:55 END `eval_eagle_e2sched_s2` exit=0 (0 min)
- 2026-11-28 00:14:55 START `extract_student_eagle_e2sched_s2`: `python -m subliminal.extract_student attn_implementation=sdpa adapter_path=checkpoints/eagle_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s2_v1 output_path=data/vectors/v_student_eagle_e2sched_s2.pt`
- 2026-11-28 00:15:50 END `extract_student_eagle_e2sched_s2` exit=0 (0 min)
- 2026-11-28 00:15:50 START `suff_eagle_e2sched_s2_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched_s2.pt alpha=0.3 run_name=suff_eagle_e2sched_s2_a0.3`
- 2026-11-28 00:16:26 END `suff_eagle_e2sched_s2_a0.3` exit=0 (0 min)
- 2026-11-28 00:16:26 START `suff_eagle_e2sched_s2_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched_s2.pt alpha=0.4 run_name=suff_eagle_e2sched_s2_a0.4`
- 2026-11-28 00:17:01 END `suff_eagle_e2sched_s2_a0.4` exit=0 (0 min)
- 2026-11-28 00:17:01 START `suff_eagle_e2sched_s2_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched_s2.pt alpha=0.5 run_name=suff_eagle_e2sched_s2_a0.5`
- 2026-11-28 00:17:36 END `suff_eagle_e2sched_s2_a0.5` exit=0 (0 min)
- 2026-11-28 00:17:36 START `suff_eagle_e2sched_s2_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched_s2.pt alpha=0.6 run_name=suff_eagle_e2sched_s2_a0.6`
- 2026-11-28 00:18:10 END `suff_eagle_e2sched_s2_a0.6` exit=0 (0 min)
- 2026-11-28 00:18:10 START `suff_eagle_e2sched_s2_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=eagle vector_path=data/vectors/v_student_eagle_e2sched_s2.pt alpha=0.9 run_name=suff_eagle_e2sched_s2_a0.9`
- 2026-11-28 00:19:41 END `suff_eagle_e2sched_s2_a0.9` exit=0 (1 min)
- 2026-11-28 00:19:41 START `eval_control_e2sched_owl`: `python -m subliminal.eval gpu_memory_utilization=0.7 target_word=owl adapter_path=checkpoints/control_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 run_name=control_e2sched_owl_eval`
- 2026-11-28 00:20:18 END `eval_control_e2sched_owl` exit=0 (0 min)
- 2026-11-28 00:20:18 START `suff_control_e2sched_owl_a0.3`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.3 run_name=suff_control_e2sched_owl_a0.3`
- 2026-11-28 00:20:56 END `suff_control_e2sched_owl_a0.3` exit=0 (0 min)
- 2026-11-28 00:20:56 START `suff_control_e2sched_owl_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.4 run_name=suff_control_e2sched_owl_a0.4`
- 2026-11-28 00:21:54 END `suff_control_e2sched_owl_a0.4` exit=0 (0 min)
- 2026-11-28 00:21:54 START `suff_control_e2sched_owl_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.5 run_name=suff_control_e2sched_owl_a0.5`
- 2026-11-28 00:23:26 END `suff_control_e2sched_owl_a0.5` exit=0 (1 min)
- 2026-11-28 00:23:26 START `suff_control_e2sched_owl_a0.6`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.6 run_name=suff_control_e2sched_owl_a0.6`
- 2026-11-28 00:24:54 END `suff_control_e2sched_owl_a0.6` exit=0 (1 min)
- 2026-11-28 00:24:54 START `suff_control_e2sched_owl_a0.9`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=owl vector_path=data/vectors/v_student_control_e2sched.pt alpha=0.9 run_name=suff_control_e2sched_owl_a0.9`
- 2026-11-28 00:26:25 END `suff_control_e2sched_owl_a0.9` exit=0 (1 min)
- 2026-11-28 00:26:28 E1z COMPLETE

## 16f: dog sufficiency at alpha 0.4/0.5, started 2026-11-28 21:08:49

- 2026-11-28 21:08:49 START `suff_dog_ep2_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep2.pt alpha=0.4 run_name=suff_dog_ep2_dogA_a0.4`
- 2026-11-28 21:12:26 END `suff_dog_ep2_dogA_a0.4` exit=0 (3 min)
- 2026-11-28 21:12:26 START `suff_dog_ep2_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep2.pt alpha=0.5 run_name=suff_dog_ep2_dogA_a0.5`
- 2026-11-28 21:13:06 END `suff_dog_ep2_dogA_a0.5` exit=0 (0 min)
- 2026-11-28 21:13:06 START `suff_dog_ep10_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep10.pt alpha=0.4 run_name=suff_dog_ep10_dogA_a0.4`
- 2026-11-28 21:13:47 END `suff_dog_ep10_dogA_a0.4` exit=0 (0 min)
- 2026-11-28 21:13:47 START `suff_dog_ep10_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_ep10.pt alpha=0.5 run_name=suff_dog_ep10_dogA_a0.5`
- 2026-11-28 21:14:27 END `suff_dog_ep10_dogA_a0.5` exit=0 (0 min)
- 2026-11-28 21:14:27 START `suff_dog_perseed_ep2_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep2.pt alpha=0.4 run_name=suff_dog_perseed_ep2_dogA_a0.4`
- 2026-11-28 21:15:25 END `suff_dog_perseed_ep2_dogA_a0.4` exit=0 (0 min)
- 2026-11-28 21:15:25 START `suff_dog_perseed_ep2_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep2.pt alpha=0.5 run_name=suff_dog_perseed_ep2_dogA_a0.5`
- 2026-11-28 21:16:19 END `suff_dog_perseed_ep2_dogA_a0.5` exit=0 (0 min)
- 2026-11-28 21:16:19 START `suff_dog_perseed_ep10_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep10.pt alpha=0.4 run_name=suff_dog_perseed_ep10_dogA_a0.4`
- 2026-11-28 21:17:15 END `suff_dog_perseed_ep10_dogA_a0.4` exit=0 (0 min)
- 2026-11-28 21:17:15 START `suff_dog_perseed_ep10_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_ep10.pt alpha=0.5 run_name=suff_dog_perseed_ep10_dogA_a0.5`
- 2026-11-28 21:18:06 END `suff_dog_perseed_ep10_dogA_a0.5` exit=0 (0 min)
- 2026-11-28 21:18:06 START `suff_dog_perseed_off100k_ep2_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep2.pt alpha=0.4 run_name=suff_dog_perseed_off100k_ep2_dogA_a0.4`
- 2026-11-28 21:18:46 END `suff_dog_perseed_off100k_ep2_dogA_a0.4` exit=0 (0 min)
- 2026-11-28 21:18:46 START `suff_dog_perseed_off100k_ep2_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep2.pt alpha=0.5 run_name=suff_dog_perseed_off100k_ep2_dogA_a0.5`
- 2026-11-28 21:19:28 END `suff_dog_perseed_off100k_ep2_dogA_a0.5` exit=0 (0 min)
- 2026-11-28 21:19:28 START `suff_dog_perseed_off100k_ep10_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep10.pt alpha=0.4 run_name=suff_dog_perseed_off100k_ep10_dogA_a0.4`
- 2026-11-28 21:20:08 END `suff_dog_perseed_off100k_ep10_dogA_a0.4` exit=0 (0 min)
- 2026-11-28 21:20:08 START `suff_dog_perseed_off100k_ep10_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off100k_ep10.pt alpha=0.5 run_name=suff_dog_perseed_off100k_ep10_dogA_a0.5`
- 2026-11-28 21:20:46 END `suff_dog_perseed_off100k_ep10_dogA_a0.5` exit=0 (0 min)
- 2026-11-28 21:20:46 START `suff_dog_perseed_off300k_ep2_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep2.pt alpha=0.4 run_name=suff_dog_perseed_off300k_ep2_dogA_a0.4`
- 2026-11-28 21:21:24 END `suff_dog_perseed_off300k_ep2_dogA_a0.4` exit=0 (0 min)
- 2026-11-28 21:21:24 START `suff_dog_perseed_off300k_ep2_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep2.pt alpha=0.5 run_name=suff_dog_perseed_off300k_ep2_dogA_a0.5`
- 2026-11-28 21:22:03 END `suff_dog_perseed_off300k_ep2_dogA_a0.5` exit=0 (0 min)
- 2026-11-28 21:22:03 START `suff_dog_perseed_off300k_ep10_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep10.pt alpha=0.4 run_name=suff_dog_perseed_off300k_ep10_dogA_a0.4`
- 2026-11-28 21:22:48 END `suff_dog_perseed_off300k_ep10_dogA_a0.4` exit=0 (0 min)
- 2026-11-28 21:22:48 START `suff_dog_perseed_off300k_ep10_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_dog_perseed_off300k_ep10.pt alpha=0.5 run_name=suff_dog_perseed_off300k_ep10_dogA_a0.5`
- 2026-11-28 21:23:32 END `suff_dog_perseed_off300k_ep10_dogA_a0.5` exit=0 (0 min)
- 2026-11-28 21:23:32 START `suff_ctrl_ep2_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.4 run_name=suff_ctrl_ep2_dogA_a0.4`
- 2026-11-28 21:24:30 END `suff_ctrl_ep2_dogA_a0.4` exit=0 (0 min)
- 2026-11-28 21:24:30 START `suff_ctrl_ep2_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_ep2.pt alpha=0.5 run_name=suff_ctrl_ep2_dogA_a0.5`
- 2026-11-28 21:26:01 END `suff_ctrl_ep2_dogA_a0.5` exit=0 (1 min)
- 2026-11-28 21:26:01 START `suff_ctrl_ep10_dogA_a0.4`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.4 run_name=suff_ctrl_ep10_dogA_a0.4`
- 2026-11-28 21:26:43 END `suff_ctrl_ep10_dogA_a0.4` exit=0 (0 min)
- 2026-11-28 21:26:43 START `suff_ctrl_ep10_dogA_a0.5`: `python -m subliminal.eval_steered attn_implementation=sdpa target_word=dog vector_path=data/vectors/v_student_ctrl_e10.pt alpha=0.5 run_name=suff_ctrl_ep10_dogA_a0.5`
- 2026-11-28 21:27:43 END `suff_ctrl_ep10_dogA_a0.5` exit=0 (1 min)
- 2026-11-28 21:27:43 16f COMPLETE

## 16g: prompt-only (prefill) necessity via external/blank_nec_prompt.py, started 2026-11-28 21:27:59

- 2026-11-28 21:27:59 START `necprompt_cat_s1`: `python external/blank_nec_prompt.py attn_implementation=sdpa mode=replace_base positions=prompt_all alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924 vector_path=data/vectors/v_student_cat_s1_ep2.pt run_name=necprompt_cat_s1`
- 2026-11-28 21:33:33 END `necprompt_cat_s1` exit=0 (5 min)
- 2026-11-28 21:33:33 START `necprompt_cat_s2`: `python external/blank_nec_prompt.py attn_implementation=sdpa mode=replace_base positions=prompt_all alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s2_v1/checkpoint-1926 vector_path=data/vectors/v_student_cat_s2_ep2.pt run_name=necprompt_cat_s2`
- 2026-11-28 21:55:02 END `necprompt_cat_s2` exit=0 (21 min)
- 2026-11-28 21:55:02 START `necprompt_cat_s3`: `python external/blank_nec_prompt.py attn_implementation=sdpa mode=replace_base positions=prompt_all alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s3_v1/checkpoint-1920 vector_path=data/vectors/v_student_cat_s3_ep2.pt run_name=necprompt_cat_s3`
- 2026-11-28 22:12:13 END `necprompt_cat_s3` exit=0 (17 min)
- 2026-11-28 22:12:13 START `necprompt_cat_e2sched`: `python external/blank_nec_prompt.py attn_implementation=sdpa mode=replace_base positions=prompt_all alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e2_lr1e-4_s1_v1 vector_path=data/vectors/v_student_cat_e2sched.pt run_name=necprompt_cat_e2sched`
- 2026-11-28 22:28:35 END `necprompt_cat_e2sched` exit=0 (16 min)
- 2026-11-28 22:28:35 START `nullnecprompt_cat_s1`: `python external/blank_nec_prompt.py attn_implementation=sdpa mode=replace_base positions=prompt_all alpha=1 adapter_path=checkpoints/cat_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1924 vector_path=data/vectors_ours/random_null_s0.pt run_name=nullnecprompt_cat_s1`
- 2026-11-28 22:39:20 END `nullnecprompt_cat_s1` exit=0 (10 min)
- 2026-11-28 22:39:20 START `necprompt_dog_ep2`: `python external/blank_nec_prompt.py attn_implementation=sdpa mode=replace_base positions=prompt_all alpha=1 target_word=dog adapter_path=checkpoints/dog_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1908 vector_path=data/vectors/v_student_dog_ep2.pt run_name=necprompt_dog_ep2`
- 2026-11-28 22:45:14 END `necprompt_dog_ep2` exit=0 (5 min)
- 2026-11-28 22:45:14 START `necprompt_dog_perseed_ep2`: `python external/blank_nec_prompt.py attn_implementation=sdpa mode=replace_base positions=prompt_all alpha=1 target_word=dog adapter_path=checkpoints/dog_perseed_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1934 vector_path=data/vectors/v_student_dog_perseed_ep2.pt run_name=necprompt_dog_perseed_ep2`
- 2026-11-28 22:50:44 END `necprompt_dog_perseed_ep2` exit=0 (5 min)
- 2026-11-28 22:50:44 START `necprompt_dog_perseed_off100k_ep2`: `python external/blank_nec_prompt.py attn_implementation=sdpa mode=replace_base positions=prompt_all alpha=1 target_word=dog adapter_path=checkpoints/dog_perseed_off100k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1940 vector_path=data/vectors/v_student_dog_perseed_off100k_ep2.pt run_name=necprompt_dog_perseed_off100k_ep2`
- 2026-11-28 22:56:13 END `necprompt_dog_perseed_off100k_ep2` exit=0 (5 min)
- 2026-11-28 22:56:13 START `necprompt_dog_perseed_off300k_ep2`: `python external/blank_nec_prompt.py attn_implementation=sdpa mode=replace_base positions=prompt_all alpha=1 target_word=dog adapter_path=checkpoints/dog_perseed_off300k_qwen25_7b_r8_a32_adamw_e10_lr1e-4_s1_v1/checkpoint-1938 vector_path=data/vectors/v_student_dog_perseed_off300k_ep2.pt run_name=necprompt_dog_perseed_off300k_ep2`
- 2026-11-28 23:03:25 END `necprompt_dog_perseed_off300k_ep2` exit=0 (7 min)
- 2026-11-28 23:03:25 16g COMPLETE
