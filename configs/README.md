# Configuration

| File | Contents |
|---|---|
| `model_registry.json` | every model: exact version (weights revision or API id), serving settings, decoding settings, thinking modes |
| `model_selection.json` | the panel: floor rule, screening results, admitted models and the depth model |
| `prompt_freeze_v1.json` | prompt-template hashes: a hash of the shared rules text, one hash per task and condition (T0–T4) and the word count of each condition's guidance. The templates themselves are in `mastermind/prompts.py`, and every reply record of the screening, game, battery and choice runs stores the hash of the template it used |

Each file was fixed before the runs it controls; the serving records in `model_registry.json` (engine, hardware,
which runs) were added after the runs they describe. T4 (the T0 text with the model's thinking mode on, so its
hashes equal T0's) was frozen but never run.

`model_registry.json` and `prompt_freeze_v1.json` are hash-locked: their SHA-256 hashes are in
[`prereg/prediction_lock.json`](../prereg/prediction_lock.json). They must not change. `model_selection.json` is
not hashed.
