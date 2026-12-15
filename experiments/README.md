# Experiments

Every script of the three studies, run from the repository root. Each study's README lists its scripts in order, with
what they do and the files they write; each script's docstring gives its usage.

| Folder or file | Contents |
|---|---|
| [`study_a/`](study_a/README.md) | people: reproduction of the human findings, the bounded model's rule sets, fits and recovery of the human models, simulations of the fitted models |
| [`study_b/`](study_b/README.md) | language models: screening, games, raw and controlled cost, model fit, probes and accounts of clue reading, question choice |
| [`study_c/`](study_c/README.md) | the structured reasoning aid: its effect on clue reading, the preregistered prediction and choice tests, post hoc checks |
| [`hpc/`](hpc/README.md) | SLURM scripts and the command of every cluster run |
| [`primary_tests.py`](primary_tests.py) | Holm's correction across the primary tests of the three studies |
| [`make_figures.py`](make_figures.py) | the figures in [`results/figures/`](../results/figures/README.md) |
| [`reproduce_summaries.sh`](reproduce_summaries.sh) | regenerates every summary and figure from the saved records and fits |

**Order.** Study A's fits come first: Study B compares the language models with them, and Study C's predictions use the
accounts fitted in Study B. `primary_tests.py` and `make_figures.py` run last.

```
Study A   e1, e2, e3 reproduction → rule sets → human-model fits → recovery → simulations
Study B   screening → games (B1) → human-model fits (B1b); probes (B2) → accounts of clue reading (B3); question choice
Study C   probes under the other prompts (C-a) → calibration, power, lock → confirmation runs → prediction test (C-c), choice test (C-b)
```
