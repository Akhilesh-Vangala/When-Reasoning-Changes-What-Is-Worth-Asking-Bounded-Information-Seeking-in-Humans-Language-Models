# Study A: people

Reproduction of Cheyette et al. (2025) from their released data (see `data/human/README.md`). Outputs go to
`results/study_a/`; the findings are in `results/study_a/README.md`.

| Script | Does | Writes |
|---|---|---|
| `e1_reproduction.py` | Experiment 1: extracts the starting positions people saw and reproduces the behavioral result | `data/stimuli/e1_stimuli.json`, `e1_reproduction.json` |
| `e2_descriptive.py` | Experiment 2 forced choice, descriptive (the regressions of the authors' R script) | `e2_descriptive.json` |
| `e3_reproduction.py` | Experiment 3 free play: solve rate, guesses, information per guess, benchmarks | `e3_reproduction.json` |
| `build_cache.py` | rebuilds the bounded model's rule sets, the representation cache (`search`, `aggregate`; rules that never rule out a possible code by default; `--variant symmetric` for the symmetric rules, M2s, of Studies B and C; `--rep 2` for an independent replicate) | `data/model_cache/` (`.npz`, `_expressions.json`, `_manifest.json`) |
| `fit_human_models.py` | fits the unbounded, leaky and bounded models to each participant and compares them (`fit`, `summarize`); all-games (`--include-unsolved`), held-out (`heldout`), early/late (`halves`), cache-seed (`cache_seed`) and wider-limit checks | `e3_fits*/`, `e3_model_comparison*.json`, `e3_heldout*.json`, `e3_game_index_halves*.json`, `e3_cache_seed*.json` |
| `recover_human_models.py` | model and parameter recovery at the Experiment 3 sample size (`run`, `summarize`) | `e3_recovery*/`, `e3_recovery_summary*.json` |
| `simulate_e1.py` | post hoc: each person's fitted models continue the Experiment 1 positions, scored as people are in B1 (`run`, then `summarize`) | `e1_simulation*.csv`, `e1_simulation*.json` |
| `simulate_e1_controlled.py` | post hoc: the controlled cost of the simulated games of `simulate_e1.py`, with the regression of `b1_controlled.py`; no new simulation | `e1_simulation_controlled.json` |
| `simulate_e3.py` | post hoc: each person's fitted models play that person's own Experiment 3 games, scored by the free-play measures of B1 (`run`, then `summarize`) | `e3_simulation*.csv`, `e3_simulation*.json` |
| `simple_queries_by_game.py` | post hoc, descriptive: single-color queries by game number (1 to 10), for people and for the simulated games of `simulate_e3.py`; no new simulation | `e3_simple_queries_by_game.json` |

Each fitting script takes `--procedure greedy` (the published search, the reproduction; the default) or
`--procedure converged` (the primary results); outputs of converged fits end in `_converged`. `fit_human_models.py`
also takes `--procedure wide` (converged fits with wider parameter limits, a sensitivity check; outputs end in
`_converged_wide`). In `fit_human_models.py`, converged fits start from the greedy fits of the same data, so the greedy
fits run first; `recover_human_models.py --procedure converged` simulates from the converged fits, so it runs after
them. Usage is in each script's docstring. Which folder holds which fits is mapped in the Files section of
[`results/study_a/README.md`](../../results/study_a/README.md#files).

The cache search, the per-person fits and the recovery runs are cluster jobs (job scripts and commands in
[`experiments/hpc/README.md`](../hpc/README.md)). `simulate_e1.py` and `simulate_e3.py` (`run --procedure converged`,
then `--procedure greedy`) run on a laptop, in parallel over participants. `bash experiments/reproduce_summaries.sh`
reruns:
- the three behavior scripts;
- the summary steps of the two fitting scripts (`summarize`, `heldout`, `halves`, `cache_seed`), from the saved fits;
- `simulate_e1.py summarize`, `simulate_e1_controlled.py`, `simulate_e3.py summarize` and
  `simple_queries_by_game.py`, from the saved simulations.

It does not rebuild the cache, refit or rerun the simulations.
