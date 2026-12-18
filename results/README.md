# Results

Outputs of the scripts in `experiments/`, one folder per study.

| Read | For |
|---|---|
| [`study_a/README.md`](study_a/README.md) | the reproduction of the human findings and the comparison of the human models |
| [`study_b/README.md`](study_b/README.md) | the language models: cost, free play, model fit, clue reading, question choice |
| [`study_c/README.md`](study_c/README.md) | the reasoning aid and the preregistered tests |
| [Primary tests](#primary-tests-across-studies-primary_testsjson) (below) | Holm's correction across the studies |
| [`figures/README.md`](figures/README.md) | figures and captions |

Every number in these write-ups is traced to its file. Terms and labels are defined in
[Names used in the code](../README.md#names-used-in-the-code).

`bash experiments/reproduce_summaries.sh` regenerates every summary and figure computed from the saved records and
fits. The outputs of the model runs (screening, cap pilot) and of the fits and refits are its inputs, not its outputs;
their commands are listed in [`experiments/hpc/README.md`](../experiments/hpc/README.md).

## What is where

| Folder | Contents |
|---|---|
| `study_a/` | Experiment 1–3 reproduction summaries; per-participant fits of the three human models (`e3_fits*/`), recovery (`e3_recovery*/`), the fitted models' simulations of the Experiment 1 positions (`e1_simulation*`) and of free play (`e3_simulation*`; both post hoc) and their summaries |
| `study_b/screening/` | screening of the candidate models (records and summaries) |
| `study_b/b1/` | B1: game records, one file per model, task and condition |
| `study_b/*.json` | summaries: raw cost and free play (`b1_summary.json`), controlled cost (`b1_controlled.json`; post hoc), free-play query structure with and without first guesses (`b1_query_structure.json`; post hoc, descriptive), model fit (`b1b_<model>_T0*.json`) and recovery of the accounts of clue reading (`process_recovery*_summary.json`) |
| `study_b/b1b/` | B1b: fits of the human models to free play: pooled, 10 blocks and 200 resamples per model; summaries in `b1b_<model>_T0*.json` |
| `study_b/battery/` | B2: probe records (Qwen3-32B, T0) |
| `study_b/process_fits/` | B3: fits of the accounts of clue reading, family-bootstrap resamples, intervals, reading errors, product-rule check and the test of two error rates (M1a) |
| `study_b/process_recovery*/` | B3: recovery replicates (planned design; at the fitted values) |
| `study_b/usefulness_choice/`, `study_b/native_choice/` | Native question choice: records and analysis. Usefulness and choice records under T0 and T3 for Study C, on the calibration families and on the confirmation pairs (`*_c_confirmation*`) |
| `study_b/battery/*_T[123]_*`, `study_b/process_fits/*_T[123]*` | Study C's other prompts: probe records, fits and family-bootstrap resamples |
| `study_c/` | C-a aid effects (`ca_aid_effects.json`); reply-cap pilot; C-c calibration (`cc_calibration.json`), power analysis (`cc_power.json`) and preregistered score (`cc_score.json`); C-b choice shift on the confirmation pairs (preregistered) and on the calibration pairs (exploratory); post hoc design check (`cc_noise_check.json`), whether the H3 null is informative about order (`cc_null_informativeness.json`), and the reliability of Γ and the level of usefulness (`cc_usefulness_descriptives.json`; post hoc, descriptive) |
| `primary_tests.json` | Holm correction across the five primary tests: B1 in each capable model, B3 and C-b (below) |
| `figures/` | four figures (design; people and language models; clue reading and the aid; the preregistered tests) and one supplementary figure (Study A). Captions are in `figures/README.md` |

## How files are named

Names are built from the scripts' command-line options, so they follow one pattern: analysis prefix, model, condition,
split or variant.

| Piece | Meaning |
|---|---|
| `e1_`, `e2_`, `e3_` | Study A: Experiments 1, 2 and 3 |
| `b1_`, `b1b_` | Study B: B1 and B1b. B2 and B3 outputs have no prefix (`battery/`, `process_fits/`, `process_recovery*/`) |
| `ca_`, `cb_`, `cc_` | Study C: C-a, C-b (H4) and C-c (H3, with its calibration, power and post hoc checks) |
| `<model>` | key in `configs/model_registry.json`: `qwen3-32b`, `gpt-oss-120b`, `phi-4`, `olmo2-32b`, `claude-haiku-5-5`, `claude-opus-5-5` (`mistral-small-24b` was screened out) |
| `T0`–`T3` | prompt condition: standard, length-matched control, generic "check your work", structured aid |
| `_e1_`, `_free_` | B1 games continued from the Experiment 1 starting positions; full games (free play) |
| `<split>`, joined by `+` | a state-family split ([`data/splits/README.md`](../data/splits/README.md)), such as `confirmation`, `reserve` or `c_confirmation` (Study C's fresh families); `+` joins the splits one run covers, as in `qwen3-32b_T0_development+processing_calibration+confirmation.jsonl` |
| no suffix, `_converged` | published search of Cheyette et al.; converged fits (primary) |
| `_with_unsolved`, `_early` / `_late`, `_wide` | sensitivity fits: all games, unsolved included; games 1–5 / 6–10; wider parameter limits |
| `_cacherep2`, `_cache_seed` | fits that use the independently rebuilt second cache; the summary that compares the two caches |
| `_cap15000` | the reply-cap pilot at 15,000 tokens |
| `participant_NN`, `rep_NN`, `rep_NNN`, `block_NN`, `boot_NNN`, `pooled` | one file per unit: a person (Study A fits and recovery); a B3 recovery replicate; a family-bootstrap resample (in `process_fits/boot_<model>_<condition>/`; B3 and C-a); and in B1b, a block of 10 games, a resample of games, or the fit to all solved games |

Most of the roughly 6,000 files here are these per-unit fit outputs, mostly written by cluster array jobs; the
summaries named in each study README are the files to read.

Study C's probe-battery records, process fits and usefulness and choice records sit under `study_b/`: Study B's scripts
write them, and the preregistered, hash-locked code reads the process fits and the usefulness and choice records at
these paths, so those cannot move.

## Primary tests across studies (`primary_tests.json`)

The project's design (written before the runs; not part of this repository) names three primary tests (B1, B3 and C-b)
and a Holm correction across them (restated in the preregistered plan, `prereg/analysis_plan.md`, Tests). It does not
say how B1's several models or B3's two comparisons enter the family. That was fixed here, after the data:

- **B1:** one test per model that passes the solve-rate rule. Two-sided, as reported in Study B, because the
  alternative includes the ideal player's direction.
- **B3:** the best planned rule-based account (symmetric rules, M2s, best both by calibration AIC and on the held-out
  families, so the choice of families does not matter) against both accounts without rules (M0 and M1). The p-value is
  the larger of the two one-sided bootstrap p-values, computed on the same family resamples as the reported intervals.
- **H4:** as preregistered.

`experiments/primary_tests.py` computes the family, Holm at α = 0.05. In `primary_tests.json`, `claim` names the
hypothesis a test was set up for (for B1, a human-like cost: slower after Max-EIG histories), and `rejected` refers to
the test's null; for B1 that null is two-sided (no difference). Haiku's and Opus's `rejected: true` therefore marks a
reliable difference in the other direction, not support for the claim.

B1 rows give the planned mixed-model estimates; Study B's summary and Figure 2 quote bootstrap intervals over
positions, which differ in the second decimal.

| Test | Estimate [95% CI] | p | Holm p | Result |
|---|---|---|---|---|
| B1 gpt-oss-120b: Max-EIG minus Simple (guesses; mixed model) | +0.225 [−0.24, 0.69] | 0.35 | 0.69 | not significant |
| B1 Claude Haiku 5.5 | −0.556 [−0.90, −0.21] | 0.0018 | 0.0072 | significant, in the ideal player's direction (faster after Max-EIG), not the human one |
| B1 Claude Opus 5.5 | −0.785 [−1.07, −0.50] | 5 × 10⁻⁸ | 2 × 10⁻⁷ | significant, in the ideal player's direction |
| B3: symmetric rules (M2s) minus noise only (M1) in held-out log likelihood (the closer comparison; M2s minus M0 is 429 [333, 515], p < 0.001) | +4.5 [−1.2, 10.9] | 0.072 | 0.21 | not significant |
| C-b (H4): slope of the choice shift on measured Γ | −0.63 [−2.50, 1.32] | 0.75 | 0.75 | not significant |

**Reading the table:**
- On the planned measure, Haiku's and Opus's significant effects go in the ideal player's direction, and gpt-oss is
  inconclusive: neither reliably slower nor reliably different from people (−1.07 [−2.16, 0.03];
  `study_b/b1_summary.json`). Haiku's and Opus's effects are accounted for by the advantage Max-EIG histories give
  every player: in the controlled cost (post hoc;
  [Study B](study_b/README.md#b1-post-hoc-the-controlled-cost-b1_controlledjson)) they are 0.05 and −0.10, while
  gpt-oss shows part of the human cost (0.99 [0.50, 1.49], people 2.41).
- Qwen3's reading is noisy, but the edge of the rule-based account over noise only is not reliable on held-out
  families.
- The model's choices show no sign of tracking the aid's change in usefulness. Γ is measured with low reliability
  (split-half 0.17; 0.30 after Spearman–Brown; `study_c/cc_usefulness_descriptives.json`), so a modest link cannot be
  excluded.

H3 (C-c) is Study C's preregistered primary test and is not one of these three. It has its own preregistered Holm
correction across its four simpler predictors, and it is not supported (`study_c/cc_score.json`). A post hoc check on
order alone, with power 0.98, finds that no predictor orders the pairs by the aid's effect as well as a predictor of
the planned smallest effect would: every interval's upper end is below the r = +0.23 such a predictor would show
(`study_c/cc_null_informativeness.json`).
