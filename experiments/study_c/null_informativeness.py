"""Study C, post hoc: do the predictions order the pairs, and is the H3 null informative?

Not part of the locked analysis; it changes no preregistered result.

H3's test scores the size of the prediction errors (MSPE), and at the realized noise it had power of only about 0.50
(cc_noise_check.json). A predictor that orders the pairs correctly but predicts changes that are too small could
still lose that test. This check asks only about order: the Pearson correlation between each predictor's locked
Gamma-hat and measured Gamma over the 360 confirmation pairs, overall and within strata, with a family bootstrap.

Reference: a predictor at the plan's smallest effect (it explains 20% of Gamma's true variance) correlates with
measured Gamma at sqrt(0.20 x reliability), with the reliability (true / observed variance) taken from the corrected
values of the design check. The power of this check against it is simulated with the realized noise, in the design
of prediction_test.power and noise_check.realized_power, scored by correlation instead of MSPE.

The script asserts that its Gamma equals the locked output (cc_score.json), so it scores exactly the preregistered
data, from the saved records (no model calls).

  python experiments/study_c/null_informativeness.py      ->  results/study_c/cc_null_informativeness.json
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import norm

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments/study_c"))
import prediction_test as P  # noqa: E402

OUT = ROOT / "results/study_c/cc_null_informativeness.json"
MODEL = "qwen3-32b"
N_BOOT = 10000
SMALLEST_R2 = 0.20  # the plan's smallest effect of interest
ALPHA = 0.0125  # the plan's per-test alpha (one-sided; Holm's first step across four rivals)
ORDERED = [p for p in P.PREDICTORS if p != "uniform_gain"]  # uniform gain predicts 0 for every pair: no order


def r3(x):
    return round(float(x), 3)


def corr(x, y):
    return float(np.corrcoef(x, y)[0, 1])


def demean(x, groups):
    out = np.array(x, float)
    for g in np.unique(groups):
        out[groups == g] -= out[groups == g].mean()
    return out


def power_of_check(tau, sigma, families=120, pairs_per_family=3, n_sims=4000, seed=0):
    """Chance that r is significantly above 0 (one-sided, Fisher z) for a predictor at the smallest effect."""
    rng = np.random.default_rng(seed)
    n = families * pairs_per_family
    gt = rng.normal(0, tau, (n_sims, n))
    m = SMALLEST_R2 * gt + np.sqrt(SMALLEST_R2 * (1 - SMALLEST_R2)) * tau * rng.normal(size=gt.shape)
    obs = gt + rng.normal(0, sigma, gt.shape)
    mc, oc = m - m.mean(1, keepdims=True), obs - obs.mean(1, keepdims=True)
    r = (mc * oc).sum(1) / np.sqrt((mc ** 2).sum(1) * (oc ** 2).sum(1))
    return r3(np.mean(np.arctanh(r) * np.sqrt(n - 3) > norm.ppf(1 - ALPHA)))


def main():
    lock = json.loads(P.LOCK.read_text())
    score = json.loads((ROOT / "results/study_c/cc_score.json").read_text())
    conf = json.loads((ROOT / "results/study_c/cc_noise_check.json").read_text())["confirmation"]

    b0, _, pairs = P.records(MODEL, "T0", P.CONF_SPLIT, P.BASE_CAP)
    b3, _, _ = P.records(MODEL, "T3", P.CONF_SPLIT, P.BASE_CAP)
    gam = P.observed_gamma(P.group({"T0": b0, "T3": b3}), pairs)
    rows = [{"family": p["family_id"], "stratum": p["stratum"], "obs": gam[p["pair_id"]][0], "gamma_hat": p["gamma_hat"]}
            for p in lock["predictions"]]
    obs = np.array([r["obs"] for r in rows])
    strata = np.array([r["stratum"] for r in rows])
    assert len(rows) == score["pairs_scored"]
    assert abs(obs.mean() - score["observed_gamma"]["mean"]) < 1e-12 and abs(obs.std() - score["observed_gamma"]["sd"]) < 1e-12

    fams = sorted({r["family"] for r in rows})
    members = [np.flatnonzero(np.array([r["family"] for r in rows]) == f) for f in fams]
    rng = np.random.default_rng(1)
    sel = [np.concatenate([members[i] for i in b]) for b in rng.integers(len(fams), size=(N_BOOT, len(fams)))]

    def ci(stat):
        v = np.array([stat(s) for s in sel])
        return [r3(np.percentile(v, 2.5)), r3(np.percentile(v, 97.5))]

    predictors = {}
    for k in ORDERED:
        pred = np.array([r["gamma_hat"][k] for r in rows])
        predictors[k] = {
            "r": r3(corr(pred, obs)), "ci95": ci(lambda s: corr(pred[s], obs[s])),
            "r_within_strata": r3(corr(demean(pred, strata), demean(obs, strata))),
            "ci95_within_strata": ci(lambda s: corr(demean(pred[s], strata[s]), demean(obs[s], strata[s]))),
            "sd_of_prediction": float(f"{pred.std():.3g}")}

    rel = conf["true_sd_corrected"] ** 2 / conf["observed_sd"] ** 2
    out = {
        "status": "post hoc; not part of the locked analysis; changes no preregistered result",
        "question": "do the locked predictions order the confirmation pairs by measured Gamma at all?",
        "pairs": len(rows), "families": len(fams), "bootstrap": f"{N_BOOT} family resamples",
        "predictors": predictors,
        "reference": {
            "reliability_of_measured_gamma": r3(rel),
            "expected_r_at_smallest_effect": r3(np.sqrt(SMALLEST_R2 * rel)),
            "power_of_this_check": power_of_check(conf["true_sd_corrected"], conf["noise_sd_corrected"]),
            "note": "reliability = true / observed variance of Gamma (corrected values of the design check); power: "
                    f"chance that r is significantly above 0 (one-sided, alpha {ALPHA}, Fisher z) for a predictor "
                    "explaining 20% of Gamma's true variance, simulated with the realized noise",
        },
    }
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
