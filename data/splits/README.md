# State families and splits

A state family is one history, kept with all its relabelings, so that equivalent problems never fall into different
splits.

`families_v1.json`: 252 state families (histories of 2–3 clues leaving 4–16 codes possible), distinct under the game's
symmetries and from every Experiment 1 starting position, each assigned to one fixed split. `manifest_v1.json`: seed,
counts and sha256. Both were committed before any confirmation run (`experiments/study_b/make_splits.py`).

| Split | Families | Used for |
|---|---|---|
| `development` | 24 | B2 battery runs for developing the analyses (not used in the B3 fits or tests) |
| `processing_calibration` | 60 | B2 reading errors and B3 fits; C-a under T0–T3 (error rates and fits); the T0 and T3 fits also set parameters of the C-c predictors |
| `confirmation` | 80 | B2 reading errors and B3 held-out comparison; C-a under T0–T3 (error rates and held-out scores); the T0 held-out scores also chose the account behind the C-c predictors |
| `reserve` | 40 | the pre-stated test of the account with two error rates (M1a) |
| `choice_calibration` | 24 | native question choice (Study B, under T0); Study C calibration under T0 and T3: the C-c predictors and the exploratory C-b look |
| `support_calibration` | 24 | Study C calibration under T0 and T3: the C-c predictors (the aid model's parameter for the aid is fitted on this split) and the exploratory C-b look |

Study C added three files, written by `experiments/study_c/draw_families.py` and
`experiments/study_c/prediction_test.py select`:

| File | Contents |
|---|---|
| `families_c_v1.json` | 120 fresh families (split `c_confirmation`) for the preregistered C-c (H3) and C-b (H4) tests, drawn as in `make_splits.py` with their own seed. None is equivalent under symmetry to a `families_v1` family or an Experiment 1 starting position, and none shares a sub-history of two or more clues with a `families_v1` family |
| `manifest_c_v1.json` | seed, counts (candidates drawn and rejected), the exclusion rules, and the sha256 of `families_v1.json` and of `families_c_v1.json` |
| `confirmation_pairs_c_v1.json` | the 360 confirmation query pairs, 3 per family, one in each stratum: (a) equal V*; (b) similar EIG, different numbers of digits; (c) predicted change near 0. Chosen by `prediction_test.py select` without outcomes. `q_simple` and `q_complex` are only field names: they are q1 and q2 of Γ, the aid's change in which query of a pair is more useful (each row's `note`; see [Study C](../../results/study_c/README.md)), oriented so that the aid model predicts Γ ≥ 0, not by how many digits each query uses |

`families_v1.json` and the three `_c_v1` files are hash-locked: their SHA-256 hashes are in
[`prereg/prediction_lock.json`](../../prereg/prediction_lock.json), which was committed and registered on OSF
(https://osf.io/a4mhn) on Nov 20, 2026, before any confirmation data were collected on the `c_confirmation` families.
They must not change.
