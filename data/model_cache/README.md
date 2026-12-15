# Rule sets of the bounded model

For every clue, the simple rules (approximations from the grammar) through which the bounded model reads it. The
authors' precomputed rules are not released, so
[`experiments/study_a/build_cache.py`](../../experiments/study_a/build_cache.py) rebuilds them from the published
description. The code and the write-ups call each set a *representation cache*. Each cache has the approximations as
arrays (`.npz`), the same approximations as readable expressions (`_expressions.json`) and a manifest with the search
settings (including the choices the paper does not specify), seeds and the sha256 of the authors' grammar code
(`_manifest.json`).

| Cache | Used for |
|---|---|
| `bounded_cache_v1` | the bounded model in Study A and B1b, and the human-style rules (M2c) in B3 and Study C: rules never rule out a possible code (the paper's conservative distance) |
| `bounded_cache_v1_rep2` | the cache-seed check: an independent rebuild with new seeds |
| `symmetric_cache_v1` | the symmetric rules (M2s) in B3 and Study C: errors in both directions count |
