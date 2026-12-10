"""Study C, post hoc descriptive: how reliably Gamma is measured, and how useful the queries are to the model.

Status. Post hoc and descriptive, added after the preregistered results were scored. The preregistered tests
(results/study_c/cc_score.json, cb_choice_shift_c_confirmation.json) are unchanged; this file reads the same saved
records with the locked helpers of prediction_test.py and edits nothing.

Sections of the output
  gamma_reliability  Split-half reliability of Gamma, as in choice_shift.py: Gamma computed separately from samples
                     0-3 and 4-7 of every branch, correlated across pairs. Here with a 95% interval from a bootstrap
                     over families (pairs of a family resampled together). The two halves have independent sampling
                     noise, so a positive correlation means Gamma varies across pairs beyond sampling noise. Given for
                     the confirmation pairs and, separately, for the calibration pairs.
  usefulness_level   U of every (pair, query) by split and condition: mean, median and share equal to 0; the rate at
                     which the named code is still possible; and references: U of an exact reasoner that names a
                     uniformly drawn possible code (m / K, the V* of analyze_b1), U of an uninformative query (1 / K)
                     and a uniformly drawn code (1 / 256).
  self_check         the split-half correlations reproduce the cb_choice_shift files

  python experiments/study_c/usefulness_descriptives.py
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments/study_c"))
import prediction_test as P  # noqa: E402

MODEL = "qwen3-32b"
OUT = ROOT / "results/study_c/cc_usefulness_descriptives.json"
SETS = {"confirmation": [P.CONF_SPLIT], "calibration": list(P.CAL_SPLITS)}
REPORTED = {"confirmation": P.OUT / "cb_choice_shift_c_confirmation.json",
            "calibration": P.OUT / "cb_choice_shift_support_calibration+choice_calibration.json"}
N_BOOT = 10000


def split_halves(splits):
    """{pair key: (Gamma from the first half of the samples, from the second half)} and {pair key: family}."""
    halves, family = {"a": {}, "b": {}}, {}
    for split in splits:
        b0, _, pairs = P.records(MODEL, "T0", split, P.BASE_CAP)
        b3, _, _ = P.records(MODEL, "T3", split, P.BASE_CAP)
        samples = sorted({r["sample"] for r in b0})
        half = {"a": set(samples[: len(samples) // 2]), "b": set(samples[len(samples) // 2:])}
        for h, keep in half.items():
            sub = P.group({"T0": [r for r in b0 if r["sample"] in keep], "T3": [r for r in b3 if r["sample"] in keep]})
            halves[h].update({f"{split}:{k}": v[0] for k, v in P.observed_gamma(sub, pairs).items()})
        family.update({f"{split}:{pid}": p["family_id"] for pid, p in pairs.items()})
    keys = sorted(set(halves["a"]) & set(halves["b"]))
    return np.array([[halves["a"][k], halves["b"][k]] for k in keys]), [family[k] for k in keys]


def spearman_brown(r):
    return 2 * r / (1 + r)


def reliability(name, splits, seed=0):
    g, fam = split_halves(splits)
    r = float(np.corrcoef(g[:, 0], g[:, 1])[0, 1])
    reported = json.loads(REPORTED[name].read_text())["gamma_reliability"]["split_half_r"]
    assert abs(r - reported) < 1e-12, (name, r, reported)
    fams = sorted(set(fam))
    members = [np.flatnonzero(np.array(fam) == f) for f in fams]
    rng = np.random.default_rng(seed)
    boot = []
    for b in rng.integers(len(fams), size=(N_BOOT, len(fams))):
        sel = np.concatenate([members[i] for i in b])
        boot.append(np.corrcoef(g[sel, 0], g[sel, 1])[0, 1])
    boot = np.array(boot)
    lo, hi = np.percentile(boot, [2.5, 97.5])
    return {"pairs": len(fam), "families": len(fams),
            "split_half_r": round(r, 3), "ci95": [round(float(lo), 3), round(float(hi), 3)],
            "spearman_brown": round(spearman_brown(r), 3),
            "spearman_brown_ci95": [round(spearman_brown(float(lo)), 3), round(spearman_brown(float(hi)), 3)],
            "share_of_resamples_r_at_or_below_0": round(float(np.mean(boot <= 0)), 4)}


def level(splits):
    out = {}
    for cond in ("T0", "T3"):
        u, ideal, uninformative, rows_all = [], [], [], []
        for split in splits:
            rows, _, _ = P.records(MODEL, cond, split, P.BASE_CAP)
            rows_all += rows
            for unit in P.group({cond: rows}).values():
                k_a = {tuple(r["outcome"]): r["K_a"] for r in unit}
                K = sum(k_a.values())
                u.append(P.usefulness(unit))
                ideal.append(len(k_a) / K)
                uninformative.append(1 / K)
        u = np.array(u)
        out[cond] = {"queries": len(u), "branch_replies": len(rows_all),
                     "U_mean": round(float(u.mean()), 4), "U_median": round(float(np.median(u)), 4),
                     "share_U_zero": round(float(np.mean(u == 0)), 3),
                     "named_code_still_possible": round(float(np.mean([bool(r["in_branch"]) for r in rows_all])), 3),
                     "reference_exact_reasoner_mean": round(float(np.mean(ideal)), 4),
                     "reference_uninformative_query_mean": round(float(np.mean(uninformative)), 4),
                     "reference_uniform_code": round(1 / 256, 4)}
    return out


def main():
    out = {"status": "post hoc, descriptive", "model": MODEL, "reply_cap": P.BASE_CAP,
           "gamma_reliability": {name: reliability(name, splits) for name, splits in SETS.items()},
           "usefulness_level": {name: level(splits) for name, splits in SETS.items()},
           "self_check": "split-half r reproduces gamma_reliability.split_half_r of both cb_choice_shift files"}
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["gamma_reliability"], indent=1))


if __name__ == "__main__":
    main()
