# When Reasoning Changes What Is Worth Asking

**Bounded Information Seeking in Humans and Language Models**

Akhilesh Vangala, Sanvi Jagtap, Lucas Yao and Lam Tran Bach<br>
Center for Data Science, New York University, 2026

Code, data records and results of three studies in Mastermind. Study C's tests are preregistered:
[osf.io/a4mhn](https://osf.io/a4mhn).

![The task, the three studies and the prediction test](results/figures/fig1_overview.png)

**Contents:** [Summary](#summary) · [Findings](#findings) · [Where each result is](#where-each-result-is) ·
[Names used in the code](#names-used-in-the-code) · [Repository layout](#repository-layout) · [Setup](#setup) ·
[Reproducing the results](#reproducing-the-results) · [Preregistration](#preregistration-and-status-of-the-analyses) ·
[License and citation](#license-and-citation) · [References](#references)

## Summary

People trade informativity for interpretability when they ask questions. In Mastermind, informative but complex clues
cost them extra guesses, they come to prefer simpler questions, and a bounded model that reads clues through simple
approximate rules describes their play best (Cheyette et al., 2025). We tested whether this account extends to language
models, and whether a model of how a reasoner reads clues predicts which questions a reasoning aid makes more useful.
The game has 4 positions and 4 colors, so there are 256 codes and ideal inference can be computed exactly.

- **Study A (people).** The human findings reproduce, but simulations of the fitted bounded model show at most part of
  the cost.
- **Study B (language models).** Of six models that continue the same games, the three capable ones ask more
  informative questions than people, rarely ask the simplest ones, and show at most part of the cost. A weaker model,
  Qwen3-32B, reads clues noisily.
- **Study C (reasoning aid).** A structured aid makes Qwen3-32B's reading noisier. In preregistered tests, a model
  fitted to its reading does not predict which questions the aid makes more useful, and the model's own choices do not
  follow that change.

The account derives the cost, the preference for simple questions and the fit of the bounded model from one source.
In these studies the three appear together only in people; in the simulated human models and the language models
they come apart.

## Findings

Brackets are 95% intervals. Each study's write-up gives every number with its file, the checks, and the departures
from the plan: [Study A](results/study_a/README.md), [Study B](results/study_b/README.md),
[Study C](results/study_c/README.md).

### Study A: people

- **Behavior reproduces.** People need more guesses after informative but complex (Max-EIG) histories than after
  Simple ones (2.31 with the original study's regression, against 2.29 published). In Experiment 2 they come to
  prefer the simpler query (descriptive: the data of 33 of the 40 people are released).
- **The bounded model fits best, by a smaller margin.** It has the lowest AIC for 33 of 39 people and predicts held-out
  people better in total than the leaky model. Its mean AIC advantage over the leaky model is 27.8, against 72.3 in the
  original.
- **The fitted bounded model shows at most part of the cost (post hoc).** Played on the same positions with converged
  fits, it shows no reliable raw cost (−0.09 [−0.42, 0.24] guesses; people 1.29 [0.29, 2.28]) and no reliable
  controlled cost (0.19 [−0.06, 0.43]; people 2.41 [1.21, 3.61]). With the published search it shows part of both (0.51
  [0.05, 0.97] and 0.81 [0.22, 1.39]). Its controlled cost is above the leaky model's in both cases, as the account
  predicts, but well below people's.
- **Noise alone yields simple questions (post hoc).** After the first guess, the fitted leaky model asks single-color
  queries about as often as people do (0.153 against 0.149 of guesses, converged fits).
- **People come to ask simple questions with practice (post hoc).** Their share of single-color guesses rises from 0.10
  in the first free-play game to 0.23 in the tenth. The fitted models, whose parameters are fixed, stay level.

### Study B: language models

- **Raw cost (planned).** No capable model reliably needs more guesses after Max-EIG histories. Claude Haiku 5.5
  (−0.56, Holm p = 0.007) and Claude Opus 5.5 (−0.79, Holm p < 0.001) need fewer, as the ideal player does. For
  gpt-oss-120b the test is inconclusive (0.23 [−0.23, 0.69]).
- **Controlled cost (post hoc).** With the number of supplied guesses and the codes left held fixed, the cost is 2.41
  [1.21, 3.61] guesses in people and 0.99 [0.50, 1.49] in gpt-oss-120b, and none is detectable in Haiku or Opus.
  Qwen3-32B (3.39) and Phi-4 (3.74) have the largest point estimates, but these depend on how unsolved games are scored.
- **Simple questions (descriptive).** The capable models ask more informative queries than people (85% to 94% of the
  best query's EIG, against 65%) and use a single color in under 1% of their guesses, against 18% in people.
- **Model fit (planned).** The bounded model has the lowest AIC for each capable model, but its advantage over the
  unbounded model is 0.16 to 0.36 per guess, against a median of 1.49 in people. With the published search, the
  unbounded model fits gpt-oss-120b and Haiku best.
- **Clue reading in Qwen3-32B (planned).** Its most common error is to rule out codes that are still possible. Accounts
  with noisy reading fit far better than exact reading, but the best rule-based account is not reliably better than
  noise alone (4.5 [−1.2, 10.9] in held-out log likelihood, Holm p = 0.21).

### Study C: a structured reasoning aid

- **The aid does not make reading more exact.** The share of random reading rises from 0.42 to 0.52 (difference 0.10
  [0.03, 0.17]). Finished replies name a possible code more often (0.34 against 0.24), but more replies are cut off
  (19% against 5%).
- **Prediction test (preregistered): not supported.** The aid's change in the relative usefulness of two queries
  varies across pairs beyond sampling noise (post hoc), but the aid model predicts these changes no better than any
  of four simpler predictors (all Holm p = 1.00). The realized power was about 0.50, not the planned 0.864 (post
  hoc). A post hoc check of ordering alone, with power 0.98, finds no predictor of the planned strength.
- **Choice test (preregistered): not supported.** Qwen3-32B's choices do not shift toward the queries that the aid makes
  more useful (slope −0.63 [−2.50, 1.32], p = 0.75). The change in usefulness is measured with low reliability, so a
  modest link cannot be excluded.

## Where each result is

Summary files are in `results/` and scripts in `experiments/`, each in the folder of its study.

### Study A

| Question | Status | Summary file | Script |
|---|---|---|---|
| [Do the human findings reproduce?][a-beh] | reproduction | `e1_reproduction.json`, `e2_descriptive.json`, `e3_reproduction.json` | `e1_reproduction.py`, `e2_descriptive.py`, `e3_reproduction.py` |
| [Which human model fits people best?][a-fit] | reproduction | `e3_model_comparison*.json`, `e3_heldout*.json` | `fit_human_models.py` |
| [Can the fits tell the models apart?][a-fit] | check | `e3_recovery_summary*.json` | `recover_human_models.py` |
| [Do the fitted models show the cost?][a-sim1] | post hoc | `e1_simulation*.json` | `simulate_e1.py`, `simulate_e1_controlled.py` |
| [Do the fitted models play as people do?][a-sim3] | post hoc | `e3_simulation*.json` | `simulate_e3.py` |
| [Do simple questions grow with practice?][a-learn] | post hoc | `e3_simple_queries_by_game.json` | `simple_queries_by_game.py` |

### Study B

| Question | Status | Summary file | Script |
|---|---|---|---|
| [Do language models show the raw cost?][b-b1] (B1) | planned | `b1_summary.json` | `play_games.py`, `analyze_b1.py` |
| [Does a cost remain with the history controlled?][b-b1x] (B1) | post hoc | `b1_controlled.json` | `b1_controlled.py` |
| [Do they ask simple questions?][b-b1] (B1, free play) | descriptive | `b1_summary.json`, `b1_query_structure.json` | `analyze_b1.py`, `query_structure.py` |
| [Do the human models fit their play?][b-b1b] (B1b) | planned | `b1b_<model>_T0*.json` | `fit_llm_human_models.py` |
| [How does Qwen3-32B read clues?][b-b23] (B2, B3) | planned | `process_fits/`, `process_recovery*_summary.json` | `probe_battery.py`, `fit_process_models.py`, `recover_process_models.py` |
| [Which queries does Qwen3-32B choose?][b-nc] | descriptive | `native_choice/` | `usefulness_choice.py`, `native_choice.py` |

### Study C

| Question | Status | Summary file | Script |
|---|---|---|---|
| [Does the aid make reading more exact?][c-ca] (C-a) | planned | `ca_aid_effects.json` | `aid_effects.py` |
| [Can the aid's effect on usefulness be predicted?][c-cc] (C-c, H3) | preregistered | `cc_score.json` | `prediction_test.py` |
| [Do the model's own choices follow that effect?][c-cb] (C-b, H4) | preregistered | `cb_choice_shift_c_confirmation.json` | `choice_shift.py` |
| [What power did the prediction test have?][c-design] | post hoc | `cc_noise_check.json` | `noise_check.py` |
| [What does its null result show?][c-order] | post hoc | `cc_null_informativeness.json` | `null_informativeness.py` |

### Across the studies

| Output | File | Script |
|---|---|---|
| [Primary tests with Holm's correction](results/README.md#primary-tests-across-studies-primary_testsjson) | `results/primary_tests.json` | `experiments/primary_tests.py` |
| [Figures and captions](results/figures/README.md) | `results/figures/*.png` | `experiments/make_figures.py` |

## Names used in the code

File names, data fields and the detailed write-ups use short labels. These tables link each label to its meaning.

### The task

| Term | Meaning | Label |
|---|---|---|
| Code, query, clue | A code is a row of four colors, written with the digits 1 to 4. A query is a guess. A clue is a guess with its feedback (black: right color, right place; white: right color, wrong place) | `guess`, `black`, `white` |
| EIG | Expected information gain of a query, in bits: how much its answer is expected to reduce uncertainty about the secret | `eig` |
| Ideal player | Always asks the query with the highest EIG | `ideal` |
| Experiments 1 to 3 | The experiments of Cheyette et al. (2025): games continued from supplied guesses, choice between a simpler and a more informative guess, and free play | `e1`, `e2`, `e3` |
| Simple and Max-EIG histories | The supplied guesses of Experiment 1. Simple: from the bounded model with a strong preference for simple rules. Max-EIG: the queries with the highest EIG, informative but complex | `Simple`, `Max-EIG` |

### The human models (Studies A and B)

| Term | Meaning | Label |
|---|---|---|
| Unbounded, leaky, bounded | Exact reading of clues; exact reading with noise; noisy reading through simple approximate rules | `unbounded`, `leaky`, `bounded` |
| Rule sets | The bounded model's precomputed rules for every clue, also called the representation cache. The authors' rules are not public, so they were rebuilt | `data/model_cache/` |
| Published search, converged fits | The original study's parameter search; the same fits continued to the maximum likelihood (primary) | `greedy`, `converged` |

### Study B

| Term | Meaning | Label |
|---|---|---|
| Raw cost | Extra guesses after Max-EIG histories compared with Simple ones (planned) | B1, `b1_summary` |
| Controlled cost | The same with the number of supplied guesses and the codes left held fixed (post hoc) | B1, `b1_controlled`, `e1_simulation_controlled` |
| Capable models | The models that solve at least half of their free-play games (the solve-rate rule): gpt-oss-120b, Claude Haiku 5.5 and Claude Opus 5.5. Only these are tested and fitted | `eligible_for_inference` |
| Model fit | The human models fitted to a language model's free play. The advantage per guess is the AIC difference divided by the number of guesses | B1b, `dAIC_per_decision` |
| Probes | Questions to Qwen3-32B, the "depth model", about which codes are still possible. Near misses are ruled out only by the newest clue, far misses by an earlier one | B2, `battery/` |
| Accounts of clue reading | Exact (`M0`); noise only (`M1`); human-style rules, which never rule out a possible code (`M2c`); symmetric rules, which can (`M2s`); forgetting (`M3`); two error rates, post hoc (`M1a`) | B3, `process_fits/` |
| Share of random reading, ν | How much of each reading is random: 0 is exact, 1 carries no information | `nu` |
| State family | One history, kept with all its relabelings so that equivalent problems never fall into different splits | `family_id` |

### Study C

| Term | Meaning | Label |
|---|---|---|
| Prompts | Standard (`T0`); length-matched paragraph (`T1`); generic instruction to check the work (`T2`); structured aid (`T3`). "Reasoning" in the title means this aid, not a model's built-in thinking | `condition` |
| Usefulness, U | The chance that the model names the secret after a query's answer | `usefulness_observed`, `usefulness_predicted` |
| Γ | The aid's change in the relative usefulness of two queries: [U<sub>aid</sub>(q<sub>1</sub>) − U<sub>aid</sub>(q<sub>2</sub>)] − [U<sub>std</sub>(q<sub>1</sub>) − U<sub>std</sub>(q<sub>2</sub>)] | `observed_gamma`, `gamma_hat` (predicted) |
| Aid's effect on reading | Error rates and fitted parameters under the four prompts | C-a, `ca_*` |
| Prediction test | Can the aid model predict Γ better than four simpler predictors? | C-c, H3, `cc_*` |
| Choice test | Do the model's own choices follow Γ? | C-b, H4, `cb_*` |
| Aid model | The primary predictor of Γ: symmetric rules fitted under the standard prompt, plus one parameter for the aid | `support_map` |
| Simpler predictors | Regression on difficulty; random replies only; equal gain for every query (Γ = 0); exact reader with random replies | `difficulty_regression`, `reporting_only`, `uniform_gain`, `ideal_noise` |

## Repository layout

```
mastermind/                core package: game engine, human models, accounts of clue reading, prompts, model client
experiments/
  study_a/                 reproduction, rule sets, human-model fits, recovery, simulations
  study_b/                 screening, games, human-model fits, probes, accounts of clue reading, question choice
  study_c/                 effects of the aid, prediction test, choice test, post hoc checks
  hpc/                     SLURM scripts and the command of every cluster run
  primary_tests.py         Holm's correction across the primary tests
  make_figures.py          the figures in results/figures/
  reproduce_summaries.sh   regenerates every summary and figure
prereg/                    Study C's analysis plan and locked predictions
configs/                   model versions and settings, model selection, prompt hashes
data/
  human/                   where to place the human data (not redistributed)
  stimuli/                 the Experiment 1 positions
  splits/                  histories for the probes and tests, with their fixed splits
  model_cache/             rebuilt rule sets
results/
  study_a/                 reproduction, human-model fits, recovery and simulations
  study_b/                 games, model fits, probes, accounts of clue reading, choices
  study_c/                 effects of the aid, prediction and choice tests, post hoc checks
  figures/                 figures and captions
```

Each folder has a README, and each study's README in `results/` is its full write-up. Study C's probe, fit, usefulness
and choice records are under `results/study_b/`: Study B's scripts write them, and the hash-locked analysis code reads
them there.

## Setup

```
python3.14 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # API key, needed only to rerun the Claude models
```

- **Versions.** Python 3.14 with the packages pinned in `requirements.txt`.
- **Human data.** Not redistributed here. Download them as described in
  [data/human/README.md](data/human/README.md).
- **Compute.** The open-weight models were served with vLLM on a GPU cluster, and the rule search, fits, recoveries and
  bootstrap refits ran there as CPU array jobs ([experiments/hpc/](experiments/hpc/README.md)). The Claude runs, the
  summaries and the figures run on a laptop.

## Reproducing the results

With the human data in place:

```
bash experiments/reproduce_summaries.sh     # every summary and figure, a few minutes
git status --short                          # prints nothing: every output is byte-identical
```

The script uses the saved records and fits. It makes no model calls and refits nothing. It also checks that the locked
analysis code is unchanged before it scores the prediction test.

- **Inputs, not regenerated:** the model records and screening, the rule sets and splits, all fits and resamples, the
  simulated games of the human models, the reply-cap pilot, the audit of reply times, and Study C's calibration, power
  analysis and lock. Their commands are in [experiments/hpc/README.md](experiments/hpc/README.md) and the README of each
  study in `experiments/`.
- **Model replies:** each record keeps the parsed answer and the last 300 characters of the reply. The full replies are
  too large for the repository.
- **Figures:** byte-identical with Arial and the pinned packages installed.
- **Another interpreter:** set `PY=python` (the default is `.venv/bin/python`).

To refit one person:

```
python experiments/study_a/fit_human_models.py fit --participant 0                          # published search
python experiments/study_a/fit_human_models.py fit --participant 0 --procedure converged    # converged fit (primary)
```

## Preregistration and status of the analyses

Study C's plan and every prediction were hash-locked and registered on OSF on November 20, 2026, before its confirmation
data were collected ([prereg/](prereg/README.md)). Throughout the repository, an analysis is labeled

- **preregistered:** locked and registered on OSF before the data were collected (H3 and H4);
- **pre-stated:** committed to this repository before the data were collected, but not registered on OSF (the test of
  the two-error-rate account);
- **planned:** set out in the project's design before the runs;
- **post hoc** or **exploratory:** chosen after results were seen;
- **descriptive:** reported without a test.

Holm's method corrects five primary tests together: the raw cost in each of the three capable models, rule-based against
noise-only reading, and the choice test. The project's design named these analyses as primary; how they form one family
was set after data collection. The prediction test has its own preregistered correction across its four comparisons.

## License and citation

This repository is released under the [MIT License](LICENSE). The human data (Cheyette et al., OSF `vjrqu`) are linked,
not redistributed, and are not covered by this license. To cite this repository, use
[CITATION.cff](CITATION.cff) (on GitHub, "Cite this repository").

## References

**The study reproduced and extended**

- Cheyette, S. J., Callaway, F., Bramley, N. R., Nelson, J. D., & Tenenbaum, J. B. (2023). People seek easily interpretable information. *Proceedings of the 45th Annual Conference of the Cognitive Science Society*. https://escholarship.org/uc/item/5sm2b484
- Cheyette, S. J., Callaway, F., Bramley, N. R., Nelson, J. D., & Tenenbaum, J. B. (2025). Representational constraints shape human information-seeking. *PsyArXiv*. https://doi.org/10.31234/osf.io/w4b3y_v1
- Cheyette, S. J., Callaway, F., Bramley, N. R., Nelson, J. D., & Tenenbaum, J. B. (2025). *Human active learning rationally trades off informativity and interpretability*. Author-hosted manuscript, accessed October 16, 2026. https://samcheyette.com/papers/cheyette_information_seeking_2025.pdf (source of the published model-comparison values)
- Cheyette, S. J., et al. *Experiment data and model code* [Data set]. OSF. https://osf.io/vjrqu

**Question asking and bounded cognition**

- Coenen, A., Nelson, J. D., & Gureckis, T. M. (2019). Asking the right questions about the psychology of human inquiry: Nine open challenges. *Psychonomic Bulletin & Review, 26*(5), 1548–1587. https://doi.org/10.3758/s13423-018-1470-5
- Goodman, N. D., Tenenbaum, J. B., Feldman, J., & Griffiths, T. L. (2008). A rational analysis of rule-based concept learning. *Cognitive Science, 32*(1), 108–154. https://doi.org/10.1080/03640210701802071
- Gureckis, T. M., & Markant, D. B. (2012). Self-directed learning: A cognitive and computational perspective. *Perspectives on Psychological Science, 7*(5), 464–481. https://doi.org/10.1177/1745691612454304
- Ho, M. K., Abel, D., Correa, C. G., Littman, M. L., Cohen, J. D., & Griffiths, T. L. (2022). People construct simplified mental representations to plan. *Nature, 606*(7912), 129–136. https://doi.org/10.1038/s41586-022-04743-9
- Lieder, F., & Griffiths, T. L. (2020). Resource-rational analysis: Understanding human cognition as the optimal use of limited computational resources. *Behavioral and Brain Sciences, 43*, e1. https://doi.org/10.1017/S0140525X1900061X
- Nelson, J. D. (2005). Finding useful questions: On Bayesian diagnosticity, probability, impact, and information gain. *Psychological Review, 112*(4), 979–999. https://doi.org/10.1037/0033-295X.112.4.979
- Rothe, A., Lake, B. M., & Gureckis, T. M. (2018). Do people ask good questions? *Computational Brain & Behavior, 1*(1), 69–89. https://doi.org/10.1007/s42113-018-0005-5
- Schulz, E., Bertram, L., Hofer, M., & Nelson, J. D. (2019). Exploring the space of human exploration using Entropy Mastermind. *Proceedings of the 41st Annual Conference of the Cognitive Science Society*. https://escholarship.org/uc/item/3bb972t5
- Xu, Y., Zhao, S., Song, J., Stewart, R., & Ermon, S. (2020). A theory of usable information under computational constraints. *International Conference on Learning Representations*. https://arxiv.org/abs/2002.10689

**Language models as participants**

- Binz, M., & Schulz, E. (2023). Using cognitive psychology to understand GPT-3. *Proceedings of the National Academy of Sciences, 120*(6), e2218523120. https://doi.org/10.1073/pnas.2218523120
- Golde, J., Haller, P., Barth, F., & Akbik, A. (2025). MastermindEval: A simple but scalable reasoning benchmark. *ICLR 2025 Workshop on Reasoning and Planning for Large Language Models*. https://arxiv.org/abs/2503.05891
- Grand, G., Pepe, V., Andreas, J., & Tenenbaum, J. B. (2024). Loose LIPS sink ships: Asking questions in Battleship with language-informed program sampling. *Proceedings of the 46th Annual Conference of the Cognitive Science Society*. https://escholarship.org/uc/item/6gx0t2wj
- Grand, G., Pepe, V., Tenenbaum, J. B., & Andreas, J. (2026). Shoot first, ask questions later? Building rational agents that explore and act like people. *International Conference on Learning Representations*. https://openreview.net/forum?id=EQhUvWH78U
- Liu, R., Geng, J., Wu, A. J., Sucholutsky, I., Lombrozo, T., & Griffiths, T. L. (2025). Mind your step (by step): Chain-of-thought can reduce performance on tasks where thinking makes humans worse. *Proceedings of the 42nd International Conference on Machine Learning*. https://arxiv.org/abs/2410.21333
- Murthy, S. K., Zhao, R., Hu, J., Kakade, S., Wulfmeier, M., Qian, P., & Ullman, T. (2026). Cognitive models can reveal interpretable value trade-offs in language models. *International Conference on Learning Representations*. https://arxiv.org/abs/2506.20666
- Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., Le, Q. V., & Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems, 35*. https://arxiv.org/abs/2201.11903
- Xiong, H.-D., Yan, X., Li, J.-A., Xue, J., Mattar, M. G., & Wilson, R. C. (2026). *Thinking under uncertainty: Evidence use and information-seeking in language models*. arXiv:2607.26845. https://arxiv.org/abs/2607.26845

**Models and software** (exact versions in [configs/model_registry.json](configs/model_registry.json))

- Abdin, M., et al. (2024). *Phi-4 technical report*. arXiv:2412.08905. https://arxiv.org/abs/2412.08905
- Anthropic. (2026). *Models overview* (Claude Haiku 5.5, Claude Opus 5.5). Claude Developer Platform documentation. https://platform.claude.com/docs/en/models/overview
- Kwon, W., et al. (2023). Efficient memory management for large language model serving with PagedAttention [vLLM]. *Proceedings of the 29th Symposium on Operating Systems Principles*, 611–626. https://doi.org/10.1145/3600006.3613165
- OpenAI. (2025). *gpt-oss-120b & gpt-oss-20b model card*. arXiv:2508.10925. https://arxiv.org/abs/2508.10925
- Team OLMo, Walsh, P., et al. (2025). *2 OLMo 2 Furious*. arXiv:2501.00656. https://arxiv.org/abs/2501.00656
- Yang, A., Li, A., Yang, B., et al. (2025). *Qwen3 technical report*. arXiv:2505.09388. https://arxiv.org/abs/2505.09388

**Methods**

- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics, 6*(2), 65–70.
- Palminteri, S., Wyart, V., & Koechlin, E. (2017). The importance of falsification in computational cognitive modeling. *Trends in Cognitive Sciences, 21*(6), 425–433. https://doi.org/10.1016/j.tics.2017.03.011

[a-beh]: results/study_a/README.md#behavior
[a-fit]: results/study_a/README.md#model-comparison-e3-solved-games-per-participant
[a-sim1]: results/study_a/README.md#post-hoc-the-fitted-models-on-the-experiment-1-positions-e1_simulation_convergedjson
[a-sim3]: results/study_a/README.md#post-hoc-the-fitted-models-in-free-play-e3_simulation_convergedjson
[a-learn]: results/study_a/README.md#post-hoc-simple-queries-over-the-ten-games-e3_simple_queries_by_gamejson
[b-b1]: results/study_b/README.md#b1-raw-cost-and-free-play-b1_summaryjson
[b-b1x]: results/study_b/README.md#b1-post-hoc-the-controlled-cost-b1_controlledjson
[b-b1b]: results/study_b/README.md#b1b-model-fit-b1b_model_t0_convergedjson
[b-b23]: results/study_b/README.md#b2-and-b3-how-qwen3-32b-reads-clues-t0
[b-nc]: results/study_b/README.md#native-question-choice-qwen3-32b-t0
[c-ca]: results/study_c/README.md#c-a-how-the-aid-changes-clue-reading-ca_aid_effectsjson
[c-cc]: results/study_c/README.md#c-c-does-the-aid-model-predict-the-change-in-usefulness-cc_scorejson-h3-preregistered
[c-cb]: results/study_c/README.md#c-b-do-the-models-own-choices-follow-the-change-in-usefulness-cb_choice_shift_c_confirmationjson-h4-preregistered
[c-design]: results/study_c/README.md#design-check-post-hoc-cc_noise_checkjson-not-part-of-the-locked-analysis
[c-order]: results/study_c/README.md#is-the-h3-null-informative-post-hoc-cc_null_informativenessjson-not-part-of-the-locked-analysis
