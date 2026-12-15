# Preregistration of Study C's tests

Hash-locked (commit ee26bef) and registered on OSF (https://osf.io/a4mhn) on Nov 20, 2026, before any confirmation data
were collected.

| File | Contents |
|---|---|
| [`analysis_plan.md`](analysis_plan.md) | hypotheses H3 and H4, data, measures, predictors, tests, stopping and exclusion rules, disclosures |
| [`prediction_lock.json`](prediction_lock.json) | the predicted Γ of every predictor for all 360 confirmation pairs, the frozen calibration, the design, and SHA-256 hashes of the analysis code, families, pairs, calibration, plan, prompts and model registry |

Both files are kept exactly as locked. They use the code's labels: the *support map* is the aid model, and the rivals
`reporting_only`, `uniform_gain` and `ideal_noise` are random replies only, equal gain and the exact reader
([Names used in the code](../README.md#names-used-in-the-code)).

`python experiments/study_c/prediction_test.py score` checks the six hashes of the analysis code
(`experiments/study_c/prediction_test.py`, `experiments/study_c/choice_shift.py`,
`experiments/study_b/usefulness_choice.py`, `mastermind/usefulness.py`, `mastermind/process_models.py`,
`mastermind/prompts.py`) and refuses to run if any of those files has changed since the lock. The other eight hashes
(two family files, the family manifest, pairs, calibration, plan, prompt-template hashes and model registry) were
checked separately before scoring, and all 14 matched (Disclosure 8 in
[`results/study_c/README.md`](../results/study_c/README.md)). The plan's "cross-study analysis" (Tests, H4) is
[Primary tests across studies](../results/README.md#primary-tests-across-studies-primary_testsjson).

The repository's [`.gitattributes`](../.gitattributes) turns off line-ending conversion, so a checkout keeps the hashed
files' exact bytes.

**Study B's confirmation plan.** [`experiments/study_b/B3_CONFIRMATION.md`](../experiments/study_b/B3_CONFIRMATION.md)
is Study B's pre-stated plan for testing the account with two error rates (M1a). It was committed in ef7e637, before
the reserve data were collected, and was not registered on OSF.
