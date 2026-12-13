# When Reasoning Changes What Is Worth Asking

**Bounded Information Seeking in Humans and Language Models**

Akhilesh Vangala, Sanvi Jagtap, Lucas Yao, Lam Tran Bach (New York University, 2026).
Preregistration (Study C): [osf.io/a4mhn](https://osf.io/a4mhn).

![One task, three studies and a preregistered prediction test](results/figures/fig1_overview.png)

*All studies use 4-position, 4-color Mastermind (256 codes), where ideal Bayesian inference is exact
([Figure 1](results/figures/README.md#figure-1-fig1_overview-design)).*

## In brief

Cheyette et al. (2025) found that people playing Mastermind trade informativity for interpretability; we asked whether
language models do too, and whether measures of how a model uses evidence predict how a reasoning aid changes which
questions are worth asking. **People** need more guesses after informative but complex histories than after simple
ones, and the bounded-representation model is the better fit for most of them. Simulated with people's fitted
parameters (post hoc), the bounded model produces at most part of their Experiment 1 effect, and its use of simple
queries is matched by the noisy-inference model (Study A). **Language models:** on the planned measure, the models
that solve at least half their games show no reliable human-like cost (Claude Haiku 5.5 and Claude Opus 5.5 go the
ideal player's way; gpt-oss-120b is inconclusive and shows part of people's cost in an exploratory analysis), and they
ask more informative queries than people but rarely use people's simplest, single-color queries (Study B). **The
aid:** the model studied in depth, Qwen3-32B, uses evidence noisily (Study B); a structured reasoning aid did not make
its evidence use more exact. Switching to the aid did change which of two questions was more useful to the model,
beyond sampling noise (post hoc; no placebo prompt was compared), but in a preregistered test a model fitted to its
evidence use predicted these changes no better than four baselines, and post hoc, no predictor ordered the pairs by
the aid's effect as well as a predictor of the planned strength would (Study C).

## Start here

| If you want to … | Go to |
|---|---|
| read the findings of each study, every number traced to its file | [Study A](results/study_a/README.md) · [Study B](results/study_b/README.md) · [Study C](results/study_c/README.md) |
| see the primary tests across studies (Holm) and how the result files are named | [results/README.md](results/README.md) |
| read the preregistration | [prereg/](prereg/README.md) · [OSF a4mhn](https://osf.io/a4mhn) |
| see the figures and their captions | [results/figures/](results/figures/README.md) |
| read the code for each study | [Study A](experiments/study_a/README.md) · [Study B](experiments/study_b/README.md) · [Study C](experiments/study_c/README.md) · core package [mastermind/](mastermind/) |
| see the cluster jobs behind the model runs and fits | [experiments/hpc/](experiments/hpc/README.md) |
| reproduce every summary and figure | [Reproduce and verify](#reproduce-and-verify) |

## The project end to end

Every step of the three studies, in order, with the section that reports it and its limits.

| Study | Step | Reported in |
|---|---|---|
| **A** People | Use the released Mastermind data from three experiments | [Behavior][a-beh] |
| | Reproduce: people solve faster after simpler guesses | [Behavior][a-beh] (E1) |
| | Reproduce: people choose simpler, less informative queries | [Behavior][a-beh] (E2). Limit: descriptive only, 33 of 40 people's data released; the published coefficients reproduce |
| | Compare the bounded model with the noisy-inference and ideal-observer accounts | [Model comparison](results/study_a/README.md#model-comparison-e3-solved-games-per-participant): the ranking reproduces; margin over leaky 27.8 vs. the published 72.3 |
| | Check that the fitted models produce people's Experiment 1 effect (post hoc) | [Fitted models on the E1 positions](results/study_a/README.md#post-hoc-the-fitted-models-on-the-experiment-1-positions-e1_simulation_convergedjson): the bounded model shows no reliable effect with converged fits, and part of it with the paper's search |
| | Check that the fitted models play as people do in free play (post hoc) | [Fitted models in free play](results/study_a/README.md#post-hoc-the-fitted-models-in-free-play-e3_simulation_convergedjson): with converged fits the leaky and bounded models use simple queries about as often as people; the unbounded model almost never does |
| **B** Language models | Select and run models across capabilities | [Models](results/study_b/README.md#models): four open-weight, two proprietary |
| | Continue games from the participants' positions, after informative but complex and after simpler guesses | [B1][b-b1] |
| | Play full games, each guess scored against the best available query (EIG and V*) | [B1][b-b1], free play |
| | Test whether models play better after simpler guesses, as people do | [B1][b-b1] (planned) and [B1, exploratory][b-b1x] |
| | Test whether they prefer interpretable queries, as people do | [B1][b-b1], free play of every model. Limit: the Experiment 2-style choice only for Qwen3-32B ([Study B, Departures, item 14](results/study_b/README.md#departures-from-the-plan)) |
| | Describe how these patterns change with capability | [B1, exploratory][b-b1x]. Limit: descriptive only; six models that differ in family, size and reasoning setting |
| | Fit the human models to model play and compare them by AIC | [B1b][b-b1b]. Limit: only the three models that pass the solve-rate rule; converged fits primary ([Study B, Departures, items 1–2](results/study_b/README.md#departures-from-the-plan)) |
| | Compare the fitted parameters with people's | [B1b][b-b1b]. Limit: for gpt-oss and Haiku the parameters sit at their limits, so the comparison rests on ΔAIC per decision |
| | Probe one model in depth: which codes are still possible? | [B2][b-b23] (Qwen3-32B) |
| | Compare exact-inference, noisy-evidence and representational-approximation accounts of its answers | [B3][b-b23], with the product-rule check and errors by number of clues |
| | Check parameter and model recovery | [B3][b-b23]: at Qwen3's fitted values M2c cannot be distinguished from M1 |
| **C** Reasoning aid | Build a structured aid that checks candidate codes against each clue step by step | [Study C](results/study_c/README.md), Conditions (T3) |
| | Compare it with standard and length-matched prompts; measure how it changes evidence use | [C-a][c-ca] |
| | Measure usefulness: the chance that the model names the secret after a question's answer | [C-c][c-cc] (Measure); its level in [Post hoc descriptives](results/study_c/README.md#post-hoc-descriptives-cc_usefulness_descriptivesjson-not-part-of-the-locked-analysis) |
| | Predict how the aid changes each question's usefulness on held-out states, against difficulty baselines (preregistered) | [C-c][c-cc] (H3, not supported). Limit: realized power about 0.50, not the planned 0.864 ([post hoc](results/study_c/README.md#design-check-post-hoc-cc_noise_checkjson-not-part-of-the-locked-analysis)) |
| | Test whether the model's own choices shift toward the questions the aid makes more useful (preregistered) | [C-b][c-cb] (H4, not supported; choices are zero-shot) |

## Terms

- **The paper:** Cheyette et al. (2025), whose data, models and fitting procedure Study A reproduces
  ([References](#references)); its model-comparison values come from the author-hosted version.
- **Experiments 1–3 (E1–E3):** the paper's experiments. E1: people continue games from supplied starting positions
  (Simple or Max-EIG histories); E2: forced choice between a simpler and a more informative guess; E3: free play,
  10 games per person, to which the human models are fitted.
- **Analysis labels.** Study B: **B1**, the human signature effect (games continued from the E1 positions, and free
  play); **B1b**, the human models fitted to model free play; **B2**, the probe battery (which codes are still
  possible?); **B3**, process models of the battery answers. Study C: **C-a**, how the aid changes evidence use;
  **C-c**, whether the support map predicts the aid's change in usefulness (hypothesis **H3**); **C-b**, whether the
  model's own choices follow that change (**H4**).
- **Codes:** the four colors are written as digits 1–4 in the prompts and the code; a code such as 1122 has 4
  positions.
- **EIG** (expected information gain): how much a query's feedback is expected to reduce uncertainty about the secret, in bits (the standard measure of a question's value; Rothe et al., 2018).
- **V\***: the chance that an exact reasoner names the secret right after a query's answer (m/K: the query's m distinct answers among the K codes still possible).
- **Ideal observer vs. ideal player:** the ideal observer is exact Bayesian inference (Study A's unbounded model); the ideal player is a greedy player that always asks the maximum-EIG query (B1's reference).
- **Unbounded, leaky and bounded models** (Study A, from Cheyette et al.): *unbounded*, exact belief updating; *leaky*, noisy belief updating (noisy inference); *bounded*, noisy updating that reads each clue through simple grammar-based approximations (the bounded-representation model).
- **Representation cache:** the bounded model's precomputed grammar-based approximations of each clue. The authors' cache is unreleased, so it was rebuilt ([data/model_cache/](data/model_cache/README.md)).
- **Paper's search vs. converged fits:** the human models are fitted with the paper's greedy search (the reproduction) and with a procedure that reaches the maximum likelihood (converged fits, primary).
- **Simple vs. Max-EIG histories:** Experiment 1 starting positions whose supplied guesses use few colors and are easy to interpret (Simple) or maximize EIG (Max-EIG: informative but complex).
- **Solve-rate rule:** inferential B1 results and B1b only for models that solve at least half of their 100 free-play games (set after the solve rates were seen, before any contrast was run).
- **ΔAIC per decision:** one model's AIC advantage over another divided by the number of guesses fitted, so that people and models with different amounts of data can be compared.
- **Depth model:** Qwen3-32B, the one model studied in depth (B2, B3 and Study C).
- **Process models** (B3): M0 exact inference with reporting noise; M1 noisy evidence use (noise ν); M2c and M2s representational approximations (conservative, the human-style one, and symmetric); M3 forgetting clues.
- **Usefulness U:** the chance that the model names the secret right after seeing a query's answer, measured from its replies.
- **Γ:** the aid's change in which query of a pair is more useful, [U(q1, T3) − U(q2, T3)] − [U(q1, T0) − U(q2, T0)]; the **support map**, H3's primary predictor, is M2s at its T0 parameters plus one parameter for the aid.
- **T0–T3:** prompt conditions: standard, length-matched control, generic "check your work", structured aid. "Reasoning" in the title means this prompted aid (T3), not a model's built-in thinking mode.
- **Primary tests:** B1, B3 and C-b (H4), Holm-corrected together ([results/README.md](results/README.md#primary-tests-across-studies-primary_testsjson)); H3 has its own preregistered Holm correction across four rivals.
- **Status labels:** *planned*: set out in the project's design before the runs (not part of this repository; each study README lists the departures from it); *pre-stated*: committed to this repository before the data were collected, not registered on OSF (the M1a confirmation in B3); *preregistered*: hash-locked and registered on OSF before any confirmation data were collected; *exploratory (post hoc)*: chosen after results were seen; *descriptive*: no test.

## Main findings

- **Study A (people):** Experiments 1 and 3 reproduce, Experiment 2 descriptively; the bounded model is the better fit for 33 of 39 people, with a smaller margin over the leaky model than published, and the results depend modestly on the rebuilt representation cache. [Study A](results/study_a/README.md#summary)
- **Study A, post hoc:** simulated on the Experiment 1 positions, the fitted bounded model shows no reliable effect with converged fits (−0.09 [−0.42, 0.24] guesses, against people's 1.29 [0.29, 2.28]) and part of it with the paper's search (0.51 [0.05, 0.97]); the exact and noisy models are faster after Max-EIG histories, as the ideal player is. In free play, with converged fits, the leaky and bounded models use single-color queries about as often as people after the first guess (0.153 and 0.131 vs. 0.149) and the unbounded model almost never does (0.016); with the paper's search no model comes close. [Fitted models on the E1 positions](results/study_a/README.md#post-hoc-the-fitted-models-on-the-experiment-1-positions-e1_simulation_convergedjson), [in free play](results/study_a/README.md#post-hoc-the-fitted-models-in-free-play-e3_simulation_convergedjson)
- **B1, planned (primary):** people need 1.29 [0.29, 2.28] more guesses after Max-EIG than after Simple histories; Haiku and Opus are faster, like the ideal player (Holm-significant), and gpt-oss-120b is inconclusive. [B1][b-b1]
- **B1, exploratory (post hoc):** with Study A's control, gpt-oss-120b shows part of people's cost (0.41 [0.19, 0.98] of it) and the Claude models no detectable cost. [B1, exploratory][b-b1x]
- **Queries (descriptive):** capable models ask more informative queries than people but rarely use people's simplest, single-color queries (at most 5% of guesses vs. 18%). [Free play][b-b1]
- **B1b (planned; outside the Holm family):** fitted to the free play of the three models that pass the solve-rate rule, the bounded model's advantage over the unbounded model is far smaller than in people (0.16–0.36 vs. people's median 1.49 per decision with converged fits; with the paper's search the unbounded model fits gpt-oss and Haiku best; Opus's margin depends on the representation cache). [B1b][b-b1b]
- **B2/B3 (Qwen3-32B):** its evidence use is noisy, mostly ruling out codes that are still possible; no structured account is reliably better than plain noise (planned test, Holm p 0.21). [B2 and B3][b-b23]
- **C-a (planned contrasts; intervals unadjusted):** the structured aid did not make evidence use more exact: the fitted noise rose (ν 0.42 → 0.52); finished replies named a still-possible code more often, but more replies were cut off at the reply cap. [C-a][c-ca]
- **C-c and C-b (H3, H4; preregistered): not supported.** Γ, the aid's change in which query of a pair is more useful, varies beyond sampling noise (split-half reliability 0.17 [0.03, 0.30], post hoc; T3 against T0, with no placebo prompt), but the support map predicted it no better than any of four rivals (all Holm p = 1.00), and no predictor orders the pairs by Γ as well as a predictor of the planned strength would (post hoc); Qwen3's own choices show no sign of following Γ, though a modest link cannot be excluded. [C-c][c-cc], [C-b][c-cb]

## Repository layout

```
mastermind/          core package: game engine and ideal observer, human models, process models,
                     usefulness, prompts, language-model client, symmetry utilities
experiments/
  study_a/           human reproduction, representation cache, model fits, recovery, simulations of the fitted models
  study_b/           screening, games (B1), human models fitted to model play (B1b), query structure,
                     probe battery (B2), process models (B3), native question choice
  study_c/           aid effects (C-a), reply-cap pilot, fresh families, prediction test (C-c), choice shift (C-b), post hoc checks
  primary_tests.py   Holm correction across the primary tests of the three studies
  make_figures.py    this project's figures, from the saved results (results/figures/)
  hpc/               SLURM job scripts and the list of cluster runs
  reproduce_summaries.sh   regenerates every summary and figure from the saved records and fits
prereg/              Study C analysis plan and prediction lock
configs/             model registry, model selection and prompt-template hashes
data/
  stimuli/           the Experiment 1 starting positions, derived from the human data
  splits/            state families and their fixed splits
  model_cache/       rebuilt representation caches for the bounded model
  human/             where to put the human data (not redistributed; see its README)
results/             outputs of every script and the write-up of each study
```

Study C's probe-battery, process-fit, usefulness and choice records sit under `results/study_b/`: Study B's scripts
write them there, and the hash-locked analysis code reads the process fits and the usefulness and choice records at
those paths.

## Setup

```
python3.14 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # API key, only needed for the Claude models; .env is git-ignored
```

Python 3.14 with the versions pinned in `requirements.txt`. The human data are not redistributed: download them as
[data/human/README.md](data/human/README.md) says. The open-weight models were served with vLLM on a GPU cluster, and
the cache search, per-person fits, recoveries and bootstrap refits ran there as CPU array jobs
([experiments/hpc/](experiments/hpc/README.md)); the Claude runs, the summaries and the figures run on a laptop.

## Reproduce and verify

With the human data in `data/human/` (Study A, the B1 summaries and the figures read them):

```
bash experiments/reproduce_summaries.sh     # every summary and figure; no model calls, no refits (about 2 minutes)
git status --short                          # prints nothing: every output is byte-identical
```

- The script regenerates every summary and figure computed from the saved records and fits. Not regenerated, because they are its inputs: the model-run records and screening summaries; the reply-cap pilot; the representation caches and the state-family splits; every fit, refit and bootstrap resample, including the product-rule check; the simulations of the fitted human models (`results/study_a/e1_simulation*.csv` and `e3_simulation*.csv`; `simulate_e1.py run`, `simulate_e3.py run`); the reply-time audit (`results/study_b/b1/qwen3-32b_rerun_audit.json`); and Study C's calibration, power analysis and lock. Their commands are in [experiments/hpc/README.md](experiments/hpc/README.md). The full model replies (the reply cache) are not in the repository; records keep the parsed answer and the last 300 characters of each reply.
- It uses `.venv/bin/python` (set `PY=python` to use another interpreter). The figures are byte-identical with Arial and the pinned packages installed.
- Its Study C step, `python experiments/study_c/prediction_test.py score`, first checks the hashes of the six locked code files and stops if any has changed since the lock ([prereg/](prereg/README.md)).

The human models are fitted two ways, both reported: the paper's greedy search (the reproduction) and converged fits
(primary; rules in `mastermind/human_models.py`). The per-person fits ran as cluster array jobs; for one participant:

```
python experiments/study_a/fit_human_models.py fit --participant 0                          # paper's procedure
python experiments/study_a/fit_human_models.py fit --participant 0 --procedure converged    # converged fits
```

## License

The code is released under the [MIT License](LICENSE). The human data (Cheyette et al., OSF `vjrqu`) are linked, not
redistributed, and are not covered by this license ([data/human/README.md](data/human/README.md)).

## References

- Cheyette, S. J., Callaway, F., Bramley, N. R., Nelson, J. D., & Tenenbaum, J. B. (2025). Representational constraints shape human information-seeking. *PsyArXiv*. https://doi.org/10.31234/osf.io/w4b3y_v1
- Cheyette, S. J., Callaway, F., Bramley, N. R., Nelson, J. D., & Tenenbaum, J. B. (2025). Human active learning rationally trades off informativity and interpretability. Author-hosted version, accessed October 16, 2026. https://samcheyette.com/papers/cheyette_information_seeking_2025.pdf (the source of the paper's model-comparison values: mean ΔAIC 82.5 and 72.3, 37 of 39 people; the PsyArXiv preprint does not report them)
- Cheyette, S. J., Callaway, F., Bramley, N. R., Nelson, J. D., & Tenenbaum, J. B. Experiment data and model code released with the preprint above. OSF project `vjrqu`. https://osf.io/vjrqu
- Rothe, A., Lake, B. M., & Gureckis, T. M. (2018). Do people ask good questions? *Computational Brain & Behavior, 1*, 69–89.

[a-beh]: results/study_a/README.md#behavior
[b-b1]: results/study_b/README.md#b1-the-human-signature-effect-b1_summaryjson
[b-b1x]: results/study_b/README.md#b1-exploratory-the-effect-with-study-as-controls-b1_controlledjson
[b-b1b]: results/study_b/README.md#b1b-the-human-models-fitted-to-model-free-play-b1b_model_t0_convergedjson
[b-b23]: results/study_b/README.md#b2-and-b3-how-the-depth-model-uses-evidence-qwen3-32b-t0
[c-ca]: results/study_c/README.md#c-a-how-the-aid-changes-evidence-use-ca_aid_effectsjson
[c-cc]: results/study_c/README.md#c-c-does-the-support-map-predict-how-the-aid-changes-usefulness-cc_scorejson-h3-preregistered
[c-cb]: results/study_c/README.md#c-b-do-the-models-own-choices-follow-the-change-in-usefulness-cb_choice_shift_c_confirmationjson-h4-preregistered
