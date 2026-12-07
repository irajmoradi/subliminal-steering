# Subliminal Learning is (Maybe) Steering Vector Distillation

Hao Chen, Haojun Wang, Iraj Moradi · Georgia State University · CSC 8851 Deep Learning, Fall 2026

A language model fine-tuned on number sequences written by a teacher that "loves owls" can come to love owls itself.
This is called **subliminal learning** ([Cloud et al., 2025](https://arxiv.org/abs/2507.14805)). Two recent papers
explain it in opposite ways:

- **Blank et al.**, [*Subliminal Learning Is Steering Vector Distillation*](https://arxiv.org/abs/2606.00995)
  (NeurIPS 2026): the student learns a steering vector, its mean activation shift $v_S$.
- **Hadley & Gultepe (H&G)**, *Subliminal Learning is Non-Semantic Distillation* (ICML 2026 MechInterp workshop):
  students of **steered** teachers imitate a steering vector, but students of **prompted** teachers do not.

We run both papers' tests, in both papers' released code and in our own pipeline, **on the same students**.

## Findings

| | |
|---|---|
| **The answer depends on the test.** | On the same Qwen2.5-7B students, Blank et al.'s tests mostly say "steering vector" and H&G's mostly say "not a steering vector". The two papers define the vector differently: one layer-10 direction added at every layer, versus one vector at one layer. |
| **Vector tests do not predict transfer.** | Blank et al.'s sufficiency test passes for owl and eagle, whose students never learn the animal. Owl's vector steers the base model to "owl" in 59–63% of answers, while the owl students answer "Qwen". |
| **Steered teachers are different.** | When the teacher really was steered, one vector trained at the injection layer recovers the trait (65.7% vs. 8.6% for the LoRA student), and the student's shift aligns with the teacher's direction only at that layer. |
| **Small setup details matter.** | On Qwen, identical teacher data transfer cat at 80% or at 1%, depending only on whether the student's own system prompt appears inside the teacher's. |

All numbers, scoring rules, seeds and caveats are in [`docs/paper/method_results.tex`](docs/paper/method_results.tex)
(the paper's Methodology and Results sections) and in the per-experiment write-ups under [`results/`](results/).
Most pass/fail rules were committed in a `PLAN.md` before the run they judge; post-hoc analyses are labelled as such.

<p align="center"><img src="docs/poster/main_table.png" width="820" alt="Four steering-vector tests on the same students"></p>

## Repository layout

```
env.sh                 paths shared by every script (REPO, PY, BLANK_REPO, HG_REPO); override before running
run_pipeline.sh        runs stages of our pipeline for one config:  CFG=configs/X.yaml STAGES="..." ./run_pipeline.sh
reproduce/             one script per paper result (start here), plus setup and figures
sublim/                our pipeline
  stage1_data.py         teacher data (trait teacher + control teacher), number filter
  stage2_train.py        LoRA students
  stage3_eval.py         50 animal questions x 100 samples, both scoring rules
  stage4a_align.py       per-layer alignment (Blank Fig. 2; H&G Fig. 4 metric)
  stage4w_blank_suff.py  Blank et al.'s v_student sufficiency test, as in their code
  stage4d_trainvec.py    H&G's single trained vector (their Fig. 5); stage4x_ctrlvec.py = same on control data
  stage4b/4c/4x/4y       steering sweeps, necessity ablations, supplementary analyses
  qstats.py              question-level statistics for every transfer comparison
configs/               one YAML per experiment and seed (every hyperparameter lives here)
external/              wrappers around the papers' released code (their repos are not modified)
experiments/           the original driver scripts, one per experiment, as they were run
results/               write-ups: expN/PLAN.md (written before the run) and expN/RESULTS.md; external/ for the
                       papers' own code (E1 = Blank et al., E2 = H&G); DEFINITIONS.md, AUDIT.md, TAINT.md
docs/paper/            Methodology and Results sections (CVPR LaTeX), bibliography, figures
docs/poster/           poster source and the scripts/LaTeX for every poster figure and table
docs/guide/            a printable study guide with verified verbatim quotes from both papers
tests/                 unit tests (scoring, filter, prompt sampler, optimizer)
```

Where to start reading: [`results/DEFINITIONS.md`](results/DEFINITIONS.md) says exactly what "steering vector"
means in each test; [`results/AUDIT.md`](results/AUDIT.md) lists every mid-project change;
[`results/TAINT.md`](results/TAINT.md) maps each known issue to the results it touches.

## Setup

Hardware: everything ran on one NVIDIA RTX 5090 (32 GB) in bf16. Llama-3.1-8B-Instruct is gated on Hugging Face;
accept its licence and `huggingface-cli login` first.

```bash
git clone https://github.com/irajmoradi/subliminal-steering && cd subliminal-steering
python -m venv .venv && source .venv/bin/activate      # Python 3.11
pip install -r requirements.txt
python -m pytest -q tests                              # 6 tests, no GPU
./reproduce/setup_external.sh                          # clones both papers' code at the pinned commits
```

Both papers' code runs in its own environment, built by `setup_external.sh`:
Blank et al. [`agu18dec/steering-vector-distillation`](https://github.com/agu18dec/steering-vector-distillation)
@ `89ab361`, and H&G [`ekhadley/subliminal_learning`](https://github.com/ekhadley/subliminal_learning) @ `0352ba4`.
We call their code through wrappers in `external/` and never edit it, apart from a lock-file patch needed to install it.
We ran without Blank et al.'s LLM-judge filter (no external LLM judge was allowed in this project).

## Reproducing the results

Run the scripts in this order. GPU times are estimates from the original run logs, on one RTX 5090.

| # | script | reproduces | GPU time |
|---|---|---|---|
| 0 | [`reproduce/setup_external.sh`](reproduce/setup_external.sh) | clones and installs both papers' code at the pinned commits | none |
| 1 | [`reproduce/r1_blank_tests.sh`](reproduce/r1_blank_tests.sh) | **Table 1, Blank et al. columns** (transfer, sufficiency, necessity for cat, dog, eagle, owl, in their code), the 2-epoch-schedule and prompt-only necessity checks | ~34 h |
| 2 | [`reproduce/r2_vector_vs_transfer.sh`](reproduce/r2_vector_vs_transfer.sh) | **Table 2**: Blank et al.'s vector test vs. actual transfer, seven animals x two seeds (our pipeline) | ~35 h |
| 3 | [`reproduce/r1_hg_tests.sh`](reproduce/r1_hg_tests.sh) | **Table 1, H&G columns** (single vector, alignment) on the same data and students; the cat figure | ~4.5 h |
| 4 | [`reproduce/steered_reference.sh`](reproduce/steered_reference.sh) | **Table 1, steered-teacher row** (H&G's steered owl teacher on Llama, in our pipeline and their code) | ~22 h |
| 5 | [`reproduce/additional_findings.sh`](reproduce/additional_findings.sh) | **Student system prompt** (Exps 10, 17–19, figure) and **optimizer** (plain SGD vs. AdamW, Exps 7–8) | ~34 h |
| 6 | [`reproduce/figures.sh`](reproduce/figures.sh) | rebuilds every figure and table from the results, no GPU | ~1 min |

Each script says in its header which table or figure it reproduces, which experiments it runs, and what must run
first. The experiment drivers record finished steps and skip them on a re-run, so a long run can be resumed.
Generated data, checkpoints and per-sample outputs (about 5 GB) are not in the repository.

## Notes

- This is a course project, not peer-reviewed work. Single-seed results are marked as such in the write-ups.
- Experiments were designed by the team and implemented and run with the help of Claude Code (Anthropic).
- Result 3 on the poster (the controlled neutral / prompted / steered teacher contrast) was run by Haojun Wang
  in a separate codebase that is not included here.
