# Study B: language models on the same task

Six language models continue the games people saw in Experiment 1 and play full games. The human models are fitted to
their play, and one model, Qwen3-32B (the depth model), is probed on how it reads clues.

- **Numbers.** Every number is read from the JSON file named in its row or section.
  `bash experiments/reproduce_summaries.sh` regenerates every summary computed from the saved records and fits; the
  scripts are listed in [`experiments/study_b/README.md`](../../experiments/study_b/README.md).
- **Inputs of that script.** The records and fits themselves, the screening summaries, the product-rule check and the
  rerun audit (Departures, item 13). The commands that made them (for the audit, a description) are in
  [`experiments/hpc/README.md`](../../experiments/hpc/README.md).
- **"The plan"** is the project's design for Studies A and B, written before the runs and not part of this repository.
  What it specified is stated where it matters, and every departure is listed under
  [Departures](#departures-from-the-plan). (In the Study C README, "the plan" is the preregistered
  `prereg/analysis_plan.md`.)
- **Terms and labels** (B1, M2s, T0 and so on) are defined in
  [Names used in the code](../../README.md#names-used-in-the-code).

## Summary

- **Raw cost, B1 (planned; primary, Holm across B1, B3 and H4).** People need 1.29 [0.29, 2.28] more guesses after
  informative but complex (Max-EIG) histories than after Simple ones. Claude Haiku 5.5 (−0.56) and Claude Opus 5.5
  (−0.79) are faster after them, like the ideal player (−0.59): Holm-significant, in the ideal player's direction, not
  the human one. gpt-oss-120b (+0.23 [−0.23, 0.69]) is neither reliably slower nor reliably different from people
  (−1.07 [−2.16, 0.03]): inconclusive, not absent. [B1](#b1-raw-cost-and-free-play-b1_summaryjson)
- **Controlled cost, B1 (post hoc): the number of supplied guesses and the codes left held fixed.** People 2.41
  [1.21, 3.61] (clustered by position; Study A's person-clustered interval is [1.34, 3.48]); gpt-oss 0.99 [0.50, 1.49],
  0.41 [0.19, 0.98] of people's effect; Haiku 0.05 and Opus −0.10, near the ideal player (−0.19) and a player that
  ignores the history (0.14). [B1, post hoc](#b1-post-hoc-the-controlled-cost-b1_controlledjson)
- **Models below the solve-rate rule (descriptive).** Qwen3-32B and Phi-4 are worse after complex histories mainly by
  failing to solve: the direction holds under every unsolved score, the size is not identified (it depends on scoring
  an unsolved game as 16). OLMo-2-32B almost never solves, so its estimate is uninformative. Capability is descriptive
  only: six models that differ in family, size and reasoning setting.
  [B1, post hoc](#b1-post-hoc-the-controlled-cost-b1_controlledjson)
- **Simple questions (descriptive).** The capable models ask more informative queries than people (EIG relative to the
  best query 0.85–0.94 vs. 0.65). They rarely use the simplest, single-color queries: 18% of people's guesses vs. at
  most 5% of any model's; after the first guess, 15% vs. at most 5% (post hoc). Models' first guesses largely copy the
  prompt's example codes (1122, 1234). [Free play, under B1](#b1-raw-cost-and-free-play-b1_summaryjson)
- **Model fit, B1b: the human models fitted to free play (planned; outside the Holm family).** With converged fits
  (primary) the bounded model has the lowest AIC for gpt-oss, Haiku and Opus, but its edge over the leaky model is not
  reliable for gpt-oss and Haiku; with the published search the unbounded model fits gpt-oss and Haiku best. Either way
  the bounded model's advantage over the unbounded model is far smaller than in people (converged: 0.16–0.36 per guess
  vs. people's median 1.49), and Opus's margin depends on the representation cache. Only the three models that pass the
  solve-rate rule were fitted. [B1b](#b1b-model-fit-b1b_model_t0_convergedjson)
- **Clue reading in Qwen3-32B, B2 and B3 (planned).** Noisy reading beats exact reading (symmetric rules minus exact,
  M2s − M0, 429 [333, 515] on held-out families), but the best rule-based account is not reliably better than noise
  only (planned B3 test, M2s − M1 = 4.5 [−1.2, 10.9], Holm p 0.21). Errors are mostly over-exclusion (false exclusion
  0.57 with several clues). At Qwen3's fitted values the human-style rules (M2c) cannot be distinguished from noise
  only (M1): they are recovered as themselves in 0.12 of simulations. The account with two error rates (M1a, post hoc)
  passed a pre-stated test on fresh families, resting on their single-clue probes; its over-exclusion may partly
  reflect a reporting criterion. [B2 and B3](#b2-and-b3-how-qwen3-32b-reads-clues-t0),
  [M1a](#post-hoc-two-error-rates-per-clue-m1a)
- **Question choice in Qwen3-32B (descriptive).** In an Experiment 2-style contrast on our states (not Experiment 2's
  pairs; each choice a fresh call with no feedback), Qwen3 chose the simpler query in 0.31 of choices. Query structure,
  EIG and V* each beat side bias but cannot be separated here (the more complex query never has the lower EIG or V*).
  No relation to its own measured usefulness, a noisy measure, is detectable.
  [Native choice](#native-question-choice-qwen3-32b-t0)

## Models

Admitted by the floor rule fixed before any B1 run (screening on 20 development states: format compliance ≥ 90%,
identification above chance 0.03). Versions and decoding settings are in `configs/model_registry.json`.

| Model | Role | Screening: format / identification | Admitted |
|---|---|---|---|
| Qwen3-32B (thinking off) | depth model (B2, B3, native choice) and panel | 0.95 / 0.175 | yes |
| gpt-oss-120b (reasoning model) | panel, largest open-weight | 0.96 / 0.825 | yes |
| Phi-4 | panel, smallest | 1.00 / 0.075 | yes |
| OLMo-2-32B | panel | 1.00 / 0.05 | yes |
| Mistral-Small-24B | panel candidate | 0.57 / 0.275 | **no** (format below 90%) |
| Claude Haiku 5.5 (thinking off: standard mode) | panel, proprietary | 0.98 / 0.90 | yes |
| Claude Opus 5.5 (cannot switch thinking off; low effort: reasoning mode) | panel, proprietary | 1.00 / 1.00 | yes |

Files: `screening/<model>_summary.json`; the panel is recorded in `configs/model_selection.json`. Open-weight models
run on vLLM at temperature 0.7, top-p 0.95; the Claude API takes no sampling parameters, so its defaults apply.
gpt-oss-120b runs at reasoning effort "low" (the registry setting; its B1 records do not store it, Departures item 12).
Reply caps: 6,144 tokens for Qwen3-32B and Phi-4, 8,192 for gpt-oss-120b and the Claude models, 2,048 for OLMo-2-32B
(whose context is 4,096). Both proprietary models are Claude models: the plan asks for one model per family, but also
for proprietary models in standard and reasoning modes, which these two cover.

## Rules fixed before the analyses (disclosed)

1. **Solve-rate rule.** Inferential B1 results and B1b are reported only for models that solve at least half of their
   100 free-play games, the same rule the paper used to exclude people. Models below it are reported descriptively. The
   rule was stated after the solve rates were seen and before any contrast was run.
2. **Two fitting procedures for the human models** (B1b), as in Study A: the published search and converged fits
   (primary). People and models are always compared within one procedure.

## B1: raw cost and free play (`b1_summary.json`)

Each model continues each of the 132 Experiment 1 starting positions 10 times (1,320 games; people: 393 games, 44
people), under T0. Measure: guesses after the supplied history, unsolved games counted as 16 (one more than the
15-guess limit, which counts only the player's own guesses, for people and models alike). Raw cost: Max-EIG minus
Simple histories, 95% CI from 20,000 resamples of stimuli within condition (people are resampled the same way here, so
their interval differs slightly from the person-clustered one in Study A, 1.29 [0.29, 2.29]). The ideal player is
faster after Max-EIG histories (−0.59).

| | Max-EIG minus Simple | Relative to ideal | Mixed model (random intercept per stimulus) | Minus people | Ratio to people | Hazard check: log odds of solving per turn after Max-EIG | Max-EIG histories that leave one code: mean guesses |
|---|---|---|---|---|---|---|---|
| People | **1.29 [0.29, 2.28]** | 1.88 | 1.265 [0.28, 2.25] | | | −0.47 (p = 0.003) | 5.87 (46 games; 5.41 over the 44 solved, as in Study A) |
| gpt-oss-120b | 0.23 [−0.23, 0.69] | 0.81 | 0.225 [−0.24, 0.69] | −1.07 [−2.16, 0.03] | 0.17 [−0.24, 0.98] | −0.12 (p = 0.46) | 2.49 (190 games) |
| Claude Haiku 5.5 | −0.56 [−0.90, −0.21] | 0.03 | −0.556 [−0.90, −0.21] | −1.85 [−2.89, −0.79] | −0.43 [−1.71, −0.13] | +0.47 (p = 0.006) | 1.53 |
| Claude Opus 5.5 | −0.79 [−1.07, −0.51] | −0.20 | −0.785 [−1.07, −0.50] | −2.08 [−3.11, −1.03] | −0.61 [−2.37, −0.29] | +1.20 (p < 0.001) | 1.02 |
| Ideal player | −0.59 | 0 | | | | | 1 |

- **On this measure, Haiku and Opus go the ideal player's way, and gpt-oss is inconclusive.** People are slower after
  informative but complex histories; Haiku and Opus are faster after them, like the ideal player (Holm p 0.007 and <
  0.001 in the planned test, `results/primary_tests.json`: significant in the ideal player's direction, not the human
  one). gpt-oss is neither reliably slower (Holm p 0.69) nor reliably different from people (−1.07 [−2.16, 0.03] just
  includes 0): inconclusive, not absent. This raw contrast includes the advantage Max-EIG histories give every player;
  in the controlled cost (post hoc, below), gpt-oss shows part of the human cost and Haiku and Opus no detectable cost.
  On histories that leave a single code, people need 5.87 guesses, the models 1.02–2.49. Ratios between effects of
  opposite sign (Haiku, Opus) carry little meaning.
- **People's unsolved games.** People's 23 unsolved games ended before the limit (after 0 to 11 of their own guesses),
  so for them 16 is an imputed value, not a count. Over solved games only, people's effect is 1.58 (models: gpt-oss
  0.14, Haiku −0.56, Opus −0.79). The hazard check censors every unsolved game after its last guess.
- **Models below the solve-rate rule** (descriptive: point estimates only, no intervals or tests). Qwen3-32B and Phi-4
  are worse after Max-EIG histories, in the human direction, mainly by failing to solve: Max-EIG minus Simple 1.86 and
  1.94 (over solved games 0.97 and 2.18; hazard log odds −0.48 and −0.72), and they solve fewer games after them (Qwen3
  0.414 vs. 0.564, Phi-4 0.182 vs. 0.327). OLMo-2-32B almost never solves (free play 0.03; Max-EIG minus Simple 0.02).
  At these solve rates the measure mostly counts unsolved games, which is why the rule keeps them out of inference.
  Their controlled estimates, and how these depend on the score of an unsolved game, are in B1, post hoc, below.
- **Invalid turns** (no valid guess after 2 re-asks): none for gpt-oss, Haiku, Opus, Phi-4 or OLMo; Qwen3-32B 7 of
  14,710 turns (4 after Max-EIG, 2 after no history, 1 after Simple). Re-asks were needed on 4.5–7.3% of Qwen3's turns
  and on at most 0.3% of every other model's.

**Free play** (100 seeded games per model; the Study A measures, computed by the same code for people and models;
guesses to solve over solved games only; EIG and V* of each guess relative to the best available query):

| | Solve rate | Guesses to solve | Bits per guess | Guesses still possible | EIG relative to best | V* relative to best | Guesses using 1 / 2 / 3 / 4 colors | First guess uses one color |
|---|---|---|---|---|---|---|---|---|
| Phi-4 | 0.19 | 8.11 | 1.215 | 0.066 | 0.478 | 0.571 | 0.002 / 0.271 / 0.267 / 0.460 | 0.00 |
| OLMo-2-32B | 0.03 | 10.33 | 1.547 | 0.041 | 0.585 | 0.662 | 0.048 / 0.445 / 0.364 / 0.143 | 0.00 |
| People (E3, 390 games) | 0.864 | 7.72 | 1.611 | 0.312 | 0.652 | 0.635 | 0.184 / 0.213 / 0.421 / 0.183 | 0.45 |
| Qwen3-32B | 0.44 | 7.70 | 1.724 | 0.154 | 0.686 | 0.678 | 0.006 / 0.125 / 0.366 / 0.503 | 0.00 |
| gpt-oss-120b | 0.98 | 4.64 | 2.260 | 0.504 | 0.848 | 0.788 | 0.006 / 0.445 / 0.297 / 0.252 | 0.00 |
| Claude Haiku 5.5 | 1.00 | 4.48 | 2.402 | 0.635 | 0.904 | 0.859 | 0.007 / 0.333 / 0.455 / 0.205 | 0.01 |
| Claude Opus 5.5 | 1.00 | 3.69 | 2.623 | 0.683 | 0.942 | 0.885 | 0.005 / 0.393 / 0.463 / 0.138 | 0.00 |
| Ideal player (256 secrets) | 1.00 | 3.56 | 2.825 | 0.793 | 1.00 | 0.998 | 0.004 / 0.254 / 0.659 / 0.082 | 0.00 |

Rows are ordered by EIG relative to the best query (the `capability` section of `b1_summary.json`). The capable models
ask more informative queries than people (0.85–0.94 of the best query's EIG vs. 0.65). The simplest query, one color,
is 18% of their guesses; models rarely use it (at most 5% of any model's guesses, OLMo; under 1% for every other
model). The first-guess column is not the comparison: models' first guesses largely copy the prompt's example codes
1122 and 1234 (Departures, item 15), while 45% of people's first guesses use one color.

**Without first guesses** (post hoc, descriptive; [`b1_query_structure.json`](b1_query_structure.json), from
`experiments/study_b/query_structure.py`, added after the B1 results were seen). After the first guess, one color is
15% of people's guesses and at most 5% of any model's (the highest is OLMo's; every other model and the ideal player
under 1%), so the gap does not come from the openings. Over all guesses, two-color guesses are more common than in
people in every model except Qwen3-32B, partly because most models open with 1122: after the first guess, gpt-oss, OLMo
and Phi-4 still use more of them than people (0.30, 0.41 and 0.25 vs. 0.23), Haiku about as many (0.23), and Opus and
Qwen3 fewer (0.18 and 0.13).

**Capability** (`capability` in `b1_summary.json`; descriptive). Among the models that pass the solve-rate rule, the
cost falls as query quality rises, both raw (gpt-oss 0.23, Haiku −0.56, Opus −0.79) and controlled (0.99, 0.05, −0.10;
B1, post hoc, below). Below the rule, Qwen3-32B (whose query quality is closest to people's, 0.686 vs. 0.652) and Phi-4
are worse after Max-EIG histories, mainly by failing to solve, so the size of their cost depends on the score of an
unsolved game, and OLMo-2-32B almost never solves. The plan predicted human-like effects at intermediate capability and
none for models that mostly guess or approach the ideal player. Six models that differ in family, size and reasoning
setting, three of them below the rule, cannot test this. B1b's per-decision advantage of the bounded model shows no
trend with capability (gpt-oss 0.159, Haiku 0.364, Opus 0.160, converged fits).

**Aid arm** (`aid_arm_T3` in `b1_summary.json`): Qwen3-32B under the structured aid (T3) on the same positions, 1,320
games; descriptive, since Qwen3 is below the solve-rate rule. With the aid it solves fewer games after every kind of
history than under T0 (Simple 0.411 vs. 0.564, Max-EIG 0.267 vs. 0.414, none 0.242 vs. 0.363) and needs more guesses
(11.64 vs. 10.50, 13.18 vs. 12.37, 13.65 vs. 13.05); Max-EIG minus Simple is 1.54 vs. 1.86. The aided replies are
longer and more often reach the reply cap before naming a guess: re-asks on 9.0–14.5% of turns (T0: 4.5–7.3%) and 54
invalid turns of 15,734 (T0: 7 of 14,710).

## B1, post hoc: the controlled cost (`b1_controlled.json`)

The controlled cost is post hoc: its specification was chosen after the raw costs above were seen, and the planned B1
result is unchanged. Max-EIG histories leave fewer codes than Simple ones, so the raw contrast gives every player that
advantage (the ideal player is 0.59 guesses faster after them). Study A removes it for people by controlling for the
number of supplied guesses and log2 of the codes they leave: people's 1.29 becomes 2.41. Here the same regression is
fitted to every agent on the same 113 Simple and Max-EIG positions (unsolved = 16; standard errors clustered by
position, so people's interval is wider than Study A's participant-clustered 2.41 [1.34, 3.48], which the script also
reproduces). Script: `experiments/study_b/b1_controlled.py`. At a given number of supplied guesses the two conditions
barely overlap in the codes left, so the estimate leans on the linear control in log2 codes left; the cubic control
(gpt-oss 1.18, people 2.87), the fit without one-code positions (gpt-oss 0.94) and the two reference players (−0.19 and
0.14) check that reliance (`gpt_oss_robustness` and `reference` in `b1_controlled.json`).

| | Raw (table above) | Controlled: extra guesses after Max-EIG [95% CI] | p | Hazard with the same controls: log odds of solving per turn after Max-EIG |
|---|---|---|---|---|
| People | 1.29 | **2.41 [1.21, 3.61]** | < 0.001 | −0.82 (p < 0.001) |
| gpt-oss-120b | 0.23 | **0.99 [0.50, 1.49]** | < 0.001 | −0.75 (p < 0.001) |
| Claude Haiku 5.5 | −0.56 | 0.05 [−0.24, 0.33] | 0.76 | −0.06 (p = 0.75) |
| Claude Opus 5.5 | −0.79 | −0.10 [−0.28, 0.09] | 0.30 | +0.52 (p = 0.10) |
| Ideal player (reference) | −0.59 | −0.19 [−0.48, 0.10] | 0.19 | |
| Ideal player ignoring the supplied history (reference) | −0.03 | 0.14 [−0.13, 0.41] | 0.30 | |
| Qwen3-32B (below the rule) | 1.86 | 3.39 | | −0.92 |
| Phi-4 (below the rule) | 1.94 | 3.74 | | −1.50 |
| OLMo-2-32B (below the rule) | 0.02 | 0.24 | | −0.62 |

- **gpt-oss shows part of the human cost.** It needs 0.99 extra guesses after Max-EIG histories, 0.41 [0.19, 0.98] of
  people's effect; its difference from people is −1.42 [−2.66, −0.02] (paired bootstrap over positions, 20,000
  resamples). The estimate stays between 0.83 and 1.18 under seven alternative specifications: unsolved scored 20 or 25
  (1.02, 1.06), Cheyette et al.'s regression (0.83), without one-code positions (0.94), supplied guesses as categories
  (1.02), a cubic in log2 codes left (1.18), a random intercept per position (0.99).
- **Haiku and Opus show no detectable cost.** Both are within 0.1 guesses of zero, and Opus is indistinguishable from
  the ideal player. Their faster play after Max-EIG histories in the table above is the advantage those histories give
  every player.
- **Models below the solve-rate rule** (point estimates only). Qwen3-32B and Phi-4 are worse after Max-EIG histories,
  but they leave 51% and 75% of games unsolved, so the size depends on the score given to an unsolved game (unsolved =
  16 / 20 / 25: Qwen3 3.39 / 4.37 / 5.59; Phi-4 3.74 / 4.96 / 6.48). Only the direction is read. OLMo-2-32B leaves 92%
  unsolved; its estimate is uninformative.
- **Hazard check.** With the same controls, people and gpt-oss solve more slowly per turn after Max-EIG histories, and
  Haiku and Opus do not. Without them (table above), gpt-oss's hazard is −0.12: the codes a Max-EIG history removes
  make solving easier, which hides the cost.
- **Why not "relative to ideal".** That column in the table above is the raw contrast plus 0.59 for every agent, since
  all play the same positions. A player that ignored the history entirely would score about +0.56 on it, so it is not a
  test of the human cost; the controlled estimate is.
- **Capability** (descriptive). Across the six models, the controlled estimate is lower for models with better
  free-play queries (Spearman −0.83, exact p = 0.058 over all 720 orderings; by free-play solve rate −0.64, p = 0.20).
  Six models that differ in family, size and reasoning setting, three of them below the rule, do not support a trend
  claim. The correlation is rank-based, and the ranks do not change when unsolved games are scored 16, 20 or 25
  (`unsolved_scoring`); among the three eligible models the controlled estimate falls in the same order as query
  quality rises. Its upper end is Qwen3-32B and Phi-4, whose high values reflect failures to solve.

## B1b: model fit (`b1b_<model>_T0[_converged].json`)

Planned; not in the Holm family of primary tests. Only the three models that pass the solve-rate rule are fitted
(Qwen3-32B, Phi-4 and OLMo-2-32B are not). The three Study A models are fitted once to each eligible model's solved
free-play games (one agent; each person's fit uses their solved games, 5 to 10, median 9, with 42 to 88 decisions,
median 67), with the same likelihood, limits and procedures. For the comparison with people, ΔAIC is divided by the
number of decisions (guesses), and the model is placed among the 39 per-person fits of the same procedure (percentile:
share of people with a smaller value). Intervals: 200 resamples of games. Blocks: the same fits on 10 blocks of 10
games (33 to 56 decisions), about one person's amount of data.

Converged fits (primary):

| | Games / decisions | Best model | ΔAIC per decision, bounded vs. unbounded | bounded vs. leaky | Bounded best in resamples | Blocks of 10 games best fit by bounded | Percentile among people (vs. unbounded / vs. leaky) | α [95% CI] (percentile) |
|---|---|---|---|---|---|---|---|---|
| gpt-oss-120b | 98 / 455 | bounded | 0.159 [−0.005, 0.542] | 0.041 [−0.005, 0.119] | 0.795 | 8 of 10 | 0.000 / 0.179 | 0.0283 [0.0001, 0.0430] (0.231) |
| Claude Haiku 5.5 | 100 / 448 | bounded | 0.364 [0.144, 0.616] | 0.029 [−0.005, 0.133] | 0.910 | 5 of 10 | 0.051 / 0.179 | 0.0226 [0.0001, 0.0562] (0.205) |
| Claude Opus 5.5 | 100 / 369 | bounded | 0.160 [0.059, 0.399] | 0.148 [0.047, 0.382] | 0.995 | 7 of 10 | 0.000 / 0.385 | 0.0226 [0.0223, 0.0229] (0.205) |
| People (median of 39) | 5–10 solved games each | bounded for 33 | 1.485 | 0.292 | | | | 0.1356 |

Published search:

| | Games / decisions | Best model | ΔAIC per decision, bounded vs. unbounded | bounded vs. leaky | Bounded best in resamples | Blocks of 10 games best fit by bounded | Percentile among people (vs. unbounded / vs. leaky) | α [95% CI] (percentile) |
|---|---|---|---|---|---|---|---|---|
| gpt-oss-120b | 98 / 455 | unbounded | −0.032 [−0.099, 0.233] | 0.010 [−0.067, 0.277] | 0.410 | 4 of 10 | 0.000 / 0.128 | 0.0150 [0.0001, 0.0546] (0.051) |
| Claude Haiku 5.5 | 100 / 448 | unbounded | −0.052 [−0.074, 0.225] | −0.046 [−0.066, 0.233] | 0.125 | 4 of 10 | 0.000 / 0.077 | 0.0001 [0.0001, 0.2108] (0.000) |
| Claude Opus 5.5 | 100 / 369 | bounded | 0.059 [0.025, 0.377] | 0.051 [0.016, 0.337] | 0.980 | 5 of 10 | 0.051 / 0.154 | 0.0151 [0.0079, 0.0393] (0.051) |
| People (median of 39) | 5–10 solved games each | bounded for 34 | 1.220 | 0.826 | | | | 3.3414 |

- **With converged fits (primary), the bounded model has the lowest AIC for all three models, as for most people, but
  by far less, and its edge over the leaky model is not reliable for gpt-oss and Haiku.** Its advantage over the
  unbounded model is 0.16–0.36 per decision against a human median of 1.49 (intervals above 0 for Haiku and Opus,
  −0.005 to 0.542 for gpt-oss): gpt-oss and Opus are below every person, Haiku above 2 of 39. Its advantage over the
  leaky model (0.03–0.15) lies in the lower part of the human range (percentiles 0.18–0.39); the interval excludes 0
  for Opus and just includes it for gpt-oss and Haiku. Opus's margins shrink to 0.03 and 0.02 with the replicate cache
  (Cache seed, below).
- **With the published search, the unbounded model is best for gpt-oss and Haiku.** The converged fits of the same data
  reverse this: as in Study A, the published search stops early on the leaky and bounded models. Its 3,000-evaluation
  cap (Study A, Discrepancies, item 2) binds for the pooled bounded fits of gpt-oss and Haiku, and for 191 and 154 of
  their 211 bounded fits (pooled, blocks and resamples; Opus 32 of 211, not the pooled fit; `evaluation_cap_reached` in
  `b1b_<model>_T0.json`). Opus is fitted best by the bounded model under both procedures. Either way the bounded
  model's advantage over the unbounded model is far smaller than in people (published search: −0.05 to 0.06 per
  decision against a human median of 1.22).
- **Cache seed** (the Study A check; `b1b_<model>_T0_cache_seed_converged.json`). With the bounded model refitted on
  the independently rebuilt cache, it stays best for all three models. For gpt-oss and Haiku the best model and the
  conclusions do not change (0.181 and 0.363 per decision against unbounded, 0.062 and 0.028 against leaky). For Opus
  its advantage shrinks to 0.032 against unbounded and 0.020 against leaky (from 0.160 and 0.148; bounded log
  likelihood −1,313.7 instead of −1,290.0, α 0.0087 instead of 0.0226): Opus's cache-1 optimum is a narrow peak in α
  (resample interval 0.0223 to 0.0229) that the replicate cache does not have, so its margin depends on the cache.
  People refitted with the same cache: medians 1.376 and 0.234, 29 of 39 best fit by the bounded model; against them
  Opus's advantage over leaky lies at percentile 0.256 (0.385 with cache 1).
- **Per-decision ΔAIC includes the AIC penalty**, which per decision is smaller for a model (369–455 decisions) than
  for a person (median 67). Without it (twice the log-likelihood difference per decision) the percentiles change
  little: Haiku 0.026 instead of 0.051 against unbounded and 0.154 instead of 0.179 against leaky, Opus 0.308 instead
  of 0.385 against leaky, the rest of the converged fits unchanged (`percentile_2dLL_per_decision`).
- **Parameters.** For gpt-oss and Haiku the converged leaky and bounded fits sit at the limits (ε 0.5, τ 0.001, λ
  1000): the weak-evidence ridge found for many people in Study A. Opus's fit is interior (ε 0.021, α 0.023, λ 4.15, τ
  0.13). α lies at percentile 0.205–0.231 of people's; its interval is very narrow for Opus (a narrow peak of the
  cache-1 likelihood; see Cache seed) and reaches the lower limit for the other two. As in Study A, people and models
  are therefore compared on ΔAIC per decision, not on raw parameters. The sampling temperature (0.7 for gpt-oss, the
  provider default for the Claude models; see Models) affects the fitted τ.

## B2 and B3: how Qwen3-32B reads clues (T0)

Probe battery on 24 development, 60 processing-calibration and 80 confirmation families, 4 samples per prompt. A reply
either judges a list of codes at once (up to 16: still possible, near misses, far misses; single-clue probes up to 12)
or names one code. 2,689 of 2,724 replies parsed (all 35 failures are identification replies), and 26,866 of 26,892
code judgments were answered (`replies_by_split` in the error-profile file). Models are fitted on the
processing-calibration families and compared on the held-out confirmation families. The battery ran partly on two L40S
GPUs and partly on one H200, with the same weights and precision.

**Reading errors** (`process_fits/qwen3-32b_error_profile_T0.json`; calibration and confirmation families). Qwen3 rules
out still-possible codes far more often than it keeps ruled-out ones: false exclusion 0.569 on multi-clue and 0.323 on
single-clue probes; false retention of near misses 0.245 and 0.125, of far misses 0.134 (balanced accuracy 0.616 and
0.776). Identification (naming a still-possible code): 0.24.
- By number of clues (1 / 2 / 3): false exclusion 0.323 / 0.576 / 0.510, near-miss retention 0.125 / 0.235 / 0.342.
- By complexity of the clue's query on single-clue probes (1 / 2 / 3 / 4 distinct digits): false exclusion 0.25 / 0.30
  / 0.34 / 0.37, near-miss retention 0.00 / 0.11 / 0.14 / 0.10 (only 96 judgments with one digit). False exclusions are
  higher after two or three clues than after one and grow with complexity; false retentions grow with count but hardly
  with complexity, the reverse of the human-style rules (M2c), whose errors are false retentions that grow with
  complexity.
- Clue age: near misses are ruled out only by the newest clue, far misses by an earlier one; far misses are kept less
  often (0.134 vs. 0.245), so the older clues are not the ones ignored (far misses can also break several clues).

**Product rule** (`process_fits/qwen3-32b_T0_product_rule.json`). The observation model combines clues by multiplying
per-clue checks, which predicts false exclusions rising with the number of clues. Against the prespecified alternatives
(one global check: the minimum or the k-th root of the per-clue checks), it fits far better for M1 and M2s on the
calibration families (AIC lower by 460–521) and the held-out families (log likelihood higher by 352–389). It predicts
false exclusions of 0.24 / 0.39 / 0.51 for 1 / 2 / 3 clues (observed 0.32 / 0.58 / 0.51), where the alternatives
predict 0.25–0.29. The planned observation model is kept.

**Planned comparison** (`process_fits/qwen3-32b_T0.json`, `qwen3-32b_T0_intervals.json`):

| Label | Account of clue reading | AIC (calibration) | Held-out log likelihood | Parameters |
|---|---|---|---|---|
| M0 | exact, with random replies | 13,387 | −9,352 | ζ 0.51 |
| M1 | noise only | 12,831 | −8,928 | ν 0.42, ζ 0.11 |
| M2c | human-style rules (conservative cache) | 12,833 | −8,928 | α 0.0002 (near the lower limit 0.0001), ν 0.42, ζ 0.11 |
| M2s | symmetric rules (symmetric cache) | **12,814** | **−8,923** | α 0.0001 (lower limit), ν 0.42, ζ 0.11 |
| M3 | forgetting | 13,236 | −9,260 | k0 2.80, k1 −1.72 (older clues kept less often), ζ 0.47 |

M3 uses the corrected likelihood (`M3_corrected`; Departures, item 9). ν is the share of random reading and ζ the share
of random replies. M2s is the best planned account on both the calibration AIC and the held-out log likelihood
(`best_aic` and `best_heldout` in `qwen3-32b_T0.json`), so the planned test compares the same model whether it is
chosen on the calibration or the held-out families.

- **Noisy reading beats exact reading with random replies:** M2s minus M0 on held-out families 429 [333, 515] (family
  bootstrap, 80 families, 69 favor M2s); ΔAIC of M0 over M2s 573 on the calibration families, 95% interval [403, 763]
  across 1,000 resamples of them. Forgetting (M3) improves on M0 but stays far behind: M2s minus M3 on held-out
  families 337 [219, 443] (62 of 80), ΔAIC 421 [211, 652]; M3 is never best in a resample.
- **The accounts with noisy reading are close.** M2s minus M1 on held-out families 4.5 [−1.2, 10.9] (40 of 80 families
  favor M2s; the planned B3 test, Holm p 0.21, `results/primary_tests.json`); ΔAIC M1 − M2s 16.1 [−4.8, 41.3]; M2s has
  the lowest AIC in 92% of resamples, M1 in 6%, M2c in 2%. At Qwen3's fitted values, none of 50 data sets generated by
  M1 (or M0, M2c, M3) gives M2s an AIC edge as large as the observed 16.1, while 42% of those generated by M2s do, and
  8% of those generated by the exploratory M1a (`dAIC_M1_minus_M2s` in
  `process_recovery_fitted_qwen3-32b_T0_summary.json`). So on the calibration families the symmetric rules fit better
  than noise only could produce; on the held-out families, where the planned test is made, they are not reliably better
  than noise only. Their α is at the lower limit, where the grammar's simplicity carries no weight and only
  approximations close to the exact clue keep weight (errors on codes that nearly fit or nearly break a clue), not
  simple rules.
- **Related families.** Families are symmetry-distinct, but the same single clues recur across splits (26 of the 30
  single clues probed alone in the confirmation families were also probed alone in calibration), and 1 confirmation
  family shares a two-clue sub-history with a calibration family. On the multi-clue replies of the other 79
  confirmation families, M2s minus M0 is 414 [322, 504] and M2s minus M1 2.4 [−3.3, 8.9]
  (`robustness_multi_clue_unrelated` in the intervals file).
- **Recovery** on the planned design (20 replicates): M0 0.75, M1 0.95, M2c, M2s and M3 1.00; parameters recovered with
  correlations 0.89–1.00 (`process_recovery_summary.json`). **At Qwen3's fitted values** (50 simulations each on the
  same items; planned models only, `process_recovery_fitted_qwen3-32b_T0_summary.json`): M0 0.80, M1 0.94, M2s 0.98 and
  M3 1.00 are recovered, with their parameters (ν and ζ within 0.01; M3 k1 −1.72 recovered as −1.69), but data
  generated by M2c come back as M1 (M2c 0.12): at these values M2c cannot be distinguished from M1.

**Conclusion.** The human-style rules (M2c) add nothing detectable beyond noise here; at Qwen3's fitted values they
cannot be distinguished from noise only (M1). Qwen3's reading is noisy, with errors in both directions, mostly
over-exclusion, that are more frequent after several clues than after one. Among the planned accounts the symmetric
rules (M2s) fit best, but they are not reliably better than noise only on held-out families.

## Native question choice (Qwen3-32B, T0)

`native_choice/qwen3-32b_T0.json`; descriptive. 24 choice-calibration families, 2 pairs each, 8 choices per pair with
the order randomized (no scores shown); 370 choices parsed, 14 not. Each choice is a fresh call with no feedback: the
model never sees the answer to the query it picked. The design is an Experiment 2-style contrast on our states, not
Experiment 2's pairs. Each pair sets a query with at most two distinct digits against a more informative one with at
least three, both drawn at random among the queries that cannot win at once
(`experiments/study_b/usefulness_choice.py`); Experiment 2 offered people the most informative query against the
bounded model's best option.

- Qwen3 chooses the **simpler** query in **0.31** of choices (the first-listed query in 0.50). People's Experiment 2
  choices ([`results/study_a/e2_descriptive.json`](../study_a/e2_descriptive.json)) were made between differently built
  pairs, within games and with feedback, so the two shares are not directly comparable.
- Readouts `P(choose A) = ε/2 + (1 − ε)·σ[b + β·(X(A) − X(B))]` (A listed first), fitted by maximum likelihood with
  |b| and |β| at most 50 per SD of the predictor difference, compared by held-out log likelihood (leave one family
  out) relative to side bias alone: query structure (choosing the more complex query) +27.3 [9.0, 45.4]; EIG +22.4
  [6.1, 38.6]; V* +17.2 [0.7, 33.4]; its own predicted usefulness under the B3 model (M2s), the plan's readout, +15.9
  [−1.5, 33.7]; its own measured usefulness of the query −3.8 [−8.3, 0.4].
- For EIG and for measured usefulness the likelihood keeps rising as β grows (β at the limit in 24 and 23 of the 24
  folds): the best readout is a step, always the query with the higher value apart from lapses.
- Query structure, EIG and V* each beat side bias, but in this pair design the more complex query never has the lower
  EIG or V*, so the three cannot be separated from each other. No relation to its own measured usefulness is
  detectable, although in 29% of pairs the simpler query measured as more useful to Qwen3 itself; measured usefulness
  is a noisy measure. Its own predicted usefulness is not reliably better than side bias.

## Post hoc: two error rates per clue (M1a)

Added after the reading errors were seen, so reported separately from the planned comparison. M1a gives each clue two
error rates: ν_x for ruling out a code the clue allows and ν_r for keeping a code it rules out.

- Calibration fit ν_x 0.28 [0.24, 0.32], ν_r 0.07 [0.05, 0.09] (1,000 family resamples); lowest AIC in every resample;
  held-out confirmation families: M1a minus M2s 236 [165, 306].
- **Pre-stated test on 40 fresh families** (`experiments/study_b/B3_CONFIRMATION.md`, committed before the data were
  collected; `process_fits/qwen3-32b_T0_reserve_confirmation.json`): **confirmed.** M1a has the highest log likelihood
  (−4,138 vs. −4,271 for M2s, the best planned model); M1a minus M2s 133 [80, 189], 32 of 40 families. Observed vs.
  predicted false exclusion: 0.53 vs. 0.50 (multi-clue), 0.34 vs. 0.33 (single clue); M1a under-predicts near-miss
  retention on multi-clue probes (0.15 vs. 0.24 observed) and over-predicts it on single clues (0.16 vs. 0.105).
- **What the confirmation rests on** (post hoc; `robustness_multi_clue_unrelated` in the same file). The reserve
  families had never been run, but 26 of their 27 single clues had been probed alone in other splits, and 5 of the 40
  families share a two-clue sub-history with a family of another split. On the multi-clue replies of the other 35
  families, M1a and M2s do not differ (2.0 [−19.4, 25.4]). The confirmation therefore rests on the single-clue probes:
  new answers to clue types already seen when M1a was formulated.
- **Reading caveat.** M1a's over-exclusion may partly reflect a reporting criterion, a general lean toward answering
  "ruled out", rather than clue-level errors: its symmetric lapse term leaves no place for such a lean, which would be
  absorbed into the two clue-level rates, and the reserve test does not separate the two accounts.
- The pre-stated test used frozen parameters, at which the old and corrected M3 likelihoods agree. M1a also beats the
  corrected M3 on the reserve families (305 [195, 412]; `M3_corrected_check`).
- Recovery at the fitted values: M1a 1.00; data generated by M1a look like an M2s (33/50) or M1 (17/50) win when only
  the planned models are fitted, which matches the planned result; M1a wins wrongly on 1 of 50 M0, 6 of 50 M1 and 7 of
  50 M2c simulations.

## Departures from the plan

1. **Fitting procedure (B1b).** The plan fits the human models to model free play with the published search. Those fits
   are reported, but the converged fits are primary, for the reason found in Study A (the published search stops
   early). People and models are always compared within one procedure.
2. **Solve-rate rule.** Added after the solve rates were seen, before any contrast was run (Rules, item 1). It leaves
   gpt-oss-120b, Claude Haiku 5.5 and Claude Opus 5.5 for inference; the depth model Qwen3-32B is reported
   descriptively in B1, so its aid arm is descriptive as well. The two models below the rule that solve some games
   (Qwen3-32B, Phi-4) are worse after Max-EIG histories, mainly by failing to solve (descriptive; B1).
3. **Panel.** Two of the admitted models are Claude models (one per family was planned), chosen to cover the standard
   and reasoning modes the plan asks for. Mistral-Small-24B failed the floor rule.
4. **Decoding of the Claude models.** The API takes no sampling parameters, so their temperature is the provider
   default rather than the fixed 0.7 of the open-weight models; Opus 5.5 cannot switch thinking off and runs at low
   effort (`configs/model_registry.json`).
5. **Not done:** the small probe-battery subset for the panel models, hand-coding of probe errors and difficulty rivals
   in B3 (B3 compares exact, noise-only and rule-based accounts; difficulty baselines are among the simpler predictors
   of Study C's preregistered test). Also departing from the plan: prompt paraphrases were not run; B1b is outside the
   Holm family of primary tests (`results/primary_tests.json`); the one-code subset is reported as means only, without
   intervals or tests; and the process models are compared by AIC and held-out log likelihood, with no held-out Brier
   score or balanced accuracy per process model.
6. **Added and labeled post hoc:** the account with two error rates, M1a, with its pre-stated confirmation on fresh
   families.
7. **Native choice.** In this Experiment 2-style pair design (not Experiment 2's pairs; Native question choice) the
   more complex query is never the less informative one, so EIG and V* cannot be separated as predictors of choice. The
   plan's "difficulty covariates" are not a separate readout: the state's difficulty (codes remaining, number of clues)
   is the same for both queries of a pair, so it cannot predict which one is chosen; a query's own difficulty enters
   through query structure, V* and the model's measured usefulness. The readout parameters are bounded (|b|, |β| ≤ 50
   per SD) because for some predictors the likelihood keeps rising toward a step function.
8. **Several codes per reply (B2).** The plan asks about one code per call; the battery asks about up to 16 codes in
   one reply. The process models treat the judgments in a reply as independent given the clues, so AIC differences
   overstate the evidence; the family-bootstrap intervals allow for dependence within families.
9. **M3 likelihood corrected.** The first version drew the kept-clue subset separately for every code judged in a
   reply, while its simulator, like the model's description in the `mastermind/process_models.py` docstring ("exact
   over the 2^k kept subsets"), keeps one subset per reply. Every M3 result above uses the corrected likelihood (fit,
   1,000 resamples, both recoveries). The pre-stated reserve test keeps its frozen parameters, at which the two
   versions agree (every clue kept).
10. **Related families.** Families are symmetry-distinct and split by family, but the same single clues recur across
    splits and a few families share a two-clue sub-history with a family of another split (the plan keeps descendants
    in one family). Each held-out result is also reported on the multi-clue replies of unrelated families.
11. **B1 test.** The plan's single censoring-aware mixed model is reported as two analyses: a linear mixed model with a
    random intercept per stimulus (unsolved = 16) and a discrete-time hazard model in which unsolved games are censored
    after their last guess (standard errors clustered by stimulus).
12. **Records.** The B1 records of gpt-oss-120b, OLMo-2-32B and Phi-4 (the first runs) lack the revision and decoding
    fields of later records; their settings are those in the registry, which their screening records also carry.
    Records keep the last 300 characters of each reply; the full replies, re-asks and timestamps are in the
    language-model caches, which are not in the repository. Serving details (vLLM 0.31.0, bf16, quantization, hardware)
    are under `serving` in `configs/model_registry.json`. That block was frozen before the Qwen3-32B B1 rerun (item 13)
    and Study C's confirmation runs, which both ran on 2 L40S GPUs per job (tensor parallel, same weights and
    precision; [`experiments/hpc/README.md`](../../experiments/hpc/README.md),
    [`experiments/study_c/README.md`](../../experiments/study_c/README.md)).
13. **Qwen3-32B's B1 games were rerun.** The language-model client first timed out at 600 s and retried silently. A
    timeout aborts the request on the server, so on a busy node long replies were redrawn until a short one finished.
    An audit of every cached reply, a one-off step on the cluster over the language-model caches (not in the
    repository), found it only in Qwen3-32B's game play and in a first Study C cap pilot, which was discarded. Cached
    replies that took over 600 s in total, the mark of a redraw: 72 in Experiment 1 under T0, 15 in free play and 1,417
    in the aid arm (`b1/qwen3-32b_rerun_audit.json`). All three sets were set aside and replayed from scratch with the
    corrected client, which waits up to 4 hours for a reply, never retries silently and retries a failed call up to 4
    times, logging each retry (`mastermind/llm.py`). Same positions, secrets and settings; no reply was reused. Every
    Qwen3 B1 number above comes from the rerun.

    No other model's records changed. Regenerating `b1_summary.json` leaves every non-Qwen3 entry identical, including
    every interval and test. Qwen3's free-play solve rate (0.44, first run 0.41) stays below the solve-rate rule. The
    descriptive changes are small under T0. In the aid arm, the first run had understated how often aided replies run
    out of room: re-asks rose from 3.1–5.5% to 9.0–14.5% of turns, invalid turns from 6 to 54, and the aid arm's
    Max-EIG minus Simple fell from 2.15 to 1.54. The first-run values quoted here are in `b1_summary.json` at commit
    054e54a and are superseded by the rerun; no result or headline above uses them.
14. **Preference for interpretable queries.** Whether models prefer interpretable queries, as people do, is measured
    two ways. Every model's free play reports the structure of its queries (colors per guess, first guesses; the
    free-play table; without first guesses, post hoc, in `b1_query_structure.json`). The Experiment 2-style choice
    between a simpler and a more informative query was run only for the depth model, Qwen3-32B (Native question
    choice).
15. **Examples in the prompt.** The rules explain feedback with the secret 1122 (guess 1213), and the answer format
    shows the code 1234 (`mastermind/prompts.py`). Most models open free play with one of them (first guesses in
    `b1/<model>_free_T0.jsonl`): gpt-oss-120b opens with 1122 in all 100 games, Claude Opus 5.5 in 96, OLMo-2-32B in
    91, Claude Haiku 5.5 in 68 and Phi-4 in 53; Qwen3-32B opens with 1234 in 91 (Phi-4 in 36). The models' first
    guesses may therefore reflect the examples. No model's first guess uses a single color, except one of Haiku's. The
    single-color gap with people holds without first guesses (post hoc;
    [`b1_query_structure.json`](b1_query_structure.json), free play above).

Bootstrap resamples that ran past their time limit on the cluster were rerun with the same seeds; every summary uses
all of its resamples (200 refits per B1b fit, 1,000 refits for the B3 calibration bootstrap).
