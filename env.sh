# Paths and settings shared by every script. Override any variable before running, e.g.
#   PY=~/venvs/sublim/bin/python ./reproduce/r2_vector_vs_transfer.sh
export REPO="${REPO:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)}"
export PY="${PY:-python}"                                              # env with requirements.txt
export PAPER_CODE="${PAPER_CODE:-$(dirname "$REPO")/paper_code}"       # where setup_external.sh clones the papers' code
export BLANK_REPO="${BLANK_REPO:-$PAPER_CODE/steering-vector-distillation}"  # Blank et al., commit 89ab361
export HG_REPO="${HG_REPO:-$PAPER_CODE/subliminal_learning}"               # Hadley & Gultepe, commit 0352ba4
export PYTORCH_CUDA_ALLOC_CONF="${PYTORCH_CUDA_ALLOC_CONF:-expandable_segments:True}"
export WANDB_MODE="${WANDB_MODE:-disabled}"
