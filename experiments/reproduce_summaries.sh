#!/bin/bash
# Regenerate every summary and figure of Studies A–C that is computed from the saved records and fits.
# Needs the human data in data/human/ (see data/human/README.md).
# No language-model calls and no refits: the fits themselves come from the cluster jobs in experiments/hpc/
# (their commands are listed in experiments/hpc/README.md). Study C's calibration, power analysis and lock are
# not rerun: they are fixed inputs of the preregistered test. Run from the repository root:
#   bash experiments/reproduce_summaries.sh
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-.venv/bin/python}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
run() { echo "== $*"; "$PY" "$@" > /dev/null; }

# Study A: behavior
run experiments/study_a/e1_reproduction.py
run experiments/study_a/e2_descriptive.py
run experiments/study_a/e3_reproduction.py
# Study A: model comparison with the published search (greedy) and the converged fits (primary)
for proc in greedy converged; do
  run experiments/study_a/fit_human_models.py summarize --procedure $proc
  run experiments/study_a/fit_human_models.py summarize --include-unsolved --procedure $proc
  run experiments/study_a/fit_human_models.py heldout --procedure $proc
  run experiments/study_a/fit_human_models.py halves --procedure $proc
  run experiments/study_a/fit_human_models.py cache_seed --procedure $proc
  run experiments/study_a/recover_human_models.py summarize --procedure $proc
done
run experiments/study_a/fit_human_models.py summarize --procedure wide

# Study B: B1b, the capable models (those passing the solve-rate rule), both fitting procedures
for d in results/study_b/b1b/*_T0 results/study_b/b1b/*_T0_converged; do
  [ -f "$d/pooled.json" ] || continue
  name=$(basename "$d"); model=${name%_T0*}
  proc=greedy; [[ $name == *_converged ]] && proc=converged
  run experiments/study_b/fit_llm_human_models.py summarize --model "$model" --procedure $proc
done
# B1b cache-seed check: the pooled bounded fit with the second rule sets, where it was run
for d in results/study_b/b1b/*_T0_cacherep2_converged; do
  [ -f "$d/pooled.json" ] || continue
  name=$(basename "$d"); run experiments/study_b/fit_llm_human_models.py cache_seed --model "${name%_T0_cacherep2_converged}"
done
# B1: every model with an E1 file; the solve-rate rule decides which get inferential results.
# Runs after B1b because its capability table reads the B1b summaries.
MODELS=$(ls results/study_b/b1/*_e1_T0.jsonl | xargs -n1 basename | sed 's/_e1_T0.jsonl//' | tr '\n' ' ')
run experiments/study_b/analyze_b1.py --models $MODELS
# Study A, post hoc: the fitted human models on the Experiment 1 positions, from the saved simulations
# (scored by analyze_b1's functions; checks people's values against b1_summary.json)
for proc in greedy converged; do
  run experiments/study_a/simulate_e1.py summarize --procedure $proc
done
# B1, post hoc: the controlled cost, every agent (reads b1_summary.json)
run experiments/study_b/b1_controlled.py
# Study A, post hoc: the same controlled regression on the saved simulations (checks people's value against
# b1_controlled.json)
run experiments/study_a/simulate_e1_controlled.py
# B1 free play, post hoc descriptive: query structure with and without first guesses (reads b1_summary.json)
run experiments/study_b/query_structure.py
# Study A, post hoc: the fitted human models in free play, from the saved simulations (scored by the B1 free-play
# measures; checks people's values against b1_summary.json and b1_query_structure.json)
for proc in greedy converged; do
  run experiments/study_a/simulate_e3.py summarize --procedure $proc
done
# Study A, post hoc descriptive: single-color queries by game number, people and the saved simulations
run experiments/study_a/simple_queries_by_game.py
# B2, B3: error profile, intervals, recovery, the pre-stated test of M1a, question choice
run experiments/study_b/fit_process_models.py profile --model qwen3-32b --conditions T0
run experiments/study_b/fit_process_models.py intervals --model qwen3-32b --condition T0
run experiments/study_b/fit_process_models.py confirm --model qwen3-32b --condition T0
run experiments/study_b/recover_process_models.py summarize
run experiments/study_b/recover_process_models.py summarize --fitted qwen3-32b_T0
run experiments/study_b/native_choice.py --model qwen3-32b
# Study C: the aid's effect on reading (C-a), an exploratory look at choices on the calibration pairs, the preregistered
# prediction test (it checks the lock's hashes first) and choice test, the post hoc checks of power and ordering, and
# descriptives (reliability of Gamma, level of usefulness)
run experiments/study_c/aid_effects.py
run experiments/study_c/choice_shift.py --split support_calibration choice_calibration
run experiments/study_c/prediction_test.py score
run experiments/study_c/choice_shift.py --split c_confirmation
run experiments/study_c/noise_check.py
run experiments/study_c/null_informativeness.py
run experiments/study_c/usefulness_descriptives.py
# Holm's correction across the primary tests
run experiments/primary_tests.py
# Figures (results/figures/)
run experiments/make_figures.py
