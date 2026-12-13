# Figures

Drawn by `python experiments/make_figures.py` from the result files named in each caption. The same command runs
at the end of `experiments/reproduce_summaries.sh`.

**The set.** Four figures, for the design and the results of Studies B and C, plus one supplementary figure (Study A).

**Format.** PNG, set in Arial. The script also writes a vector PDF of each figure, which is git-ignored.

**Reproducibility.** The output is byte-identical on every run.

**Intervals.** Intervals shown only in the figures are recomputed from the records by resampling the unit of each
study: people in Study A, state families in B3 and C. Every recomputed point estimate is checked against the
result file it comes from; the script stops if one differs.

**Colors and markers.** Each entity keeps its color in every figure: people orange, models blue, the ideal player
black. One marker rule holds in every figure:
- filled: planned or inferential results;
- hollow: exploratory (post hoc) results, in the entity's color, or, in gray, models below the solve-rate rule
  (point estimates only).

Figure 3 shows one model only, so its series are blue and two grays. Series within a panel differ in marker shape or
are labeled by row, so the figures read in grayscale. Zero and reference lines are dark enough to print; a dashed
line marks the ideal player's value. The palette passes the color-vision-deficiency checks on white.

## Figure 1 (`fig1_overview`): design

**One task, three studies and a preregistered prediction test.**

**(A)** The task. Each supplied guess is followed by its feedback:
- a black peg for a right color in the right place;
- a white peg for a right color in the wrong place.

With 4 positions and 4 colors there are 256 codes, so ideal inference is exact.

**(B)** The three studies:
- Study A reproduces the human findings and the comparison of the bounded, leaky and unbounded models.
- Study B puts language models on the same positions and fits the same human models and process models.
- Study C gives one model a structured reasoning aid and tests whether the fitted process model predicts its
  effects.

**(C)** The prediction test. U is the chance that the model names the secret after seeing a query's answer. Γ is
the aid's change in the difference between two queries' usefulness. It was predicted for 360 pairs and locked
before any confirmation data were collected (OSF a4mhn).

## Figure 2 (`fig2_humans_vs_models`): people and language models (B1, B1b)

**On the planned measure, people need 1.29 more guesses after informative but complex histories than after simple
ones; Claude Haiku 5.5 and Claude Opus 5.5 need fewer, like the ideal player, and gpt-oss-120b is inconclusive.
With Study A's control (exploratory, post hoc), gpt-oss-120b shows part of people's cost and the Claude models no
detectable cost. Capable models ask more informative queries than people but rarely use people's simplest ones
(at most 5% of guesses vs. 18%).**

One row per agent.

**(A1)** The planned test: extra guesses after informative but complex (Max-EIG) histories compared with Simple
ones, the raw contrast, on the Experiment 1 starting positions: people, 286 games (44 people); each model, 1,130
games (113 positions × 10). Unsolved games count as 16. Bars: 95% intervals from resampling starting positions
within condition.
- People: 1.29 [0.29, 2.28].
- Holm p: the planned B1 test (a mixed model with a random intercept per position), Holm-corrected across B1, B3
  and H4. Claude Haiku 5.5 (−0.56 [−0.90, −0.21]) and Claude Opus 5.5 (−0.79 [−1.07, −0.51]) are reliably faster
  after Max-EIG histories: the ideal player's direction, not the human one. gpt-oss-120b (+0.23 [−0.23, 0.69]) is
  neither reliably slower nor reliably different from people (difference −1.07 [−2.16, 0.03]): inconclusive, not
  absent.
- Ideal player: a greedy maximum-EIG continuation of each position (dashed line). Max-EIG histories leave fewer
  codes, so the raw contrast credits it with 0.59 fewer guesses after them.
- Below the line are models that solve fewer than half their free-play games: raw point estimates only (hollow
  gray). The rule was set after the solve rates were seen, before any contrast. Under each name: the share of
  games solved after Simple → after Max-EIG histories. Qwen3-32B and Phi-4 are worse after complex histories mainly
  by failing to solve: the direction holds under every unsolved score, the size is not identified. OLMo-2-32B almost never solves, so its
  estimate is uninformative.

**(A2)** Exploratory (post hoc): the same contrast with Study A's control for the number of supplied guesses and the
codes they leave, chosen after the planned result was seen (hollow markers). Bars: 95% intervals, standard errors
clustered by position.
- People 2.41 [1.21, 3.61] (Study A's person-clustered interval is [1.34, 3.48]); gpt-oss-120b 0.99 [0.50, 1.49],
  0.41 [0.19, 0.98] of people's effect; Claude Haiku 5.5 0.05 [−0.24, 0.33]; Claude Opus 5.5 −0.10 [−0.28, 0.09].
- Ideal player (dashed line): −0.19 [−0.48, 0.10]. A player that ignores the supplied history scores 0.14
  [−0.13, 0.41].
- Models below the rule are not shown: their controlled size depends on the score given to an unsolved game.

**(B)** Guesses to solve after Max-EIG histories that leave exactly one possible code. People played 46 such games
and each model 190. The ideal player needs 1 (dashed line).

**(C)** The human (bounded) model on free play: its AIC advantage over the unbounded (ideal-observer) model, per
decision, with converged fits (primary).
- Dots: the 39 people (Study A, converged fits). The bar marks their median, 1.49.
- Models that pass the solve-rate rule: the pooled fit, with a 95% interval from 200 resamples of games. All
  three (0.16–0.36) fall below almost every person.
- With converged fits the bounded model has the lowest AIC for all three models, but its edge over the leaky
  (noisy-inference) model is not reliable for gpt-oss-120b and Claude Haiku 5.5. With the paper's greedy search the
  unbounded model fits gpt-oss-120b and Claude Haiku 5.5 best.
- Claude Opus 5.5's margin depends on the representation cache: 0.16 per decision with the main rebuilt cache
  (plotted), 0.03 with an independently rebuilt second cache (the authors' cache is unreleased).
- Only models that pass the solve-rate rule were fitted; the ideal player is not a fitted agent (n/a).

**(D)** Share of free-play guesses that use a single color, people's simplest query: people's Experiment 3 games
(390), 100 games per model, and the ideal player on all 256 secrets.
- People 18%; every model at most 5% (OLMo-2-32B 4.8%).
- After the first guess (post hoc): people 15%, every model at most 5%.
- People also use one color for 45% of their first guesses. Models' first guesses largely copy the prompt's example
  codes (1122, 1234; [Study B, Departures, item 15](../study_b/README.md#departures-from-the-plan)), so first guesses
  are not compared.
- Capable models' queries are also more informative than people's: EIG relative to the best query 0.85–0.94
  (gpt-oss-120b, Claude Haiku 5.5, Claude Opus 5.5) vs. 0.65.

*Sources:* `primary_tests.json`, `study_b/b1_summary.json`, `study_b/b1_controlled.json`,
`study_b/b1_query_structure.json` (post hoc, descriptive), `study_b/b1b_<model>_T0_converged.json`,
`study_b/b1b_<model>_T0.json` (greedy search), `study_b/b1b_claude-opus-5-5_T0_cache_seed_converged.json` and
`study_a/e3_fits_converged/`.

## Figure 3 (`fig3_evidence_use`): how Qwen3-32B uses evidence, and what the aid changes (B2/B3, C-a)

**Qwen3-32B's evidence use is noisy and errs mostly by ruling out codes that are still possible; no structured
account is reliably better than plain noise. The structured aid did not make it more exact: no error rate falls
reliably, and the fitted noise rose.**

**(A)** Error rates of the candidate judgments under the standard prompt, by number of clues, on the
processing-calibration and confirmation families:
- a still-possible code ruled out;
- a near miss kept (a code ruled out only by the newest clue);
- a far miss kept.

95% intervals from 10,000 resamples of families. With one clue every ruled-out code is a near miss, so far misses
start at two clues.

**(B)** Held-out log likelihood of each process model minus exact inference with reporting noise (M0), on the 80
held-out families.
- 95% intervals from 2,000 resamples of families. Noisy evidence use beats exact inference: M2s − M0 = 429
  [333, 515].
- Printed: the binding planned B3 test, M2s minus the better unstructured rival (M1): +4.5 [−1.2, 10.9], Holm p 0.21.
  No structured account is reliably better than plain noise.
- M1, M2c and M2s are almost identical. At Qwen3's fitted values, data simulated from M2c are recovered as M2c only
  0.12 of the time (planned models only; M1 0.94, M2s 0.98), so there M2c cannot be distinguished from M1.
- M1a (hollow) was added after the planned comparison and is exploratory.

**(C)** Change in each rate with the structured aid (T3), against the standard prompt (T0) and against the
length-matched prompt (T1), on 140 families.
- 95% intervals from 10,000 paired resamples of families; intervals are unadjusted.
- Upper group: clue-checking errors (higher is worse). Lower group: naming a code (a named code that is still
  possible: higher is better; a reply cut off at the cap: higher is worse).
- T0's probe test codes are a separate random draw from T1–T3's, with the same number of possible, near-miss and
  far-miss codes per probe; T1–T3 share identical codes. The family bootstrap resamples whole families, so the
  T3 − T0 intervals include this variation; T3 − T1 is item-matched and shows the same pattern.

**(D)** The fitted noise of evidence use (ν in M2s) under each prompt: 0.42 under the standard prompt, 0.52 with the
aid.
- 95% intervals from 1,000 resamples of families per prompt.
- The paired difference between the aid and the standard prompt is printed. Against the length-matched prompt it is
  +0.08 [0.01, 0.16], against the generic check +0.06 [0.00, 0.19].

*Sources:* `study_b/process_fits/qwen3-32b_error_profile_T0.json`, `qwen3-32b_T0.json`,
`qwen3-32b_T0_intervals.json`, `primary_tests.json`, `study_b/process_recovery_fitted_qwen3-32b_T0_summary.json` and
`study_c/ca_aid_effects.json`.

## Figure 4 (`fig4_prediction_test`): the preregistered tests (C-c, C-b; 360 pairs, 120 fresh families)

**Neither preregistered test is supported. The support map does not predict how the aid changes each question's
usefulness, nor order the pairs by that change as well as a predictor of the planned strength would (post hoc check),
and the model's own choices show no sign of following those changes; with Γ measured this unreliably, a modest link
cannot be excluded.**

**(A)** Calibration of the support map.
- The pairs are split into four equal bins by predicted Γ.
- Each point shows the bin's mean predicted Γ and its mean observed Γ, with 95% intervals from 2,000 resamples of
  families.
- The diagonal marks perfect prediction. The slope over all 360 pairs is printed.
- The locked predictions were nearly flat (post hoc check, `study_c/cc_null_informativeness.json`): the SD of the
  support map's predictions is 0.0026, and that of the difficulty, reporting-only and ideal + noise rivals
  0.0003–0.0018 (uniform gain predicts Γ = 0), against an observed Γ SD of 0.072 (`study_c/cc_noise_check.json`).
- Post hoc r: the correlation of predicted and observed Γ over the 360 pairs, with a 95% interval from 10,000
  resamples of families. A predictor at the planned smallest effect would show about +0.23 (power 0.98 for this
  check).

**(B)** H3: the family-level mean squared prediction error of each rival minus that of the support map.
- 95% intervals from 10,000 resamples of families.
- Every point estimate favors the rival, and no difference is reliable (all four Holm p = 1.00); the analysis plan
  anticipated this outcome.
- Realized power was about 0.50 (post hoc design check), not the planned 0.864.

**(C)** H4: the shift in the model's choice of q1 (aid minus standard, in logits) against observed Γ.
- The least-squares line has a 95% band from 2,000 resamples of families.
- The preregistered slope and its interval are printed.
- Γ is measured with low reliability: split-half r 0.17 [0.03, 0.30] over the 360 pairs, 0.30 [0.06, 0.46] after
  Spearman–Brown (post hoc family-bootstrap intervals). A modest link cannot be excluded.
- Choices are zero-shot (no feedback).

*Sources:* `study_c/cc_score.json`, `study_c/cb_choice_shift_c_confirmation.json`,
`study_c/cc_null_informativeness.json`, `study_c/cc_noise_check.json`, `study_c/cc_usefulness_descriptives.json`
(post hoc, descriptive) and `prereg/prediction_lock.json`.

## Figure S1 (`figS1_human_reproduction`): Study A

**Experiments 1 and 3 reproduce. The bounded model is the better fit for most people and, in total, predicts held-out
people better than either rival; its margin over the leaky model is smaller than reported.**

**(A)** Experiment 1: guesses after the supplied history, by history type.
- People: solved games, with 95% intervals from 10,000 resamples of people.
- Black: the ideal player (greedy maximum EIG).

**(B)** Experiment 3: for each person, the AIC of the leaky and of the unbounded model minus that of the bounded
model (converged fits, 39 people). Bars and labels mark the means. The bounded model is the better fit for 33
people. The authors' representation cache is unreleased, so it was rebuilt; with an independently rebuilt second
cache the count is 29 and the mean margin over the leaky model 22.8.

**(C)** Predicting new people: the bounded model's held-out log likelihood minus each rival's.
- Each person is predicted from the other 38 people's median parameters.
- 95% intervals from resampling people.

*Sources:* `study_a/e1_reproduction.json`, `study_a/e3_fits_converged/`,
`study_a/e3_model_comparison_converged.json`, `study_a/e3_cache_seed_converged.json` and
`study_a/e3_heldout_converged.json`.
