#!/usr/bin/env bash
# Rebuild every figure and table image used in the poster, the paper sections and the study guide.
# No GPU, no model, no experiment data: every plotting script has its numbers typed in, each one cited
# in a comment to the RESULTS.md file it was copied from. Runs in about a minute on a CPU.
#
# What it rebuilds (all files are already committed; this script regenerates them in place):
#   1. results/figures/fig1..fig6 (.png, .pdf)  <- results/figures/make_figs.py
#        fig1 identity line (Exps 6, 8, 10b, 10c, 4, 12)    fig4 dog data, vLLM vs HF sampling (Exp 14, E1x)
#        fig2 v_student necessity (E1 section 4)             fig5 data swap (Exp 13, 14A/14C, E1k, E1l, E1p)
#        fig3 v_teacher (E1h, E1k)                           fig6 SGD vs AdamW (Exps 7-8) = poster "Box" figure
#   2. docs/poster/fig_three_tests.{png,pdf}     <- fig_three_tests.py   (Exp 15, E1, Exp 16)
#        = poster "Result" three-tests figure and the paper's fig_three_tests
#      docs/poster/fig_student_prompt.{png,pdf}  <- fig_student_prompt.py (Exps 17, 18)
#        = poster "R4_student_prompt" and the paper's fig_student_prompt
#   3. Standalone LaTeX images in docs/poster/ (pdflatex, then a PNG made with PyMuPDF at the original dpi):
#        main_table          Paper Table 1 / poster Result 1 (Exps 11, 14-16, E1, E1x-E1z)   PNG at 220 dpi
#        vector_vs_transfer  Paper Table 2 / poster Result 2 (Exps 6, 8, 9, 13, 14)           PNG at 220 dpi
#        method_comparison   Paper and poster method figure                                  PNG at 300 dpi
#        method_diagram      older method diagram (not used in the current poster or paper)   PNG at 170 dpi
#      The dpi values are the ones the committed PNGs were made with (PNG width / PDF width x 72).
#   4. docs/paper/figures/*.pdf: copies of three docs/poster PDFs (the paper sections in
#      docs/paper/method_results.tex are paste-ready LaTeX with no \documentclass, so nothing to compile).
#   5. docs/guide/guide.pdf (pdflatex twice). docs/guide/quotes.tex is committed; it is regenerated only
#      if the three paper PDFs are given (see section 5), because the PDFs are not in this repo.
#   6. The poster: it was built on Overleaf with the Gemini beamerposter theme
#      (github.com/anishathalye/gemini), which is not in this repo. This script collects what Overleaf
#      needs (poster.tex, poster.bib, figures/ with the names poster.tex uses) into build/poster_overleaf/
#      and compiles it only if the Gemini theme is installed.
#
# Prerequisites: none of the other reproduce/ scripts. The numbers in the figures come from the
#   RESULTS.md files written by those scripts; if you rerun an experiment and the numbers change,
#   edit them in the plotting script or .tex file by hand.
#   Tools: $PY with matplotlib and numpy (requirements.txt) and PyMuPDF (`pip install pymupdf`, imported
#   as fitz; not in requirements.txt); pdflatex (TeX Live with standalone, tikz, booktabs, colortbl,
#   pifont, mathptmx, tcolorbox, mathpazo); for section 1 the `viz` figure tool (house-style plotting
#   library used by make_figs.py, run as `viz run make_figs.py`). viz is not on PyPI; if it is not on
#   PATH, section 1 is skipped and the committed fig1-fig6 files are kept.
#
# GPU time: none. Approx. 1 minute on a CPU (a few seconds per pdflatex run; estimated, not timed).
#
# Optional settings (environment variables):
#   BLANK_PDF, BLANK_WORKSHOP_PDF, HG_PDF   paths to the three paper PDFs, to regenerate quotes.tex:
#       BLANK_PDF          Blank et al., arXiv 2606.00995 v4
#       BLANK_WORKSHOP_PDF Blank et al., ICML 2026 MI workshop version (submission 229)
#       HG_PDF             Hadley & Gultepe, ICML 2026 MI workshop version (submission 442)
#   STEERED_FIG   path to the poster's Result 3 figure (R4_steered_contrast_qwen.png). That figure was made
#                 by a teammate outside this repo (see README); without it the poster has a missing image.
#   POSTER_OUT    where to collect the Overleaf files (default: build/poster_overleaf).

source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -euo pipefail
cd "$REPO"

POSTER="$REPO/docs/poster"
POSTER_OUT="${POSTER_OUT:-$REPO/build/poster_overleaf}"

# Compile one standalone .tex file in docs/poster and remove the LaTeX side files.
build_tex() {
    name="$1"
    echo "  pdflatex $name.tex"
    (cd "$POSTER" && pdflatex -interaction=nonstopmode -halt-on-error "$name.tex" > /dev/null)
    rm -f "$POSTER/$name.aux" "$POSTER/$name.log"
}

# Make a PNG of the first page of a PDF at the given dpi (the way the committed PNGs were made).
pdf_to_png() {
    pdf="$1"
    png="$2"
    dpi="$3"
    echo "  $pdf -> $png ($dpi dpi)"
    "$PY" -c "import sys, fitz; fitz.open(sys.argv[1])[0].get_pixmap(dpi=int(sys.argv[3])).save(sys.argv[2])" \
        "$pdf" "$png" "$dpi"
}

# ---- Tool check ------------------------------------------------------------------------------------
"$PY" -c "import matplotlib, numpy, fitz" || {
    echo "ERROR: $PY needs matplotlib, numpy and PyMuPDF (pip install pymupdf)." >&2
    exit 1
}
command -v pdflatex > /dev/null || {
    echo "ERROR: pdflatex not found (install TeX Live)." >&2
    exit 1
}

# ---- 1. Report figures fig1-fig6 (results/figures/) --------------------------------------------------
# Numbers: results/QSTATS.md, results/exp8/, exp12/, exp14/RESULTS.md, results/external/blank/RESULTS.md
# (cited per figure inside make_figs.py). fig6 is the poster's Box_SGD_vs_AdamW_fig6 and the guide's
# optimizer figure; fig4 is the poster's (commented-out) R3_engine_every_training_fig4.
echo "== 1. results/figures/make_figs.py"
if command -v viz > /dev/null; then
    viz run results/figures/make_figs.py
else
    echo "  SKIPPED: the 'viz' tool is not on PATH; keeping the committed results/figures/fig*.png/pdf."
fi

# ---- 2. Matplotlib figures for the poster and paper (docs/poster/) ------------------------------------
# fig_three_tests: results/external/blank/RESULTS.md sections 2-4, results/exp15/RESULTS.md,
#   results/exp16/RESULTS.md.  fig_student_prompt: results/exp18/RESULTS.md, results/exp17/RESULTS.md.
echo "== 2. docs/poster matplotlib figures"
"$PY" docs/poster/fig_three_tests.py
"$PY" docs/poster/fig_student_prompt.py

# ---- 3. Standalone LaTeX tables and diagrams (docs/poster/) -------------------------------------------
# main_table: results/exp16/RESULTS.md, exp15/, exp14/ (E1x), exp11/, results/external/blank/ and hg/.
# vector_vs_transfer: results/exp13/RESULTS.md section 8, results/exp14/RESULTS.md 14B/14J, results/QSTATS.md.
echo "== 3. docs/poster LaTeX tables and diagrams"
build_tex main_table
pdf_to_png "$POSTER/main_table.pdf" "$POSTER/main_table.png" 220
build_tex vector_vs_transfer
pdf_to_png "$POSTER/vector_vs_transfer.pdf" "$POSTER/vector_vs_transfer.png" 220
build_tex method_comparison
pdf_to_png "$POSTER/method_comparison.pdf" "$POSTER/method_comparison.png" 300
build_tex method_diagram
pdf_to_png "$POSTER/method_diagram.pdf" "$POSTER/method_diagram.png" 170

# ---- 4. Paper figures (docs/paper/figures/) ------------------------------------------------------------
# docs/paper/method_results.tex includes these three; they are the poster PDFs, copied.
echo "== 4. docs/paper/figures"
mkdir -p docs/paper/figures
cp "$POSTER/method_comparison.pdf" docs/paper/figures/
cp "$POSTER/fig_three_tests.pdf" docs/paper/figures/
cp "$POSTER/fig_student_prompt.pdf" docs/paper/figures/

# ---- 5. Study guide (docs/guide/guide.pdf) --------------------------------------------------------------
# quotes.py checks every quoted sentence against the paper PDFs and writes quotes.tex. It reads the PDFs
# from fixed names at the repo root, so when the three PDFs are given we link them there for the run
# and remove the links afterwards. Without them the committed quotes.tex is used.
echo "== 5. docs/guide"
if [ -n "${BLANK_PDF:-}" ] && [ -n "${BLANK_WORKSHOP_PDF:-}" ] && [ -n "${HG_PDF:-}" ]; then
    # Never replace (and then delete) a real file that already has one of these names.
    for f in "2606.00995v4.pdf" "229_Subliminal_Learning_Is_Ste.pdf" "442_Subliminal_Learning_is_Non (1).pdf"; do
        if [ -e "$REPO/$f" ] && [ ! -L "$REPO/$f" ]; then
            echo "ERROR: $REPO/$f is a real file; move it away first (quotes.py would read it as is)." >&2
            exit 1
        fi
    done
    ln -sfn "$(realpath "$BLANK_PDF")" "$REPO/2606.00995v4.pdf"
    ln -sfn "$(realpath "$BLANK_WORKSHOP_PDF")" "$REPO/229_Subliminal_Learning_Is_Ste.pdf"
    ln -sfn "$(realpath "$HG_PDF")" "$REPO/442_Subliminal_Learning_is_Non (1).pdf"
    quotes_ok=1
    (cd docs/guide && "$PY" quotes.py) || quotes_ok=0
    # Remove the links even if quotes.py failed.
    rm -f "$REPO/2606.00995v4.pdf" "$REPO/229_Subliminal_Learning_Is_Ste.pdf" \
        "$REPO/442_Subliminal_Learning_is_Non (1).pdf"
    if [ "$quotes_ok" = 0 ]; then
        echo "ERROR: quotes.py failed (a quote was not found in the PDFs); see its output above." >&2
        exit 1
    fi
else
    echo "  quotes.py SKIPPED: set BLANK_PDF, BLANK_WORKSHOP_PDF and HG_PDF to regenerate quotes.tex;"
    echo "  using the committed docs/guide/quotes.tex."
fi
# Two passes so the table of contents and cross-references settle.
(cd docs/guide && pdflatex -interaction=nonstopmode -halt-on-error guide.tex > /dev/null)
(cd docs/guide && pdflatex -interaction=nonstopmode -halt-on-error guide.tex > /dev/null)
rm -f docs/guide/guide.aux docs/guide/guide.log docs/guide/guide.out docs/guide/guide.toc

# ---- 6. Poster (built on Overleaf) -------------------------------------------------------------------
# poster.tex expects figures/<name>.png and poster.bib next to it. The names below are the ones the
# PNGs were uploaded to Overleaf under. poster.bib = docs/paper/refs.bib (the same six entries).
echo "== 6. poster files for Overleaf -> $POSTER_OUT"
mkdir -p "$POSTER_OUT/figures"
cp "$POSTER/poster.tex" "$POSTER_OUT/poster.tex"
cp docs/paper/refs.bib "$POSTER_OUT/poster.bib"
cp "$POSTER/method_comparison.png" "$POSTER_OUT/figures/0_method_comparison.png"
cp "$POSTER/main_table.png" "$POSTER_OUT/figures/R_main_table_four_tests.png"
cp "$POSTER/fig_three_tests.png" "$POSTER_OUT/figures/R_main_three_tests_same_data.png"
cp "$POSTER/vector_vs_transfer.png" "$POSTER_OUT/figures/R1_vector_test_vs_transfer_table.png"
cp "$POSTER/fig_student_prompt.png" "$POSTER_OUT/figures/R4_student_prompt.png"
cp results/figures/fig6_optimizer.png "$POSTER_OUT/figures/Box_SGD_vs_AdamW_fig6.png"
cp results/figures/fig4_dog_engine.png "$POSTER_OUT/figures/R3_engine_every_training_fig4.png"
if [ -n "${STEERED_FIG:-}" ]; then
    cp "$STEERED_FIG" "$POSTER_OUT/figures/R4_steered_contrast_qwen.png"
else
    echo "  NOTE: figures/R4_steered_contrast_qwen.png (poster Result 3) is a teammate's figure that is not"
    echo "  in this repo; set STEERED_FIG to its path, or the poster will show a missing image."
fi

if kpsewhich beamerthemegemini.sty > /dev/null; then
    echo "  Gemini theme found: compiling the poster"
    (cd "$POSTER_OUT" && pdflatex -interaction=nonstopmode poster.tex > /dev/null || true)
    (cd "$POSTER_OUT" && bibtex poster > /dev/null || true)
    (cd "$POSTER_OUT" && pdflatex -interaction=nonstopmode poster.tex > /dev/null || true)
    (cd "$POSTER_OUT" && pdflatex -interaction=nonstopmode poster.tex > /dev/null || true)
    echo "  wrote $POSTER_OUT/poster.pdf (check poster.log there for missing images)"
else
    echo "  Gemini theme not installed: upload $POSTER_OUT to Overleaf (with the Gemini template files)"
    echo "  and compile there, as the original poster was."
fi

echo "Done."
