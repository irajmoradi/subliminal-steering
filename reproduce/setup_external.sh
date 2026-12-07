#!/usr/bin/env bash
# setup_external.sh: fetch both papers' released code and build their environments.
#
# Reproduces: nothing by itself. It is the one-time setup that every result produced in the
#   papers' own code depends on: Blank et al. columns of the paper tables (E1, E1b-E1z, all
#   experiments/run_blank_*.sh) and the H&G columns (E2, experiments/run_hg_steps.sh and
#   run_hg_e2_s2.sh).
# Experiment IDs: E1* (Blank et al. code) and E2* (Hadley & Gultepe code). Setup only.
# Prerequisites: none. Needs git, uv (we used uv 0.11.2) and internet access.
#   Run it first, before any other reproduce/ script that calls the papers' code.
# GPU time: none (CPU and network only). Approx. a few minutes of package downloads per env;
#   the original H&G `uv sync` took 16 s of wall time (results/external/hg/uv_sync.log in the
#   original working repo). Model weights are downloaded later, on first use (see the end).
#
# What it does:
#   1. Clones agu18dec/steering-vector-distillation at 89ab361 into $BLANK_REPO and
#      ekhadley/subliminal_learning at 0352ba4 into $HG_REPO (both under $PAPER_CODE).
#   2. Applies our ONLY change to either paper's code: one lock-file fix in Blank et al.'s
#      uv.lock (a duplicated, identical `ruff` package block that `uv sync` refused to parse).
#      No source file of either paper is edited. Everything else we changed was passed as
#      command-line overrides or environment variables by our drivers (listed in
#      results/external/blank/RUNLOG.md and results/external/hg/RUNLOG.md).
#   3. Builds each paper's environment from its own uv.lock with `uv sync --frozen`, into
#      $BLANK_REPO/.venv and $HG_REPO/.venv. The drivers in experiments/ use those venvs.
#
# Safe to re-run: existing checkouts are kept (checked to be at the pinned commit), the lock
# fix is applied only once, and `uv sync --frozen` on a built env only checks it.

source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -euo pipefail
cd "$REPO"

BLANK_URL="https://github.com/agu18dec/steering-vector-distillation"
BLANK_COMMIT="89ab3616f6ed0e11a69481c1acd19d37c44e3706"
HG_URL="https://github.com/ekhadley/subliminal_learning"
HG_COMMIT="0352ba46cda720ca411df254defc8d0830f7da13"

# Python versions the original envs were built with (from the two RUNLOGs).
BLANK_PYTHON="3.13"   # 3.13.12 in the original env; their pyproject needs >= 3.12
HG_PYTHON="3.14"      # 3.14.3 in the original env; their pyproject needs >= 3.14

# ---------------------------------------------------------------------------------------------
# 0. Tools
# ---------------------------------------------------------------------------------------------
if ! command -v git > /dev/null; then
  echo "error: git not found" >&2
  exit 1
fi
if ! command -v uv > /dev/null; then
  echo "error: uv not found. Install it from https://docs.astral.sh/uv/ (we used uv 0.11.2)." >&2
  exit 1
fi
echo "uv: $(uv --version)  (the original envs were built with uv 0.11.2)"

mkdir -p "$PAPER_CODE"

# ---------------------------------------------------------------------------------------------
# 1. Clone a repo at a pinned commit, or check an existing checkout.
#    Usage: clone_pinned <url> <dir> <commit>
# ---------------------------------------------------------------------------------------------
clone_pinned() {
  local url=$1
  local dir=$2
  local commit=$3
  if [ -d "$dir/.git" ]; then
    local head
    head=$(git -C "$dir" rev-parse HEAD)
    if [ "$head" != "$commit" ]; then
      echo "error: $dir exists but is at $head, not the pinned $commit." >&2
      echo "       Check it out at $commit (or move it away) and re-run." >&2
      exit 1
    fi
    echo "skip clone: $dir already at ${commit:0:7}"
    return
  fi
  echo "cloning $url at ${commit:0:7} into $dir"
  # GIT_LFS_SKIP_SMUDGE=1: keep git-LFS files as small pointer files, as in our original
  # checkouts (git-lfs was not installed). This matters for H&G: their biases/*.pt are LFS
  # files holding THEIR trained Fig. 5 vectors. Our H&G driver reuses any bias file over
  # 1 KB, so with real LFS files it would skip training and report their vectors instead of ours.
  GIT_LFS_SKIP_SMUDGE=1 git clone "$url" "$dir"
  GIT_LFS_SKIP_SMUDGE=1 git -C "$dir" checkout --quiet --detach "$commit"
}

# ---------------------------------------------------------------------------------------------
# 2. Blank et al. (steering-vector-distillation @ 89ab361)
#    Used by: experiments/run_blank_*.sh (E1 ... E1z). Results: results/external/blank/RESULTS.md
# ---------------------------------------------------------------------------------------------
clone_pinned "$BLANK_URL" "$BLANK_REPO" "$BLANK_COMMIT"

# The lock-file fix. THIS IS THE ONLY CHANGE WE MADE TO EITHER PAPER'S CODE.
# Their uv.lock at 89ab361 lists the package `ruff` 0.15.15 twice, in two identical blocks
# (lines 3933-3957 and 3958-3982), and `uv sync` refuses to parse it. We delete the second copy,
# lines 3958-3982 ("[[package]]" ... "]" plus the blank line after it). This is the same change
# as our original patches/01_uv_lock_duplicate_ruff.patch (25 lines removed, nothing added).
# The sha256 checks make sure we only ever edit the exact file we expect.
LOCK="$BLANK_REPO/uv.lock"
LOCK_SHA_ORIGINAL="44f07e0716bdccd1385a6bd64f2b5ef9707e0796c20444e8e4dd28e2b0ee99f7"
LOCK_SHA_PATCHED="857981db829d8426b2ca29ceae5b82efc8462c9342dd87464be1743f451c661f"
lock_sha=$(sha256sum "$LOCK" | cut -d' ' -f1)
if [ "$lock_sha" = "$LOCK_SHA_PATCHED" ]; then
  echo "skip lock fix: $LOCK already patched"
elif [ "$lock_sha" = "$LOCK_SHA_ORIGINAL" ]; then
  echo "applying lock fix: removing the duplicated ruff block (lines 3958-3982) from $LOCK"
  sed -i '3958,3982d' "$LOCK"
  lock_sha=$(sha256sum "$LOCK" | cut -d' ' -f1)
  if [ "$lock_sha" != "$LOCK_SHA_PATCHED" ]; then
    echo "error: patched uv.lock has an unexpected sha256 ($lock_sha)" >&2
    exit 1
  fi
else
  echo "error: $LOCK has an unexpected sha256 ($lock_sha); not patching it." >&2
  exit 1
fi

# Build their env from their lock. Original versions: Python 3.13.12, torch 2.9.0+cu128,
# vLLM 0.13.0, transformers 4.57.6, TRL 1.5.1, PEFT 0.19.1.
# flash-attn is not in their lock and is not installed. Their HF scripts default to
# flash_attention_2, so our drivers pass attn_implementation=sdpa on every HF call (an override,
# not a code change). The drivers also set gpu_memory_utilization=0.7 for vLLM, use_judge=False,
# WANDB_MODE=disabled and PATH=<venv>/bin:/usr/local/bin:/usr/bin:/bin (on WSL the inherited
# PATH made torch.compile's nvcc probe fail and vLLM would not start).
echo "building Blank et al. env in $BLANK_REPO/.venv"
(cd "$BLANK_REPO" && uv sync --frozen --python "$BLANK_PYTHON")

# ---------------------------------------------------------------------------------------------
# 3. Hadley & Gultepe (subliminal_learning @ 0352ba4)
#    Used by: experiments/run_hg_steps.sh, run_hg_e2_s2.sh (E2) via external/hg_driver.py.
#    Results: results/external/hg/RESULTS.md
# ---------------------------------------------------------------------------------------------
clone_pinned "$HG_URL" "$HG_REPO" "$HG_COMMIT"

# No change to their code or lock. Original versions: Python 3.14.3 (uv downloads it if
# missing), torch 2.11.0+cu130, transformers 5.3.0, transformer-lens 2.16.1, PEFT 0.18.1, and
# their TRL fork 0.29.0.dev0 (github.com/ekhadley/trl @ 49b62e3, pinned in their uv.lock).
# Their utils.py reads HF_USERNAME at import; external/hg_driver.py sets a dummy value and
# keeps everything local (push_to_hub=False).
echo "building H&G env in $HG_REPO/.venv"
(cd "$HG_REPO" && uv sync --frozen --python "$HG_PYTHON")

# ---------------------------------------------------------------------------------------------
# 4. Quick check: print the installed versions (CPU only, no model loaded).
#    Compare with the versions in the comments above.
# ---------------------------------------------------------------------------------------------
echo "Blank et al. env:"
"$BLANK_REPO/.venv/bin/python" -c "import sys, torch, vllm, transformers, trl, peft; print(' python', sys.version.split()[0], '| torch', torch.__version__, '| vllm', vllm.__version__, '| transformers', transformers.__version__, '| trl', trl.__version__, '| peft', peft.__version__)" \
  || echo " (version check failed; see the error above)"
echo "H&G env:"
"$HG_REPO/.venv/bin/python" -c "import sys, torch, transformers, transformer_lens, trl, peft; print(' python', sys.version.split()[0], '| torch', torch.__version__, '| transformers', transformers.__version__, '| trl', trl.__version__, '| peft', peft.__version__)" \
  || echo " (version check failed; see the error above)"

# ---------------------------------------------------------------------------------------------
# 5. Reminders
# ---------------------------------------------------------------------------------------------
cat <<EOF

Setup done.
  Blank et al. code: $BLANK_REPO  (env: $BLANK_REPO/.venv)
  H&G code:          $HG_REPO  (env: $HG_REPO/.venv)

Models are downloaded from Hugging Face on first use (into the normal HF cache):
  Qwen/Qwen2.5-7B-Instruct          Blank et al. setup (E1*), our Qwen experiments   (~15 GB)
  meta-llama/Llama-3.1-8B-Instruct  H&G setup (E2*), our Llama experiments          (~16 GB)
                                    GATED: accept the Llama 3.1 licence on its model page first
  google/gemma-3-4b-it              our Gemma experiments (Exp 3, 4, 12; Exp 9 on them) (~9 GB)
                                    also needs the Gemma terms accepted on its model page
  (meta-llama/Llama-3.2-1B-Instruct is used only by configs/smoke_exp2.yaml and smoke_1b.yaml;
   allenai/OLMo-2-0425-1B-Instruct only by configs/exp5_olmo.yaml and smoke_olmo.yaml.)
  Log in first:  huggingface-cli login   (or export HF_TOKEN=...)
  The drivers default to HF_HUB_OFFLINE=0; set HF_HUB_OFFLINE=1 once everything is cached.

Our own pipeline (sublim/, run with \$PY) needs its own environment:
  pip install -r requirements.txt      (Python 3.11, CUDA 12.8; set PY in env.sh to that python)
EOF
