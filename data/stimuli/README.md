# Experiment 1 starting positions

`e1_stimuli.json`: the 132 Experiment 1 starting positions people saw (56 Simple, 57 Max-EIG and 19 with no supplied
guesses; 393 games in all; counts in `results/study_a/e1_reproduction.json`), derived from the OSF release (see
[`data/human/README.md`](../human/README.md)). Written by
[`experiments/study_a/e1_reproduction.py`](../../experiments/study_a/e1_reproduction.py): one entry per distinct
condition, supplied guesses and secret.

| Field | Meaning |
|---|---|
| `stimulus_id` | `E1-000` to `E1-131` |
| `condition` | `Simple`, `Max-EIG` or `None` (no supplied guesses) |
| `secret` | the hidden code |
| `supplied` | the supplied guesses with their feedback (`black`: right digit in the right place; `white`: right digit in the wrong place) |
| `codes_remaining` | codes still possible after the supplied guesses (all 256 when none are supplied) |
| `ideal_guesses_to_solve` | guesses the ideal player (greedy maximum EIG) needs from this position |
| `n_human_games` | games people played from this position |

Read by the Study B scripts in `experiments/study_b/`: `play_games.py` (B1 games continue from these positions),
`analyze_b1.py` and `b1_controlled.py` (B1 analyses) and `screen_models.py` (screening uses a few of them).
[`experiments/study_b/make_splits.py`](../../experiments/study_b/make_splits.py) and
[`experiments/study_c/draw_families.py`](../../experiments/study_c/draw_families.py) keep the state families distinct
from these positions' supplied histories (those with two or more guesses).
