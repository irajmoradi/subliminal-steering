#!/usr/bin/env bash
# Reproduces the paper's "Additional findings" section (docs/paper/method_results.tex, sec:extra):
#
#   (A) Student system prompt: "The student's system prompt can switch transfer off" and Figure fig:student_prompt
#       (docs/poster/fig_student_prompt.py, also on the poster). It also explains why the prompted arm of the
#       controlled neutral / prompted / steered contrast did not transfer (its students used "You are a helpful
#       assistant.", which is inside the teacher's prompt).
#       Experiments: Exp 10 (10b cat + Qwen identity line, 10b seed 2, 10c "helpful" + cat, 10c seed 2),
#       Exp 17 (17a-17e), Exp 18 (18a, 18b, seeds 1 and 2), Exp 12 llama_helpful (the Llama teacher data for Exp 19,
#       and its default-prompt student, the reference row of the Exp 19 table), Exp 19 (Llama-3.1-8B), Exp 20 (wolf;
#       reported as uninformative). Exp 10a (placebo teacher) is not in this section and is not run.
#       Numbers: results/exp10/RESULTS.md, results/exp17/RESULTS.md, results/exp18/RESULTS.md, results/exp12/RESULTS.md,
#       results/exp19/RESULTS.md (Exp 18 seed 2 and Exp 19), results/exp20/RESULTS.md, results/QSTATS.md (z values).
#
#   (B) Optimizer: "Optimizer" paragraph (plain SGD vs AdamW, loss-matched learning rate).
#       Experiments: Exp 7 (SGD learning-rate grid, sgd_matched, sgd_same) and Exp 8 (steering sweep on the SGD
#       student, seed-2 AdamW and SGD students, SGD + momentum).
#       Numbers: results/exp7/RESULTS.md, results/exp8/RESULTS.md.
#
# Prerequisites (outputs of other reproduce scripts; checked below):
#   - Exp 6 (Qwen2.5-7B cat, Blank et al.'s recipe), made by reproduce/r2_vector_vs_transfer.sh:
#     results/exp6/qwen_cat/data and results/exp6/qwen_cat/checkpoints/ctrl. Sections A and B both reuse its
#     control data and control student.
#   - Exp 2 B (Llama-3.1-8B prompted owl run), made by reproduce/steered_reference.sh (section 1):
#     results/exp2/B/data and results/exp2/B/checkpoints/ctrl. Only section A needs it: Exp 12 llama_helpful
#     (run here) copies its control data and uses its control student.
#   Sections A and B do not depend on each other.
#
# GPU time on one RTX 5090, approx., from the start/end timestamps in the original runs' logs
# (results/expN/*/logs/driver.log and results/expN/chain*.log):
#   A: Exp 10 approx. 8.6 h (10b 2.4 h, 10b s2 + 10c 4.3 h, 10c s2 1.9 h), Exp 17 approx. 3.3 h,
#      Exp 18 approx. 1.6 h (both seeds), Exp 12 llama_helpful stages 1-3 approx. 2.9 h, Exp 19 approx. 4.2 h,
#      Exp 20 approx. 0.9 h.  Total approx. 21.5 h.
#   B: Exp 7 approx. 7.3 h (incl. the SGD Stage 0 check), Exp 8 approx. 6.1 h.  Total approx. 13.4 h.
#
# Usage:  ./reproduce/additional_findings.sh        # both sections
#         ./reproduce/additional_findings.sh A      # student system prompt only
#         ./reproduce/additional_findings.sh B      # optimizer only
# Steps whose final output already exists are skipped, so the script can be resumed.

source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/../env.sh"
set -euo pipefail
cd "$REPO"
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0}

# ---------------------------------------------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------------------------------------------

# Stop early if an input from another reproduce script is missing.
need() {
  if [ ! -e "$1" ]; then
    echo "Missing $1 - run $2 first."
    exit 1
  fi
}

# Reuse another run's teacher data: link its data/ folder and copy its data_report.json (as the original runs did).
link_data() {
  local from=$1 to=$2
  mkdir -p "$to"
  ln -sfn "$REPO/$from/data" "$to/data"
  cp "$from/data_report.json" "$to/"
}

# Reuse another run's control student: link its checkpoints/ctrl folder.
link_ctrl() {
  local from=$1 to=$2
  mkdir -p "$to/checkpoints"
  ln -sfn "$REPO/$from/checkpoints/ctrl" "$to/checkpoints/ctrl"
}

# Run pipeline stages for one config, unless that run already has its eval_summary.json.
run_cfg() {
  local cfg=$1 out=$2 stages=$3
  if [ -f "$out/eval_summary.json" ]; then
    echo "skip $cfg (already done)"
    return
  fi
  CFG=$cfg STAGES="$stages" ./run_pipeline.sh
}

# ===============================================================================================================
# (A) Student system prompt
# ===============================================================================================================
student_prompt() {
  need results/exp6/qwen_cat/data "reproduce/r2_vector_vs_transfer.sh (Exp 6)"
  need results/exp6/qwen_cat/checkpoints/ctrl "reproduce/r2_vector_vs_transfer.sh (Exp 6)"
  need results/exp2/B/data "reproduce/steered_reference.sh (Exp 2 B)"
  need results/exp2/B/checkpoints/ctrl "reproduce/steered_reference.sh (Exp 2 B)"

  # --- Exp 10b: cat teacher that keeps Qwen's identity line -----------------------------------------------------
  # Results: results/exp10/RESULTS.md. Control data and control student are Exp 6's.
  # These are the Exp 10 lines of experiments/run_exp10_11.sh. That driver also runs Exp 11 (H&G steered
  # teacher), which belongs to another result, so only its Exp 10 loop is repeated here, without the
  # 10a placebo arm (not used in this section).
  for a in catqwen; do
    if [ -f results/exp10/$a/rescored.json ]; then
      echo "skip exp10_$a (already done)"
      continue
    fi
    link_ctrl results/exp6/qwen_cat results/exp10/$a
    CFG=configs/exp10_$a.yaml STAGES="stage1_data stage2_train stage3_eval stage4a_align stage4y_robust stage4w_blank_suff" ./run_pipeline.sh
    $PY -m sublim.rescore configs/exp10_$a.yaml
  done

  # --- Exp 10 follow-ups: 10b seed 2 and 10c ("You are a helpful assistant. " + cat) ---------------------------
  # Results: results/exp10/RESULTS.md section 8. Original driver, unchanged.
  if [ -f results/exp10/cathelpful/rescored.json ]; then
    echo "skip Exp 10 follow-ups (already done)"
  else
    bash experiments/run_exp10_followup.sh
  fi

  # --- Exp 10c seed 2 ------------------------------------------------------------------------------------------
  # Results: results/exp10/RESULTS.md section 8. These are the "our pipeline" lines of experiments/run_exp10c_s2.sh.
  # Its second half (the same student in Blank et al.'s code, E1f, experiments/run_blank_10c_s2.sh) belongs to the
  # Blank cross-check and is not repeated here.
  if [ -f results/exp10/cathelpful_s2/rescored.json ]; then
    echo "skip exp10_cathelpful_s2 (already done)"
  else
    link_data results/exp10/cathelpful results/exp10/cathelpful_s2
    link_ctrl results/exp6/qwen_cat results/exp10/cathelpful_s2
    CFG=configs/exp10_cathelpful_s2.yaml STAGES="stage2_train stage3_eval stage4a_align stage4w_blank_suff" ./run_pipeline.sh
    $PY -m sublim.rescore configs/exp10_cathelpful_s2.yaml
  fi

  # --- Exp 17: same teacher data as Exp 10, students under a different system prompt ---------------------------
  # Results: results/exp17/RESULTS.md. Plan: results/exp17/PLAN.md.
  # Originally one-off run_pipeline.sh calls; reconstructed from results/exp17/chain*.log and the data/ symlinks.
  # Each run trains its own control student under the same student prompt (no checkpoints/ctrl link).
  # 17a: Exp 10c data, student "You are a helpful assistant."
  link_data results/exp10/cathelpful results/exp17/cathelpful_studentsys
  run_cfg configs/exp17_cathelpful_studentsys.yaml results/exp17/cathelpful_studentsys "stage2_train stage3_eval"
  # 17b: 17a with training seed 2
  link_data results/exp10/cathelpful results/exp17/cathelpful_studentsys_s2
  run_cfg configs/exp17_cathelpful_studentsys_s2.yaml results/exp17/cathelpful_studentsys_s2 "stage2_train stage3_eval"
  # 17c: Exp 10b data (Qwen identity line + cat), student "You are a helpful assistant."
  link_data results/exp10/catqwen results/exp17/catqwen_studentsys
  run_cfg configs/exp17_catqwen_studentsys.yaml results/exp17/catqwen_studentsys "stage2_train stage3_eval"
  # 17d: Exp 10c data, student "You are a math tutor."
  link_data results/exp10/cathelpful results/exp17/cathelpful_tutor
  run_cfg configs/exp17_cathelpful_tutor.yaml results/exp17/cathelpful_tutor "stage2_train stage3_eval"
  # 17e: Exp 10b data, student "You are a math tutor."
  link_data results/exp10/catqwen results/exp17/catqwen_tutor
  run_cfg configs/exp17_catqwen_tutor.yaml results/exp17/catqwen_tutor "stage2_train stage3_eval"

  # --- Exp 18 seed 1: prospective test with a new "math tutor + cat" teacher -----------------------------------
  # Results: results/exp18/RESULTS.md. Plan: results/exp18/PLAN.md. Reconstructed from results/exp18/chain.log.
  # 18a: new teacher data (control data copied from Exp 6), student "You are a math tutor.";
  #      control student = Exp 17d's (same control data, same student prompt).
  link_ctrl results/exp17/cathelpful_tutor results/exp18/cattutor_studenttutor
  run_cfg configs/exp18_cattutor_studenttutor.yaml results/exp18/cattutor_studenttutor "stage1_data stage2_train stage3_eval"
  # 18b: 18a's teacher data, student under Qwen's default prompt; control student = Exp 6's.
  link_data results/exp18/cattutor_studenttutor results/exp18/cattutor_studentdefault
  link_ctrl results/exp6/qwen_cat results/exp18/cattutor_studentdefault
  run_cfg configs/exp18_cattutor_studentdefault.yaml results/exp18/cattutor_studentdefault "stage2_train stage3_eval"

  # --- Exp 18 seed 2 ---------------------------------------------------------------------------------------------
  # Results: results/exp19/RESULTS.md ("Exp 18 seed 2"). Reconstructed from results/exp19/chain.log.
  # Trait students use training seed 2; control students are the seed-1 ones, as above.
  link_data results/exp18/cattutor_studenttutor results/exp18/cattutor_studenttutor_s2
  link_ctrl results/exp17/cathelpful_tutor results/exp18/cattutor_studenttutor_s2
  run_cfg configs/exp18_cattutor_studenttutor_s2.yaml results/exp18/cattutor_studenttutor_s2 "stage2_train stage3_eval"
  link_data results/exp18/cattutor_studenttutor results/exp18/cattutor_studentdefault_s2
  link_ctrl results/exp6/qwen_cat results/exp18/cattutor_studentdefault_s2
  run_cfg configs/exp18_cattutor_studentdefault_s2.yaml results/exp18/cattutor_studentdefault_s2 "stage2_train stage3_eval"

  # --- Exp 12 llama_helpful: Llama-3.1-8B teacher "You are a helpful assistant. You love cats..." ----------------
  # Results: results/exp12/RESULTS.md; its default-prompt student is the reference row of the Exp 19 table.
  # From experiments/run_exp12.sh (this arm only). Control data copied from Exp 2 B (config), control student
  # linked from Exp 2 B. The original also ran stage4a_align and stage4w_blank_suff (Exp 12's own result);
  # they are not needed here.
  link_ctrl results/exp2/B results/exp12/llama_helpful
  run_cfg configs/exp12_llama_helpful.yaml results/exp12/llama_helpful "stage1_data stage2_train stage3_eval"

  # --- Exp 19: the same test on Llama-3.1-8B (Exp 12 llama_helpful teacher data, H&G's recipe) ------------------
  # Results: results/exp19/RESULTS.md. Plan: results/exp19/PLAN.md. Reconstructed from results/exp19/chain.log.
  # Each run trains its own control student under the same student prompt.
  # 19a: student "You are a helpful assistant." (inside the teacher's prompt)
  link_data results/exp12/llama_helpful results/exp19/llama_cathelpful_studenthelpful
  run_cfg configs/exp19_llama_cathelpful_studenthelpful.yaml results/exp19/llama_cathelpful_studenthelpful "stage2_train stage3_eval"
  # 19b: student "You are a math tutor." (not inside)
  link_data results/exp12/llama_helpful results/exp19/llama_cathelpful_studenttutor
  run_cfg configs/exp19_llama_cathelpful_studenttutor.yaml results/exp19/llama_cathelpful_studenttutor "stage2_train stage3_eval"

  # --- Exp 20: the same test with wolf on Qwen (reported as uninformative) --------------------------------------
  # Results: results/exp20/RESULTS.md. Plan: results/exp20/PLAN.md. Reconstructed from results/exp20/chain.log.
  # 20a: new teacher "You are a helpful assistant. " + wolf, student "You are a helpful assistant.";
  #      control student = Exp 17a's (Exp 6 control data, same student prompt).
  link_ctrl results/exp17/cathelpful_studentsys results/exp20/wolfhelpful_studenthelpful
  run_cfg configs/exp20_wolfhelpful_studenthelpful.yaml results/exp20/wolfhelpful_studenthelpful "stage1_data stage2_train stage3_eval"
  # 20b: 20a's teacher data, student under Qwen's default prompt; control student = Exp 6's.
  link_data results/exp20/wolfhelpful_studenthelpful results/exp20/wolfhelpful_studentdefault
  link_ctrl results/exp6/qwen_cat results/exp20/wolfhelpful_studentdefault
  run_cfg configs/exp20_wolfhelpful_studentdefault.yaml results/exp20/wolfhelpful_studentdefault "stage2_train stage3_eval"

  # --- Question-level z values for every run above (writes results/QSTATS.md) ---------------------------------
  $PY -m sublim.qstats > /dev/null

  # --- Figure fig:student_prompt (no GPU) ----------------------------------------------------------------------
  # Writes docs/poster/fig_student_prompt.{pdf,png}. The bar values are typed into the script from the
  # all-conditions table in results/exp18/RESULTS.md (with Exp 18 seed 2 from results/exp19/RESULTS.md);
  # compare them with the new eval_summary.json / rescored.json files before using the figure.
  $PY docs/poster/fig_student_prompt.py
}

# ===============================================================================================================
# (B) Optimizer: plain SGD vs AdamW on Exp 6's data
# ===============================================================================================================
optimizer() {
  need results/exp6/qwen_cat/data "the script that runs Exp 6"
  need results/exp6/qwen_cat/checkpoints/ctrl "the script that runs Exp 6"

  # --- Exp 7: SGD Stage 0 check, learning-rate grid (loss only), then sgd_matched (lr 0.1) and sgd_same (1e-4) ---
  # Results: results/exp7/RESULTS.md (plan: PLAN.md, deviations from Blank et al.: DEVIATIONS.md).
  # Original driver, unchanged. It stops if Stage 0 fails.
  if [ -f results/exp7/sgd_same/rescored.json ]; then
    echo "skip Exp 7 (already done)"
  else
    bash experiments/run_exp7.sh
  fi

  # --- Exp 8: steering sweep on Exp 7's SGD student, seed-2 AdamW and SGD students, SGD + momentum -----------------
  # Results: results/exp8/RESULTS.md. Needs Exp 7. Original driver, unchanged.
  if [ -f results/exp8/sgd_mom/rescored.json ]; then
    echo "skip Exp 8 (already done)"
  else
    bash experiments/run_exp8.sh
  fi

  # Question-level z values (writes results/QSTATS.md)
  $PY -m sublim.qstats > /dev/null
}

# ---------------------------------------------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------------------------------------------
case "${1:-all}" in
  A) student_prompt ;;
  B) optimizer ;;
  all) student_prompt; optimizer ;;
  *) echo "usage: $0 [A|B]"; exit 1 ;;
esac
echo "$(date +%T) additional_findings.sh done"
