# Core package

The code shared by the three studies. Labels are defined in
[Names used in the code](../README.md#names-used-in-the-code).

| Module | Contents | Used in |
|---|---|---|
| [`engine.py`](engine.py) | the game: codes, feedback, codes still possible, expected information gain, the ideal player | Studies A, B, C |
| [`human_models.py`](human_models.py) | the unbounded, leaky and bounded models of Cheyette et al. (2025): likelihood, simulation, the published search and the converged fitting procedure | A, B1b, B3 |
| [`process_models.py`](process_models.py) | the accounts of how a language model reads clues: exact (M0), noise only (M1), human-style rules (M2c), symmetric rules (M2s), forgetting (M3) and two error rates (M1a, post hoc); fitting and simulation | B2, B3, C |
| [`usefulness.py`](usefulness.py) | predicted and observed usefulness of a query; the aid model (called the support map in the code) | question choice in B, C |
| [`prompts.py`](prompts.py) | every prompt template by task and condition (T0 to T4), and the parser of the replies | B, C |
| [`llm.py`](llm.py) | client for the vLLM server and the Anthropic API, with an on-disk reply cache, logged retries and a spending cap | B, C |
| [`states.py`](states.py) | loading of the human free-play games; mid-game states and candidate queries | A, B, C |
| [`symmetry.py`](symmetry.py) | one key for all relabelings of a history, so that equivalent problems never fall into different splits | B, C |

`process_models.py`, `usefulness.py` and `prompts.py` are hash-locked in
[`prereg/prediction_lock.json`](../prereg/prediction_lock.json) and must not change.
