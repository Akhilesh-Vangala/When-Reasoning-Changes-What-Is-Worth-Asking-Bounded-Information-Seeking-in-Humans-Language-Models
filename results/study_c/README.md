# Study C: the structured reasoning aid (Qwen3-32B)

Does a structured reasoning aid make Qwen3-32B read clues more exactly (C-a)? Can a model of its reading predict which
questions the aid makes more useful (C-c, H3)? Do its own choices follow that change (C-b, H4)?

- **Numbers.** Every number is read from the file named in its section: the JSON summaries and, for counts of replies,
  the JSONL records, except the checks marked as unsaved. `bash experiments/reproduce_summaries.sh` regenerates the
  summaries from the saved records and fits. The scripts are listed in
  [`experiments/study_c/README.md`](../../experiments/study_c/README.md).
- **Preregistration.** The two confirmation tests (C-c and C-b) were preregistered. The analysis plan and the
  prediction lock (`prereg/prediction_lock.json`, SHA-256 `582604d8…b0406`) were hash-locked (commit ee26bef) and
  registered on OSF (https://osf.io/a4mhn) on Nov 20, 2026, before any confirmation data were collected.
  `prediction_test.py score` checks the six locked code hashes before scoring. All 14 locked hashes (code, families,
  pairs, calibration, plan, prompts and model registry) were also checked against the files before scoring, and all
  matched.
- **"The plan"** means the preregistered analysis plan, [`prereg/analysis_plan.md`](../../prereg/analysis_plan.md).
- **Terms and labels** are defined in [Names used in the code](../../README.md#names-used-in-the-code). The plan and
  the code call the aid model the *support map*.

**Conditions.** The templates are in `mastermind/prompts.py`, and their hashes are frozen in
`configs/prompt_freeze_v1.json`. Every condition may write out its working before answering, and every reply is capped
at 6,144 tokens.
- **T0** the standard prompt.
- **T1** a length-matched neutral paragraph.
- **T2** the generic instruction "Reason carefully and check your work before you answer". This is an extra control.
- **T3** the structured aid. For every candidate and every clue: count the right-position digits, count the shared
  digits, take white = shared − black, and keep a code only if both counts match.

**Scope.** "Reasoning" in the project's title means this prompted aid (T3), not a model's built-in thinking mode. Study
C's conclusions are limited to Qwen3-32B with thinking off; the thinking-mode arm (T4) was frozen but not run
(Disclosure 1).

## Summary

- **C-a: the aid did not make reading more exact.**
  - No error rate on single clues or on multi-clue histories falls reliably.
  - The share of random reading rises (ν of the symmetric rules, M2s, 0.42 → 0.52, +0.10 [0.03, 0.17]).
  - When an aided reply finishes, it names a still-possible code more often (0.24 → 0.34), but far more replies are cut
    off (5% → 19%).
  - The generic "check your work" prompt does at least as well.
  - Intervals are unadjusted. T0's test codes were a separate random draw from T1–T3's (Disclosure 10).
- **C-c (H3, preregistered): not supported.**
  - The aid model predicts the change in usefulness (Γ) no better than any of the four simpler predictors (all Holm p =
    1.00). Every point estimate favors the simpler predictor; no difference is reliable. The plan anticipated this
    outcome.
  - The locked predictions were nearly flat.
  - Γ varies across pairs beyond sampling noise: split-half reliability 0.17 [0.03, 0.30] on the 360 confirmation pairs
    (post hoc interval; 0.30 after Spearman–Brown), and a true SD of about 0.04 (design check, a point estimate). No
    predictor anticipates how. Γ contrasts T3 with T0 only, so no placebo (T1 versus T0) Γ was measured.
- **C-b (H4, preregistered): not supported.** Qwen3's own question choices show no sign of shifting toward the queries
  the aid makes more useful (slope −0.63 [−2.50, 1.32]). Γ is measured with low reliability (split-half 0.17; 0.30
  after Spearman–Brown), so a modest link cannot be excluded. Choices are zero-shot (no feedback).
- **Design check (post hoc).**
  - Γ was noisier, and its true spread smaller, than the power analysis assumed.
  - At the planned smallest effect the realized design had power of about 0.50, not 0.864.
- **Is the H3 null informative? (post hoc)** Yes, about order. No predictor orders the pairs by the aid's effect as
  well as a predictor of the planned strength would (aid model: r = −0.10 [−0.25, 0.06]). A predictor of the planned
  strength would show about +0.23, and this check had power 0.98 to detect it.
- **Usefulness level (post hoc, descriptive).** On the confirmation pairs Qwen3 names the secret after a query's answer
  with probability 0.060 under T0 and 0.067 under T3, against 0.59 for an exact reasoner that names a possible code and
  0.17 for an exact reasoner that ignores the answer. Its named code is still possible in about 10% of replies. A
  candidate reason the process models could not predict Γ (post hoc, interpretive): they describe checking listed
  codes, but usefulness requires naming one.

## C-a: how the aid changes clue reading (`ca_aid_effects.json`)

**Data.** The probe battery of B2 ran under T0–T3 on the same 140 families: 60 processing-calibration and 80
confirmation families, 4 samples per item.
- **T0's test codes are a separate random draw.** T1–T3 used identical test codes. The T0 run also covered the
  development families, which come first in the family file, so one shared random stream drew different codes for the
  other families: 0 of the 140 families have the same test codes under T0 as under T1–T3 (battery records in
  [`results/study_b/battery/`](../study_b/battery/)). Every probe has the same number of still-possible, near-miss and
  far-miss codes in every condition, and the identification probes list no codes, so their items are the same in every
  condition.
- The family bootstrap resamples whole families, so the T3 − T0 intervals include this variation. T3 − T1 and T3 − T2
  are item-matched and show the same pattern: no error rate falls reliably, and ν rises.

**Error rates.** Intervals: 10,000 paired family-bootstrap resamples, with the same families in every condition. They
are not adjusted for multiplicity (21 contrasts: 7 measures × 3 comparisons).
- *False exclusion:* a still-possible code called ruled out.
- *False retention:* a ruled-out code called possible. Near misses are ruled out only by the newest clue.
- *Identification:* the share of finished replies whose named code is still possible.

| Measure | T0 | T1 | T2 | T3 | T3 − T0 | T3 − T1 |
|---|---|---|---|---|---|---|
| False exclusion, multi-clue | 0.569 | 0.542 | 0.576 | 0.604 | +0.035 [−0.014, 0.083] | +0.062 [0.017, 0.107] |
| False exclusion, single clue | 0.323 | 0.329 | 0.321 | 0.330 | +0.007 [−0.019, 0.034] | +0.001 [−0.027, 0.030] |
| False retention, near miss, multi-clue | 0.245 | 0.235 | 0.182 | 0.245 | −0.000 [−0.036, 0.037] | +0.010 [−0.023, 0.044] |
| False retention, far miss, multi-clue | 0.134 | 0.139 | 0.082 | 0.138 | +0.004 [−0.021, 0.027] | −0.000 [−0.027, 0.026] |
| False retention, near miss, single clue | 0.125 | 0.133 | 0.107 | 0.184 | +0.058 [0.041, 0.077] | +0.051 [0.033, 0.069] |
| Identification (finished replies) | 0.238 | 0.230 | 0.309 | 0.338 | +0.099 [0.048, 0.150] | +0.108 [0.055, 0.161] |
| Identification replies unfinished | 0.048 | 0.052 | 0.082 | 0.186 | +0.138 [0.098, 0.177] | +0.134 [0.098, 0.171] |

- **Clue checking does not improve.** No error rate falls reliably under the aid. Near misses on single clues are kept
  more often, and against the length-matched control multi-clue false exclusions rise.
- **Identification improves, but only partly.** It improves on finished replies, but the aid also leaves 14 more
  percentage points of replies unfinished. Counting those as failures (identification × (1 − unfinished), from the same
  rates), the share of all replies that name a still-possible code is:

  | T0 | T1 | T2 | T3 |
  |---|---|---|---|
  | 0.227 | 0.218 | 0.284 | 0.275 |

- **Against the generic prompt (T3 − T2)**, the aid keeps more ruled-out codes:
  - near miss, multi-clue: +0.063 [0.032, 0.095];
  - far miss, multi-clue: +0.057 [0.033, 0.079];
  - near miss, single clue: +0.077 [0.061, 0.094].

  It identifies no better (+0.028 [−0.025, 0.081]) and leaves more replies unfinished (+0.104 [0.064, 0.143]).

**Parameters of the accounts.** The same accounts were fitted in every condition. Intervals come from 1,000 paired
family resamples, with the same family draws in every condition.

| Parameter | T0 | T1 | T2 | T3 | T3 − T0 | T3 − T1 |
|---|---|---|---|---|---|---|
| M2s ν (share of random reading) | 0.416 | 0.441 | 0.458 | 0.516 | +0.101 [0.035, 0.167] | +0.076 [0.008, 0.157] |
| M2s ζ (share of random replies) | 0.111 | 0.099 | 0.025 | 0.047 | −0.064 [−0.160, 0.033] | −0.052 [−0.153, 0.045] |
| M1 ν | 0.424 | 0.446 | 0.465 | 0.525 | +0.100 [0.036, 0.163] | +0.078 [0.020, 0.131] |
| M1a ν_x (rules out a possible code) | 0.276 | 0.289 | 0.310 | 0.312 | +0.036 [−0.010, 0.080] | +0.024 [−0.021, 0.068] |
| M1a ν_r (keeps a ruled-out code) | 0.067 | 0.075 | 0.073 | 0.097 | +0.029 [−0.008, 0.064] | +0.022 [−0.009, 0.057] |

- **The aid raises the share of random reading.** It raises ν by 0.10 against the standard prompt, and by 0.08 and 0.06
  against the length-matched and generic prompts (M2s T3 − T2 +0.058 [0.001, 0.191]). The share of random replies does
  not change reliably.
- **The best account barely changes.** By AIC it is M2s under T0, T2 and T3, and M1 under T1. On held-out families it
  is M2s under T0–T2 and M2c under T3. Under T3, M2c and M1 have the same held-out likelihood to 0.1, because α sits at
  its lower limit (`qwen3-32b_T*.json` in [`results/study_b/process_fits/`](../study_b/process_fits/)).
- **M3 uses the corrected likelihood in every condition.** In T1–T3 this is the stored fit. A refit of M3 with the
  corrected likelihood reproduced the stored T1–T3 fits, and the 563 resamples refitted before the check was stopped,
  to within 10⁻¹² in log likelihood (an unsaved check).

## Reply cap (`cap_pilot_qwen3-32b_cap15000.json`)

**How often replies were cut off.** At the 6,144-token cap of every Study B run, 25.2% of aided (T3) and 9.8% of
standard (T0) usefulness replies were cut off on the calibration families (`cc_calibration.json`).

**The pilot.** It redrew 200 cut-off T3 replies and 60 cut-off T0 replies at 15,000 tokens, with identical prompts.
- Of the redraws that ran past 6,144 tokens, 16 of 69 (T3) and 0 of 5 (T0) finished by 15,000.
- None of those named a still-possible code.

**Decision.** The cap stayed at 6,144, and unfinished replies count as naming nothing. Each condition's share of
unfinished replies enters the model-based predictions.

**The discarded first run.** A first run of the pilot was discarded because of the client-timeout problem (see
Disclosures).

## C-c: does the aid model predict the change in usefulness? (`cc_score.json`; H3, preregistered)

**Design** (fixed before the lock; `prereg/analysis_plan.md`).
- 120 fresh families: none equivalent under symmetry to an earlier family, and none sharing a pair of clues with one.
- 360 pairs, one per stratum per family, chosen without outcomes:
  - (a) equal V*;
  - (b) similar EIG, different numbers of digits;
  - (c) predicted change near 0.
- 2,713 answer branches with 8 samples each; 8 choices per pair and condition.

**Predictors** (fitted on calibration data only and frozen in the lock; see the Predictors section of
[`prereg/analysis_plan.md`](../../prereg/analysis_plan.md)). Each predicts Γ for every pair. The model-based ones
include each condition's calibration share of unfinished replies.
- **Aid model (primary; `support_map`):** the symmetric rules (M2s) at their T0 parameters, plus one parameter δ for
  the aid, fitted on the identification answers under T3 on the support-calibration families. δ = −0.148, with log
  likelihood −6044.6 against −6058.0 at δ = 0 (`support_map` in `cc_calibration.json`). A negative δ moves clue weights
  away from the exact constraint, so the locked predictions already encoded that the aid makes reading noisier, as C-a
  found.
- **Secondary:** M2s with the parameters fitted to the T0 and T3 probe batteries (C-a). **Exploratory:** the same with
  M1a.
- **Simpler predictors** (the plan's rivals):
  - *difficulty regression* (`difficulty_regression`): ridge regression of each query's observed change in usefulness
    (T3 − T0) on V*, EIG, codes remaining, clues, distinct digits and predicted baseline usefulness. The penalty,
    chosen by leave-one-family-out cross-validation, is λ = 1,000 (`cc_calibration.json`);
  - *random replies only* (`reporting_only`): the aid changes only the share of random replies;
  - *equal gain* (`uniform_gain`): the aid changes every query's usefulness by the same amount, so Γ = 0;
  - *exact reader* (`ideal_noise`): an exact reader whose share of random replies differs between conditions.

**Collection.**
- 49,168 replies (43,408 usefulness, 5,760 choice), all collected.
- 360 of 360 pairs scored, with no missing branches.
- Unfinished usefulness replies: T0 8.2%, T3 24.4% (calibration 9.8%, 25.2%). Every unparsed reply is one that reached
  the cap.

**Measure.** Usefulness U(q) is the probability that the model names the secret after seeing q's answer, (1/K) Σ_a
P(named code ∈ S_a). Here K is the number of codes still possible before q, a runs over the answers q can give (its
branches), and S_a is the set of codes still possible after answer a. The aid's effect on a pair is Γ =
[U(q1,T3) − U(q2,T3)] − [U(q1,T0) − U(q2,T0)]. Pairs are oriented so that the aid model predicts Γ ≥ 0.

**Observed Γ:** mean +0.0015, SD 0.072. The locked noise estimate is 0.058; see the design check for why it reads low.

**Primary test.** Family-level mean squared prediction error (MSPE) of the aid model against each simpler predictor:
MSPE(simpler) − MSPE(aid model), with 10,000 family-bootstrap resamples and Holm across the four. H3 holds only if the
aid model beats all four.

| Simpler predictor | MSPE(simpler) − MSPE(aid model) | 95% CI | One-sided p | Holm p | Families favoring the aid model |
|---|---|---|---|---|---|
| difficulty regression | −0.000059 | [−0.000171, 0.000041] | 0.87 | 1.00 | 52 / 120 |
| random replies only | −0.000016 | [−0.000043, 0.000010] | 0.88 | 1.00 | 53 / 120 |
| equal gain (Γ = 0) | −0.000043 | [−0.000129, 0.000037] | 0.85 | 1.00 | 55 / 120 |
| exact reader | −0.000042 | [−0.000129, 0.000038] | 0.84 | 1.00 | 55 / 120 |

**H3 is not supported.** Positive values would favor the aid model; every point estimate favors the simpler predictor.
The secondary predictor (M2s fitted to the T0 and T3 batteries) and the exploratory one (M1a) do not beat any of the
four either: every difference favors the simpler predictor (one-sided p 0.89–0.97, unadjusted, as the plan specifies;
`secondary_vs_rivals` in `cc_score.json`).

**Also reported** (as planned):

| Predictor | MSPE | Noise-corrected | Bias | Calibration slope [95% CI] | Sign accuracy, largest quarter of effects |
|---|---|---|---|---|---|
| aid model (primary) | 0.00524 | 0.00188 | +0.0011 | −2.86 [−7.15, 1.52] | 0.54 |
| M2s fitted to the batteries (secondary) | 0.00526 | 0.00190 | +0.0017 | −2.34 [−5.71, 0.86] | 0.51 |
| M1a fitted to the batteries (exploratory) | 0.00541 | 0.00204 | +0.0053 | −0.37 [−1.23, 0.47] | 0.46 |
| difficulty regression | 0.00518 | 0.00182 | −0.0016 | +3.06 [−1.25, 7.71] | 0.54 |
| random replies only | 0.00522 | 0.00186 | +0.0003 | −4.39 [−10.68, 2.16] | 0.49 |
| equal gain | 0.00520 | 0.00184 | −0.0015 | (constant) | (constant) |
| exact reader | 0.00520 | 0.00184 | −0.0015 | −2.36 [−23.3, 19.2] | 0.07 |

Calibration-slope intervals come from 2,000 family resamples. The largest quarter of effects is the 98 pairs whose
|Γ| is at or above its 75th percentile.

- **The aid model predicted almost no change.** Its mean |Γ̂| (Γ̂: a predictor's predicted Γ) is 0.004 in stratum (a),
  0.003 in (b) and 0.0001 in (c) (`prereg/prediction_lock.json`); the SD of its predictions is 0.0026
  (`cc_null_informativeness.json`).
- **The aid does change usefulness, unpredictably.** Γ varies across pairs beyond sampling noise: its split-half
  reliability is 0.17 [0.03, 0.30] (post hoc interval; Post hoc descriptives below), and its true SD is about 0.04
  (design check below, a point estimate). But no calibration slope is reliably positive. Sign accuracy on the largest
  effects is at chance. The exact reader, like equal gain, predicts Γ ≈ 0, so its signs are mostly 0.
- **What Γ can show.** Γ contrasts T3 with T0 only. No placebo Γ (T1 versus T0) was measured, so the variation is shown
  for switching to the aid prompt, not for the aid's content in particular.
- **By stratum.** Mean Γ is −0.004 in (a), −0.002 in (b) and +0.011 in (c). In (a) and (b) every simpler predictor has
  a lower MSPE than the aid model; in (c) the five differ by less than 0.00002.
- **Reversals.** In 18.6% [14.4%, 23.1%] of pairs the aid reverses which query is more useful. This rate is raw and
  includes sampling noise.

The plan expected this outcome. Calibration had shown that the process models do not predict baseline usefulness across
queries and that Γ is measured with low reliability. The design was sized so that a null would be informative (but see
the design check, and the post hoc ordering check after it).

**A candidate reason (post hoc, interpretive).** The process models describe how the model checks codes that are listed
for it, as in the probe battery. Usefulness instead requires the model to name a code itself, and Qwen3 rarely names
one that is still possible. On the confirmation pairs it names the secret with probability 0.060 under T0 and 0.067
under T3, against 0.59 for an exact reasoner that names a possible code and 0.17 for an exact reasoner that ignores the
answer (Post hoc descriptives below). A model of checking listed codes may therefore miss the step that limits
usefulness. This reading was formed after the results were known. It is not tested here and changes no preregistered
result.

## C-b: do the model's own choices follow the change in usefulness? (`cb_choice_shift_c_confirmation.json`; H4, preregistered)

**Choices.** The choice prompt carries the same guidance as its condition, so the model chooses under the aid. Choices
are zero-shot: each is a fresh call, with no feedback.
- Parsed: T0 2,818 of 2,880, T3 2,720 of 2,880. Every unparsed reply reached the cap. No pair was dropped.
- P(choose q1), where q1 is the query that the aid model predicted the aid to favor: 0.475 under T0, 0.452 under T3.
  The mean shift is −0.10 logit, slightly away from the predicted query.

**Test.** The OLS slope of the choice shift (Δ logit P(choose q1), with 0.5 added to the counts) on measured Γ,
one-sided, with 10,000 family-bootstrap resamples. **Slope −0.63 [−2.50, 1.32], p = 0.75; H4 is not supported.**
- Rank correlation: about 0.
- Split-half reliability of measured Γ: 0.17 (post hoc interval [0.03, 0.30]; Post hoc descriptives below), or 0.30
  after the Spearman–Brown correction. Γ is measured with low reliability, so a modest link cannot be excluded. The
  slope corrected for it is −2.13, still negative.
- Slope on the aid model's Γ̂ (secondary): 5.3 [−51.1, 62.5], p = 0.44.
- The exploratory look on the calibration pairs before the lock showed the same thing: slope 0.06 [−3.08, 3.49]
  (`cb_choice_shift_support_calibration+choice_calibration.json`).

## Design check (post hoc; `cc_noise_check.json`; not part of the locked analysis)

**Why Γ is noisy.** Usefulness is (1/K) Σ_a p_a, where p_a is the share of a branch's samples that name a code in that
branch. So Γ's sampling noise grows with Σ_a p_a(1 − p_a) / (n K²).

**The locked estimate of that noise runs low.** It resamples a branch's n samples, a plug-in estimate that understates
the variance by (n − 1)/n: 25% at the 4 calibration samples, 12.5% at the 8 confirmation samples.

| | Calibration (96 pairs, 4 samples) | Confirmation (360 pairs, 8 samples) |
|---|---|---|
| Noise SD, locked estimator | 0.066 | 0.058 |
| Noise SD, corrected by n/(n − 1) | 0.076 | 0.062 |
| True SD of Γ, locked estimator | 0.052 | 0.043 |
| True SD of Γ, corrected | 0.036 | 0.037 |
| Mean p_a(1 − p_a) per branch | 0.047 | 0.059 |
| Mean K (codes remaining) | 7.21 | 6.83 |

The calibration column re-runs the locked estimator with its own resampling. `cc_calibration.json`, which the power
analysis used, has 0.065 and 0.053; the two differ only by resampling noise.

**What this changed.**
- The power analysis assumed a true SD of 0.053 and, at 8 samples, a noise SD of 0.046.
- With the bias corrected, Γ's true spread is about 0.037 on both sets of families.
- The fresh families were also noisier per sample: per-branch hit rates sit closer to one half (mean p_a(1 − p_a) 0.059
  against 0.047), and the families have slightly fewer codes. That brought the noise SD to 0.062 rather than the 0.054
  that the corrected calibration value projects.
- Rerunning the planned power simulation at these values gives **power 0.50** for the planned smallest effect (a
  predictor explaining 20% of Γ's true variance), not 0.864.
- So the confirmation is less sensitive than planned. Even so, all four H3 point estimates favor the simpler
  predictors, and the H4 slope is negative.
- The noise-corrected MSPE above uses the locked noise estimate, as the locked code fixes.

## Is the H3 null informative? (post hoc; `cc_null_informativeness.json`; not part of the locked analysis)

From the saved records (`experiments/study_c/null_informativeness.py`). The script checks that its Γ equals the locked
output. Intervals: 10,000 family resamples.

**Do the locked predictions order the pairs by Γ at all?** H3's test scores the size of the errors, so a predictor that
orders pairs correctly but predicts changes that are too small could still lose. This check asks only about order: the
correlation between each predictor's locked Γ̂ and measured Γ. A predictor at the plan's smallest effect (one that
explains 20% of Γ's true variance) would show r ≈ +0.23 here, because measured Γ has reliability 0.26 (true over
observed variance, from the corrected values of the design check; split-half with Spearman–Brown gives 0.30). Simulated
with the realized noise, this check detects such a predictor with probability 0.98 (one-sided, α = 0.0125 as in the
plan).

| Predictor | r with measured Γ | Within strata |
|---|---|---|
| aid model (primary) | −0.10 [−0.25, 0.06] | −0.05 [−0.21, 0.12] |
| M2s fitted to the batteries (secondary) | −0.11 [−0.25, 0.05] | −0.07 [−0.21, 0.09] |
| M1a fitted to the batteries (exploratory) | −0.05 [−0.16, 0.07] | −0.01 [−0.12, 0.11] |
| difficulty regression | +0.08 [−0.04, 0.19] | +0.06 [−0.05, 0.18] |
| random replies only | −0.11 [−0.26, 0.06] | −0.06 [−0.22, 0.12] |
| exact reader | −0.01 [−0.11, 0.09] | −0.00 [−0.10, 0.10] |

Equal gain predicts 0 for every pair, so it has no order. **No predictor orders the pairs by the aid's effect as well
as a predictor of the planned strength would.** Every upper bound is below the +0.23 that a predictor of the planned
strength would show. So the null of H3 is informative about order, even though the MSPE test itself had power of only
about 0.50.

## Post hoc descriptives (`cc_usefulness_descriptives.json`; not part of the locked analysis)

From the saved records (`experiments/study_c/usefulness_descriptives.py`), read with the locked helpers of
`prediction_test.py`. Added after the preregistered results were scored; descriptive, and it changes no preregistered
result. The script checks that its split-half correlations equal those in both `cb_choice_shift` files.

**How reliably Γ is measured.** As in `choice_shift.py`, Γ is computed separately from the first and the second half of
every branch's samples, and the two are correlated across pairs. The halves have independent sampling noise, so a
positive correlation means that Γ varies across pairs beyond sampling noise. Intervals: 10,000 family resamples (the
pairs of a family are resampled together).

| | Confirmation (360 pairs, 120 families, 8 samples) | Calibration (96 pairs, 48 families, 4 samples) |
|---|---|---|
| Split-half r | 0.174 [0.032, 0.300] | 0.111 [−0.122, 0.338] |
| After Spearman–Brown | 0.296 [0.061, 0.461] | 0.200 [−0.277, 0.505] |
| Share of resamples with r ≤ 0 | 0.008 | 0.170 |

- On the confirmation pairs the interval excludes 0: Γ varies across pairs beyond sampling noise, but it is measured
  with low reliability.
- On the smaller calibration set the interval includes 0.
- The design check's true SD of Γ (about 0.04) is a point estimate; this interval is the evidence that the variation is
  not zero.

**How useful the queries are to the model.** U of every query (two per pair), by split and condition. Unfinished
replies count as naming nothing. References:
- an exact reasoner that names a uniformly drawn possible code after the answer: mean V* = m/K, where m is the number
  of answers q can give;
- an exact reasoner that ignores the answer: mean 1/K;
- a uniformly drawn code: 1/256.

| | Confirmation T0 | Confirmation T3 | Calibration T0 | Calibration T3 |
|---|---|---|---|---|
| Queries | 720 | 720 | 192 | 192 |
| Replies (all branches) | 21,704 | 21,704 | 3,044 | 3,044 |
| Mean U | 0.0600 | 0.0668 | 0.0478 | 0.0479 |
| Median U | 0.0312 | 0.0417 | 0.0335 | 0.0312 |
| Share of queries with U = 0 | 0.242 | 0.225 | 0.401 | 0.411 |
| Share of replies naming a still-possible code | 0.096 | 0.107 | 0.083 | 0.087 |
| Exact reasoner (mean V*) | 0.5905 | 0.5905 | 0.5974 | 0.5974 |
| Exact reasoner ignoring the answer (mean 1/K) | 0.1700 | 0.1700 | 0.1645 | 0.1645 |
| Uniformly drawn code (1/256) | 0.0039 | 0.0039 | 0.0039 | 0.0039 |

- On the confirmation pairs Qwen3 names the secret after a query's answer with probability 0.060 under T0 and 0.067
  under T3. An exact reasoner that names a possible code would reach 0.59, and one that ignores the answer 0.17.
- Its named code is still possible in about 10% of replies.
- Γ is a difference between such small values of U. The C-c section gives a candidate reason, labeled interpretive.

## Disclosures and departures from the plan

1. **Conditions.** T2 (generic check) is an extra control, reported as secondary. A thinking-mode arm (T4) was designed
   and its template hashes were frozen with the others (`configs/prompt_freeze_v1.json`), but it was not run. Prompt
   paraphrases were not run. C-c and C-b compare T3 with T0 only, so no placebo Γ (T1 versus T0) was measured.
2. **Families.** C-a ran on the old confirmation families, so C-c used fresh families (disclosed before the lock).
3. **Client timeout.** The language-model client first timed out at 600 s and retried silently, which redrew long
   replies until a short one finished.
   - The first cap-pilot run was discarded for this reason (disclosed before the lock).
   - Every Study C run used the corrected client, which waits up to 4 hours for a reply and retries a failed call up to
     4 times, logging each retry (the SDK's own retries are off).
   - The confirmation jobs logged no retry (an unsaved check of the job logs). The plan allows up to 3 retries for
     transport errors, while the client's loop allows 4; none occurred.
4. **How the confirmation was run.**
   - It ran in parts: T3 in 6 jobs and T0 in 4, each with a disjoint share of the calls, so no reply was requested
     twice.
   - One run per condition then read every reply from the cache and wrote the record file. It ran with no model server,
     so a missing reply would have stopped it.
5. **Stale docstrings in locked files.** These files are hash-locked, so their docstrings were not corrected.
   - The docstring of the locked `choice_shift.py` shows `--cap 15000` in its example. The confirmatory run used the
     locked 6,144 cap (`cap` in its output file).
   - `prediction_test.py` (lines 35–39) shows `--cap 15000` in all five example commands and `--samples 16` in the
     `lock` example. The calibration ran at the 6,144 cap (`cap` in `cc_calibration.json`), and the lock fixed the
     6,144 cap and 8 samples per branch (`design` in `prereg/prediction_lock.json`).
   - `experiments/study_b/usefulness_choice.py` (lines 3–5) says the Study C outputs are kept with Study C, not in this
     repository. They are in this repository, in [`results/study_b/usefulness_choice/`](../study_b/usefulness_choice/).
6. **The exploratory choice-shift file in the lock commit came from a draft of `choice_shift.py`.** The data are
   unchanged (hashes in `cc_calibration.json`) and so is the slope. Regenerated with the locked script, its interval
   moves from [−3.04, 3.49] to [−3.08, 3.49] and its p from 0.478 to 0.481. The confirmatory output is reproduced
   exactly on every run.
7. **Design check.** The design check above is post hoc and labeled so. It changes no preregistered result.
8. **Hash check.** The plan says `score` checks the hashes in the lock; the locked code checks only the six code
   hashes. The other eight (families, pairs, calibration, plan, prompts, model registry) were checked separately before
   scoring, and all 14 matched.
9. **Ordering check.** The section "Is the H3 null informative?" was written after the results were known. It is post
   hoc and changes no preregistered result.
10. **T0's probe test codes (C-a).** T0's test codes are a separate random draw from those of T1–T3, which are
    identical to each other. The T0 run also covered the development families, which come first in the family file, so
    one shared random stream drew different codes: 0 of the 140 families have the same test codes under T0 as under
    T1–T3. Every probe has the same number of still-possible, near-miss and far-miss codes in every condition.
    - The family bootstrap resamples whole families, so the T3 − T0 intervals include this variation. T3 − T1 and T3 −
      T2 are item-matched and show the same pattern.
    - The secondary and exploratory C-c predictors use parameters fitted to the T0 and to the T3 battery, so they
      inherit this difference. They were not refitted.
11. **Post hoc descriptives.** The section "Post hoc descriptives" and the candidate reason in C-c were added after the
    results were known. They are post hoc (the candidate reason is interpretive) and change no preregistered result.
