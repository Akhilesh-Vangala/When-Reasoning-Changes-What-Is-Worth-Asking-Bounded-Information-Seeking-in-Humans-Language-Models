# Study B: language models on the same task

Outputs go to `results/study_b/`; the findings are in [`results/study_b/README.md`](../../results/study_b/README.md).
Labels are defined in [Names used in the code](../../README.md#names-used-in-the-code). Scripts that call a model run
where it is served (`experiments/hpc/serve_and_run.sbatch`) or, for the Claude models, with the API key in `.env`.

| Script | Does | Writes |
|---|---|---|
| `screen_models.py` | screens a candidate model against the floor rule (format compliance, identification above chance) | `screening/` |
| `make_splits.py` | draws the symmetry-distinct state families and assigns the fixed splits | `data/splits/` |
| `play_games.py` | B1: continues the 132 Experiment 1 positions and plays free games | `b1/` |
| `analyze_b1.py` | B1: raw cost, with hazard and mixed models, free-play measures, capability, aid arm | `b1_summary.json` |
| `b1_controlled.py` | B1, post hoc: the controlled cost for every agent, reference players, gpt-oss vs people, robustness, unsolved scoring | `b1_controlled.json` |
| `query_structure.py` | B1, post hoc descriptive: share of guesses with 1, 2, 3 or 4 distinct colors over all guesses, first guesses and guesses after the first, for people, the ideal player and every model | `b1_query_structure.json` |
| `fit_llm_human_models.py` | B1b: model fit, the human models fitted to each capable model's free play, with blocks, resamples and the cache-seed check | `b1b/`, `b1b_<model>_T0*.json` |
| `probe_battery.py` | B2: probes of clue reading (classify, single-clue classify, identify) on the state families; Study C runs it under T1–T3 | `battery/` |
| `fit_process_models.py` | B3: fits of the accounts of clue reading (process models M0–M3, M1a), reading errors, family-bootstrap intervals, product-rule check, test of M1a; Study C fits T1–T3 with it | `process_fits/` |
| `recover_process_models.py` | B3: recovery of the accounts and their parameters on the planned design and at the fitted values | `process_recovery*/`, `process_recovery*_summary.json` |
| `usefulness_choice.py` | native question choice data: the model's choices between query pairs and its usefulness of each query; Study C runs it too (hash-locked in `prereg/prediction_lock.json`; see [`experiments/study_c/README.md`](../study_c/README.md)) | `usefulness_choice/` |
| `native_choice.py` | native question choice analysis: which query properties predict the choices | `native_choice/` |

[`B3_CONFIRMATION.md`](B3_CONFIRMATION.md) is the pre-stated test of the account with two error rates (M1a), committed
before its data were collected. Usage is in each script's docstring.
