# Study A: people

Reproduction of the human findings and the model comparison of Cheyette et al. (2025), "the paper" below, from their
released data (OSF `vjrqu`; Experiments 1 to 3, here E1 to E3).

- **Numbers.** Every result is read from the JSON file named in its row. `bash experiments/reproduce_summaries.sh`
  regenerates these files from the saved fits; the scripts are listed in
  [`experiments/study_a/README.md`](../../experiments/study_a/README.md).
- **Published values.** The paper's values, sample sizes and search settings come from the PsyArXiv preprint and the
  released code. The model-comparison values (mean ΔAIC 82.5 and 72.3; 37 of 39 people) appear only in the
  author-hosted version ([References](../../README.md#references)).
- **Terms.** Defined in [Names used in the code](../../README.md#names-used-in-the-code).

## Summary

The three human models are the **unbounded** model (exact reading of clues, the ideal observer), the **leaky** model
(exact reading with noise) and the **bounded** model (noisy reading through simple approximate rules). Their parameters
(`mastermind/human_models.py`) are:

- ε, noise in reading each clue (leaky, bounded);
- α, the weight of a rule's simplicity against its accuracy (bounded);
- λ, the weight of a query's chance of being the secret;
- τ, the choice temperature.

Converged fits are the primary results; the published search is the reproduction
([Model comparison](#model-comparison-e3-solved-games-per-participant)). Every number in this summary is repeated from
a row below, which names its file.

- **E1: reproduces.** People need more guesses after Max-EIG (informative but complex) histories than after Simple ones
  (the paper's regression, Simple minus Max-EIG with initial entropy as a covariate): B = −2.31, t(283) = −5.92 (paper
  −2.29, −5.89).
- **E3 behavior: reproduces.** Solve rate 0.864 (paper 0.86) and 7.72 guesses to solve (paper 7.5), from the same 39
  cleaned participants; the gap in guesses is listed under Discrepancies, item 1.
- **E2: descriptive only, on the 33 of 40 people whose data were released.** The published coefficients reproduce: easy
  choices become more common over the session (logit slope 0.136 per game; paper 0.14) and predict solving (logit slope
  1.79; paper 1.79).
- **Model comparison (converged fits, primary): the ranking reproduces; the margin over the leaky model is smaller.**
  The bounded model is the better fit for 33 of 39 people (34 with the published search, which gives the paper's 37
  when unsolved games are included). The unbounded model is never the best in-sample fit. The mean ΔAIC over the leaky
  model is 27.8, against the paper's 72.3, and 16.1 with wider parameter limits.
- **Held-out people (converged fits, primary).** The bounded model predicts new people better than the leaky model (402
  [110, 692] in total log likelihood); with the published search the interval includes 0. Person by person, it predicts
  best for only 20 of 39 (leaky 13, unbounded 6).
- **Main caveat (sensitivity): the bounded model's rules are rebuilt.** The authors' precomputed rules (the
  representation cache) are unreleased, so this repository rebuilt them from the paper's Methods
  ([`build_cache.py`](../../experiments/study_a/build_cache.py); settings the paper does not give are in each cache's
  [manifest](../../data/model_cache/README.md)). With a second, independently rebuilt cache, the converged result
  moves: the bounded / leaky / unbounded model is the better fit for 29 / 10 / 0 people instead of 33 / 6 / 0, and the
  mean ΔAIC over leaky is 22.8 instead of 27.8 (bounded AIC r = 0.996 across caches; `e3_cache_seed_converged.json`).
  The ranking holds, but the results depend modestly on the rebuilt cache. The second cache uses the same search
  settings with new seeds, so it shows only the search's randomness; how far the authors' unreleased cache differs is
  unknown and may explain part of the gap from the paper's 72.3 (Discrepancies, item 2).
- **Drift and parameter limits (sensitivity).** People change over the session: the static bounded fit explains later
  games better (+0.076 log likelihood per decision per game), and separate fits to games 1–5 and 6–10 are better for 29
  of 39 people. Many fitted parameters sit at their limits, so they are not read on their own; people and models are
  compared on ΔAIC per decision.
- **Recovery (check): the bounded and leaky models are the pair most often confused.** The converged procedure recovers
  each model for 74–87% of simulated people; 7 of 39 bounded data sets come back as leaky, and 5 of 39 leaky data sets
  as bounded.
- **The fitted models on the Experiment 1 positions (post hoc): the bounded model shows at most part of people's
  cost.** Each person's fitted models continue the positions people saw in Experiment 1. People need 1.29 [0.29, 2.28]
  more guesses after Max-EIG than after Simple histories (the raw cost). With converged fits the bounded model shows no
  reliable raw cost (−0.09 [−0.42, 0.24]); with the published search it shows part of it (0.51 [0.05, 0.97]). The
  unbounded and leaky models are faster after Max-EIG histories, as the ideal player is.
- **The fitted models in free play (post hoc): noise alone yields people's simple queries; the rules add nothing beyond
  it.** With converged fits, the leaky and bounded models use single-color queries about as often as people after the
  first guess (0.153 and 0.131; people 0.149), and the unbounded model almost never does (0.016). With the published
  search, no model comes close (at most 0.061).

## Files

The fit folders hold one `participant_NN.json` per person (39). Names without `_converged` use the published search.
Each `_converged` fit folder starts from the greedy fits of the same data (the sensitivity folders also start from the
person's primary converged fit); `e3_recovery_converged/` instead simulates from `e3_fits_converged/`, and each refit
starts from its own greedy search of the simulated data. Study B's B1b compares the language models with these people's
fits in `e3_fits[_converged]/` (and `e3_fits_cacherep2_converged/` for its cache check).

| Folder | Role | Summarized in |
|---|---|---|
| [`e3_fits_converged/`](e3_fits_converged/) | **primary**: converged fits of the three models, solved games | `e3_model_comparison_converged.json`, `e3_heldout_converged.json` |
| [`e3_fits/`](e3_fits/) | reproduction: the same fits with the published search | `e3_model_comparison.json`, `e3_heldout.json` |
| `e3_fits_with_unsolved[_converged]/` | sensitivity: the three models fitted to all games, unsolved included | `e3_model_comparison_with_unsolved[_converged].json` |
| `e3_fits_early[_converged]/`, `e3_fits_late[_converged]/` | sensitivity: the bounded model fitted to games 1–5 and 6–10 separately | `e3_game_index_halves[_converged].json` |
| `e3_fits_cacherep2[_converged]/` | sensitivity: the bounded model refitted with the independently rebuilt cache (`bounded_cache_v1_rep2`) | `e3_cache_seed[_converged].json` |
| `e3_fits_converged_wide/` | sensitivity: converged fits of the three models with wider parameter limits | `e3_model_comparison_converged_wide.json` |
| `e3_recovery[_converged]/` | recovery: each model simulates every person, and all three are refitted | `e3_recovery_summary[_converged].json` |
| `e1_simulation[_converged].csv` (files) | post hoc: each person's fitted models continue the Experiment 1 positions, one row per simulated game | `e1_simulation[_converged].json` (raw cost), `e1_simulation_controlled.json` (controlled cost) |
| `e3_simulation[_converged].csv` (files) | post hoc: each person's fitted models play that person's own Experiment 3 games, one row per simulated game | `e3_simulation[_converged].json`, `e3_simple_queries_by_game.json` (by game number) |

## Behavior

| Measure | Ours | Paper | File |
|---|---|---|---|
| E1 sample | 44 people, 393 games, 132 distinct starting positions | same | `e1_reproduction.json` |
| E1 guesses after the supplied history (solved games): Simple / Max-EIG / none | 4.74 / 6.32 / 7.15 | (figure only) | `e1_reproduction.json` |
| E1 regression as in the paper (guesses as made, all Simple and Max-EIG games): Simple minus Max-EIG; initial entropy (nats) | **B = −2.31, t(283) = −5.92; B = 0.62, t = 4.96** | B = −2.29, t(283) = −5.89; B = 0.62, t = 4.94 | `e1_reproduction.json` |
| E1 ideal continuation: Simple / Max-EIG / none | 2.49 / 1.91 / 3.68 | (not reported) | `e1_reproduction.json` |
| E1 Max-EIG histories that leave exactly one code (ideal needs 1 guess) | people need 5.41 (the 44 solved of 46 games) | (not reported) | `e1_reproduction.json` |
| E1 Max-EIG minus Simple, unsolved = 16, clustered by person | 1.29 [0.29, 2.29] | | `e1_reproduction.json` |
| … controlling for supplied guesses and log2 codes remaining | **2.41 [1.34, 3.48]** | | `e1_reproduction.json` |
| E2 (descriptive only; 33 of 40 people released; the regressions of the authors' R script) | easy choices rise from 0.39 (game 1) to 0.69 (game 10) (logit slope per game 0.136 [0.092, 0.180]); easy choices predict solving (logit slope 1.79 [0.95, 2.63]) and fewer guesses (−3.84 [−5.15, −2.52]) | slope per game 0.14; solving 1.79; fewer guesses (no coefficient given) | `e2_descriptive.json` |
| E3 sample after cleaning | 39 people, 390 games | 39 | `e3_reproduction.json` |
| E3 solve rate | 0.864 | 0.86 | `e3_reproduction.json` |
| E3 guesses to solve | **7.72** (SD 3.16) | **7.5** | `e3_reproduction.json` |
| Ideal (greedy Max-EIG), all 256 secrets | 3.56 (max 4) | 3.6 | `e3_reproduction.json` |
| Random-query benchmark | 4.81 (SD 1.26, max 12) | 4.8 (SD 1.0, max 7) | `e3_reproduction.json` |
| Uncertainty before guesses 1–8 (log2 codes still possible, mean over games, 0 once solved) | 8.0, 5.51, 3.39, 1.84, 1.16, 0.57, 0.27, 0.12 | (figure only) | `e3_reproduction.json` |
| Information per guess (bits, mean) | 1.61 | | `e3_reproduction.json` |
| Guesses still possible given earlier feedback | 0.31 | | `e3_reproduction.json` |
| Guesses using 1 / 2 / 3 / 4 colors: people vs. ideal player | 0.18 / 0.21 / 0.42 / 0.18 vs. 0.004 / 0.25 / 0.66 / 0.08 | | `e3_reproduction.json` |
| First guesses using a single color | 0.45 | | `e3_reproduction.json` |

E2: the two regressions are the ones in the authors' `Experiments/E2/mainAnalyses.R` (OSF release): choosing the easy
guess on game number (logistic, every forced choice), and solving on the share of easy choices in a game (logistic, one
row per game). Our intervals are clustered by person; the paper gives plain GLM tests. The result stays descriptive,
since only 33 of the 40 people's data are released.

## Model comparison (E3, solved games, per participant)

The three models are fitted to each person's free-play guesses in two ways, and both are reported:

- **Published search** (the paper's greedy stochastic search; `greedy` in the code): the reproduction.
- **Converged fits** (primary; `converged` in the code): the published search often stops before the maximum. With it,
  9 of 39 leaky fits have a lower log likelihood than the unbounded model nested in them, which cannot happen at the
  maximum. The converged procedure keeps the same models, likelihood and parameter limits, starts from the
  greedy-search fit and from nested and other fixed starting points, and polishes each start with bounded Nelder-Mead
  until a rerun gains less than 0.01. Its rules are written in `mastermind/human_models.py` and were committed before
  any converged fit was run. Converged fits are never below the greedy fit they start from (checked for every file).
  Average gain in log likelihood over the greedy search: unbounded 2.3, leaky 41.9, bounded 14.0 per person.

| Measure | Converged (primary) | Published search | Paper | Files |
|---|---|---|---|---|
| Mean ΔAIC, bounded vs. unbounded | **128.1** | 104.6 | 82.5 | `e3_model_comparison[_converged].json` |
| Mean ΔAIC, bounded vs. leaky | **27.8** | 83.5 | 72.3 | same |
| People best fit by bounded / leaky / unbounded | **33 / 6 / 0** | 34 / 5 / 0 | 37 of 39 favor bounded | same |
| Held-out participants (each person predicted from the median parameters of the other 38): total log likelihood bounded / leaky / unbounded | **−12,036 / −12,438 / −13,283** | −13,082 / −13,429 / −13,407 | | `e3_heldout[_converged].json` |
| … bounded minus leaky (bootstrap over people, 95% CI) | **402 [110, 692]**, 26 of 39 favor bounded | 347 [−87, 726], 29 of 39 | | same |
| … bounded minus unbounded | **1,247 [794, 1,661]**, 33 of 39 | 325 [−103, 701], 28 of 39 | | same |
| … best held-out model per person, bounded / leaky / unbounded | 20 / 13 / 6 | 28 / 6 / 5 | | same |
| Game-index drift (static bounded fit, per-decision log likelihood vs. game 1–10) | +0.076 per game (SE 0.022, p = 0.0006) | +0.075 (SE 0.023, p = 0.0009) | | same |
| Sensitivity: including unsolved games | 122.7 / 36.1; best 35 / 4 / 0 | 98.4 / 90.2; best 37 / 2 / 0 | 37 of 39 | `e3_model_comparison_with_unsolved[_converged].json` |
| Sensitivity: bounded fitted to games 1–5 and 6–10 separately (8 parameters) vs. one static fit (4) | separate fits better for **29 of 39** (sign test p = 0.003); mean AIC gain 13.6, median 3.6; ε slightly lower late (median −0.02, Wilcoxon p = 0.02), which does not survive Holm correction across the 4 parameters | 21 of 39 (p = 0.75); mean 9.7, median 0.7 | | `e3_game_index_halves[_converged].json` |
| Cache seed: bounded refitted with an independently rebuilt cache | 123.1 / 22.8; best 29 / 10 / 0; bounded AIC r = 0.996 across caches; α Spearman 0.79 | 108.4 / 87.2; best 35 / 4 / 0; r = 0.986; α Spearman 0.55 | | `e3_cache_seed[_converged].json` |
| Sensitivity: wider parameter limits (τ down to 10⁻⁶, λ up to 10⁵) | 146.9 / 16.1; best 30 / 9 / 0 | | | `e3_model_comparison_converged_wide.json` |
| Recovery: each model simulates every person (their fitted parameters, same number of solved games); all three refitted | bounded 32/39 (0.82), unbounded 29/39 (0.74), leaky 34/39 (0.87); bounded data come back as leaky for 7, leaky data as bounded for 5; α Spearman 0.95 | bounded 35/39 (0.90), unbounded 29/39 (0.74), leaky 28/39 (0.72); α Spearman 0.91 | | `e3_recovery_summary[_converged].json` |

**Parameters sit at their limits.** In the converged fits the choice temperature τ is at its lower limit (10⁻³), or
within 1% of the log search range from it, for 30 of 39 bounded and 37 of 39 leaky fits, and the noise ε is near its
upper limit (0.5) for many leaky fits (median ε 0.45, τ 0.001; bounded median α 0.14). The unbounded model's τ is at
its upper limit (100) for 35 of 39 (`parameters_at_a_limit` in `e3_model_comparison_converged.json`). With wider limits
the likelihood keeps rising toward ε → 0.5 and τ → 0: each piece of feedback carries almost no evidence, and choices
are very sharp. The model ranking is stable across limits, caches and data subsets; the individual parameter values are
not interpretable on their own, so people and models are compared on ΔAIC per decision rather than on raw parameters.

**What holds and what does not.** The unbounded (ideal-observer) model is never the best in-sample fit, for any person
under either procedure or any check; held out, it predicts 6 of 39 people best (5 with the published search). The
bounded model is best for most people in every check and, with converged fits, predicts held-out people better than the
leaky model (interval above 0; with the published search the interval includes 0), but its margin over the leaky model
is well under half of the paper's (27.8 vs. 72.3) and shrinks further with wider limits (16.1). Recovery shows the same
weak spot: the converged procedure recovers each model for 74–87% of simulated people, and the bounded–leaky pair is
the one it confuses most (7 of 39 bounded data sets come back as leaky, 5 of 39 leaky data sets as bounded).

## Post hoc: the fitted models on the Experiment 1 positions (`e1_simulation[_converged].json`)

A model that fits people's choices should also produce their behavior. This check was chosen after the results above
were seen. Its measures were fixed before the first run ([`simulate_e1.py`](../../experiments/study_a/simulate_e1.py)).

Design:
- Each Experiment 3 person's fitted parameters (bounded, leaky, unbounded) continue each of the 113 Experiment 1
  positions with a supplied history (56 Simple, 57 Max-EIG), 5 times. That gives 195 games per position and model.
- The supplied guesses update the model's belief through the model's own likelihood, so the bounded model reads them
  through its approximations.
- Play follows the model's choice rule until it solves or reaches the 15-guess limit.
- Scoring is as for people in Study B's B1: guesses after the history, unsolved = 16, bootstrap over positions.
- The parameters come from other people in another experiment, so this is a prediction for the population, not a fit to
  Experiment 1.

Raw cost (Max-EIG minus Simple), in guesses (95% CI). People: **1.29 [0.29, 2.28]**; ideal player: −0.59.

| Model | Converged fits (primary) | … minus people | Published search | … minus people |
|---|---|---|---|---|
| Unbounded | −1.14 [−1.47, −0.80] | −2.43 [−3.47, −1.38] | −1.09 [−1.42, −0.77] | −2.39 [−3.43, −1.33] |
| Leaky | −0.48 [−0.79, −0.17] | −1.77 [−2.80, −0.73] | −0.73 [−1.04, −0.43] | −2.03 [−3.05, −0.97] |
| Bounded | **−0.09 [−0.42, 0.24]** | −1.38 [−2.42, −0.33] | **0.51 [0.05, 0.97]** | −0.79 [−1.86, 0.31] |

| Measure | People | Unbounded | Leaky | Bounded |
|---|---|---|---|---|
| Mean guesses after Simple / Max-EIG histories, converged fits | 5.51 / 6.81 | 5.71 / 4.57 | 7.08 / 6.60 | 7.40 / 7.31 |
| … published search | | 5.69 / 4.60 | 6.56 / 5.83 | 7.67 / 8.17 |
| Solve rate after Simple / Max-EIG histories, converged fits | 0.932 / 0.950 | 0.974 / 0.979 | 1.0 / 1.0 | 0.967 / 0.967 |
| … published search | | 0.973 / 0.982 | 0.99 / 0.99 | 0.927 / 0.916 |
| Mean guesses with one code left after a Max-EIG history (ideal player: 1), converged / published search | 5.87 | 3.22 / 3.28 | 5.48 / 4.73 | 6.32 / 7.36 |

**Controlled cost** (`e1_simulation_controlled.json`,
[`simulate_e1_controlled.py`](../../experiments/study_a/simulate_e1_controlled.py)). Max-EIG histories leave fewer codes,
which can hide a cost in the raw contrast. The regression that Study B uses for people and language models (number of
supplied guesses and log2 of the codes left held fixed) was therefore applied to the same simulated games. This was
chosen after the raw costs were known; the specification and the reading rules were fixed before the first run.
Intervals are clustered by position; differences use a paired bootstrap over positions. People: **2.41 [1.21, 3.61]**.

| Model | Converged fits (primary) | … minus people | Published search | … minus people |
|---|---|---|---|---|
| Unbounded | −0.53 [−0.77, −0.29] | −2.94 [−4.16, −1.55] | −0.57 [−0.76, −0.38] | −2.98 [−4.19, −1.65] |
| Leaky | −0.22 [−0.33, −0.10] | −2.63 [−3.77, −1.31] | −0.34 [−0.47, −0.21] | −2.75 [−3.91, −1.45] |
| Bounded | **0.19 [−0.06, 0.43]** | −2.22 [−3.41, −0.92] | **0.81 [0.22, 1.39]** | −1.61 [−2.86, −0.35] |
| Bounded minus leaky | 0.40 [0.13, 0.65] | | 1.15 [0.54, 1.71] | |

Seven alternative specifications (those of `b1_controlled.py`) keep the bounded model between 0.12 and 0.56 with
converged fits and between 0.47 and 1.17 with the published search. With converged fits, six of the seven intervals
include 0. The exception is the regression of Cheyette et al., which gives the bounded model 0.56 [0.39, 0.74] and the
leaky model 0.18 [0.08, 0.29], against people's 2.31.

**Reading.**
- **Ordering.** The bounded model, which reads complex clues through simple approximations, should be the one most
  slowed by Max-EIG histories. It has the largest cost of the three fitted models in both measures and both
  procedures, and its controlled cost is reliably above the leaky model's, as the account predicts. The exact and noisy
  models are faster after Max-EIG histories, as the ideal player is.
- **Size.**
  - With converged fits (primary), the bounded model's cost is near zero in both measures and below people's: its
    controlled cost is 0.08 [−0.03, 0.22] of theirs.
  - With the published search it shows part of people's cost. Its raw cost is not reliably below people's, but its
    controlled cost is: 0.33 [0.09, 0.73] of theirs.
  - The fitted bounded model is also slow after Simple histories (7.40 guesses against people's 5.51), so it does not
    reproduce how much easier people find Simple histories.
- **One code left.** After a Max-EIG history that leaves one code, the bounded and leaky models need about as many
  guesses as people; the exact model needs far fewer.
- **Conclusion.** Reading clues through rules moves the cost in the predicted direction, but the bounded model's better
  fit to Experiment 3 choices does not carry over to a cost of people's size in Experiment 1. Whether any cost is
  reliable depends on the fitting procedure and, with converged fits, on the regression.

## Post hoc: the fitted models in free play (`e3_simulation[_converged].json`)

The same check for Experiment 3: do the fitted models play the way the people they were fitted to play? This was chosen
after the results above were seen, and its measures were fixed before the first run
([`simulate_e3.py`](../../experiments/study_a/simulate_e3.py)).

Design:
- Each person's fitted parameters (bounded, leaky, unbounded) play that person's own 10 games, with the same secrets
  and the same 15-guess limit, 5 times. That gives 1,950 games per model.
- Scoring uses the free-play measures of Study B's B1, so people, the fitted models and the language models are
  measured by the same code.
- "Model minus people" uses a paired bootstrap over the 39 people.

Cells give converged fits (primary) / the published search.

| Measure | People | Unbounded | Leaky | Bounded |
|---|---|---|---|---|
| Share of guesses using a single color | 0.184 | 0.015 / 0.013 | 0.161 / 0.051 | 0.145 / 0.072 |
| … after the first guess | 0.149 | 0.016 / 0.014 | 0.153 / 0.048 | 0.131 / 0.061 |
| … model minus people, after the first guess (95% CI) | | −0.133 [−0.171, −0.095] / −0.135 [−0.173, −0.096] | **0.004 [−0.010, 0.017]** / −0.101 [−0.142, −0.061] | **−0.017 [−0.036, −0.000]** / −0.087 [−0.116, −0.060] |
| Single-color first guesses | 0.454 | 0.01 / 0.01 | 0.221 / 0.071 | 0.254 / 0.16 |
| EIG relative to the best query | 0.652 | 0.809 / 0.833 | 0.713 / 0.785 | 0.700 / 0.739 |
| … model minus people (95% CI), converged fits | | 0.157 [0.127, 0.184] | 0.06 [0.042, 0.079] | 0.048 [0.027, 0.069] |
| Guesses still possible given earlier feedback | 0.312 | 0.104 / 0.116 | 0.160 / 0.108 | 0.163 / 0.136 |
| Solve rate | 0.864 | 0.972 / 0.973 | 0.998 / 0.988 | 0.953 / 0.898 |
| Guesses to solve | 7.72 | 6.37 / 6.37 | 8.59 / 7.68 | 8.76 / 8.83 |

**Reading.**
- **Simple queries.**
  - With converged fits, the two models with noisy belief updating use single-color queries about as often as people
    after the first guess (leaky 0.153, bounded 0.131; people 0.149).
  - The exact model almost never does (0.016), like the language models (at most 0.051; Study B).
  - In these fits, noise alone is enough to produce people's simple queries. The bounded model does not produce them
    more than the leaky model does.
  - With the published search, every model uses them far less often than people (at most 0.061).
- **Informativeness.** Every fitted model asks more informative queries than people, and fewer guesses that are still
  possible.
- **Together with the Experiment 1 check.** With converged fits, the noisy models reproduce people's use of simple
  queries but no fitted model reproduces the size of their cost in Experiment 1. Neither result picks out the bounded model
  over the leaky one, the pair that recovery also confuses (Model comparison).

## Post hoc: simple queries over the ten games (`e3_simple_queries_by_game.json`)

The sections above compare averages over the session. This descriptive count asks whether people come to use simple
queries with practice, as Cheyette et al. report. It was chosen after the results above were seen. It uses the same 39
people and the saved simulations of the previous section, and runs no new simulation
([`simple_queries_by_game.py`](../../experiments/study_a/simple_queries_by_game.py)). Shares are of all guesses in the
games with that number, pooled over people; intervals are from a bootstrap over people.

| | Game 1 | Game 5 | Game 10 | Games 6–10 minus 1–5 (95% CI) | First guess single-color, game 1 → 10 | Opened with three different single-color guesses, game 1 → 10 |
|---|---|---|---|---|---|---|
| People | 0.097 | 0.199 | 0.233 | 0.057 [0.024, 0.097] | 0.154 → 0.590 | 0.026 → 0.385 |
| Bounded, converged fits | 0.145 | 0.137 | 0.136 | 0.000 [−0.011, 0.011] | 0.256 → 0.226 | 0.036 → 0.026 |
| Leaky, converged fits | 0.161 | 0.163 | 0.167 | −0.002 [−0.013, 0.007] | 0.241 → 0.215 | 0.036 → 0.015 |
| Unbounded, converged fits | 0.018 | 0.021 | 0.010 | −0.006 [−0.012, 0.000] | 0.010 → 0.010 | 0.000 → 0.000 |
| Bounded, published search | 0.074 | 0.077 | 0.074 | −0.004 [−0.010, 0.003] | 0.164 → 0.149 | 0.015 → 0.031 |
| Leaky, published search | 0.052 | 0.059 | 0.045 | −0.001 [−0.007, 0.004] | 0.077 → 0.046 | 0.010 → 0.005 |
| Unbounded, published search | 0.012 | 0.025 | 0.009 | −0.005 [−0.011, 0.000] | 0.005 → 0.015 | 0.000 → 0.000 |

**Reading.**
- **People's single-color queries grow with practice:** 0.10 of guesses in the first game, 0.23 in the tenth. The share is
  higher in the second half of the session for 25 of 39 people and lower for 11.
- **The fitted models stay level.** They have one set of parameters per person and no memory between games, so they
  cannot learn. The converged leaky and bounded models match people's average, not its growth. This fits the early–late
  check above, where separate parameters for the two halves fit better for 29 of 39 people.
- **Difference from the published count.** The author-hosted manuscript reports that the strategy of opening with three
  single-color guesses rose from 11% to 51%. Counted as three different single-color codes in the first three guesses,
  the released data give 3% and 38%. The released scripts do not define the count.

## Discrepancies from the paper

1. **E3 guesses to solve:** 7.72 vs. the paper's 7.5, from the same cleaned 39 participants.
2. **The published search does not reach the maximum likelihood** for many people (above). With it, our ΔAIC values are
   104.6 / 83.5 (paper 82.5 / 72.3) and 34 of 39 favor bounded (37 with unsolved games, as in the paper). Our
   implementation of that search (one parameter changed at a time, several starting points, stop after 100 proposals
   without a gain of 1) also stops after 3,000 likelihood evaluations in total, shared by its starting points; the
   paper gives no such cap. It binds for 9 of 39 bounded fits (4 of 39 with unsolved games; `evaluation_cap_reached` in
   `e3_model_comparison[_with_unsolved].json`). With converged fits the advantage over unbounded grows (128.1) and over
   leaky shrinks (27.8). Remaining differences from the paper may also come from search choices the paper does not
   specify for the cache (chain settings, proposal correction, size cap; recorded in the cache manifest), since the
   authors' cache is unreleased.
3. **People change over the session.** Later games fit the static model better, and with converged fits separate
   early/late parameters improve the fit for 29 of 39 people. The static model is the paper's and is kept as the
   summary, with this caveat.
4. **Random-query benchmark:** mean matches; the spread does not. No simple rule reproduces SD 1.0 and max 7 (without
   repeats: 4.74 / 1.11 / 10; possible codes only: 3.78 / 0.78 / 6).
5. **E1 analysis:** our pipeline is Python. The authors' E1 R script calls `mm_plot` (line 63) before defining it (line
   109); we did not use it.
