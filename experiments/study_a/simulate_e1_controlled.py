"""Study A, post hoc: the controlled cost of the fitted human models on the Experiment 1 positions.

The raw cost of the simulated models (e1_simulation[_converged].json) mixes the cost of a complex history with the
number of codes it leaves, as it does for people and language models. This script applies the controlled regression of
experiments/study_b/b1_controlled.py, unchanged, to the simulated games that simulate_e1.py has already written. It
runs no new simulation and changes no other result file.

Specification (that of b1_controlled.py and of Study A for people): guesses after the supplied history (unsolved = 16)
~ Max-EIG + number of supplied guesses + log2(codes remaining); ordinary least squares on all Simple and Max-EIG
games; standard errors clustered by position.

Fixed before the first run
  - Both parameter searches are reported; the converged fits are primary, as everywhere in Study A.
  - "Shows a controlled cost": the 95% CI lies above 0.
  - "Less than people's": the 95% CI of the difference from people lies below 0 (paired bootstrap over positions,
    20,000 resamples, as for gpt-oss against people in b1_controlled.py).
  - Rules against noise: the bounded model's controlled cost minus the leaky model's, with the same bootstrap. The
    account of Cheyette et al. (2025) predicts a positive difference.
  - The seven alternative specifications of b1_controlled.py are reported for every model.
  - The result is reported whatever it shows.
Added after the first run: 95% intervals for the alternative specifications, because the regression of Cheyette et al.
gave the bounded model a larger estimate than the others did.

Status: post hoc, chosen after the raw costs of the simulated models were known.

  python experiments/study_a/simulate_e1_controlled.py

Writes results/study_a/e1_simulation_controlled.json.
"""
import json
import sys
import zlib
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments/study_b"))
from mastermind import human_models as hm  # noqa: E402
from mastermind.engine import get_game  # noqa: E402
from analyze_b1 import effect, human_e1  # noqa: E402
from b1_controlled import CONTROLS, N_BOOT, add_position, mixed, ols, paired_bootstrap, pct, r3  # noqa: E402

SIM = ROOT / "results/study_a/e1_simulation"
OUT = ROOT / "results/study_a/e1_simulation_controlled.json"
SUFFIX = {"converged": "_converged", "greedy": ""}


def simulated(procedure, by_id):
    """The stored games in the columns that analyze_b1 and b1_controlled use, one data frame per model."""
    sim = pd.read_csv(f"{SIM}{SUFFIX[procedure]}.csv")
    sim["condition"] = sim.stimulus.map(lambda s: by_id[s]["condition"])
    sim["solved"] = sim.solved.astype(bool)
    sim["turns"] = sim.guesses_made
    sim["guesses"] = np.where(sim.solved, sim.guesses_made, 16)
    return {m: sim[sim.model == m].reset_index(drop=True) for m in hm.MODELS}


def alternatives(raw, d, by_id):
    """The alternative specifications of b1_controlled.py (its section gpt_oss_robustness), with intervals."""
    r = {f"unsolved_scored_{u}": ols(add_position(raw, by_id, unsolved=u)) for u in (20, 25)}
    dp = d.assign(entropy_nats=d.log2_remaining * np.log(2), made=d.turns.astype(float))
    r["paper_specification"] = ols(dp, formula="made ~ maxeig + entropy_nats")
    r["without_one_code_positions"] = ols(d[d.log2_remaining > 0])
    r["cubic_in_log2_remaining"] = ols(d, formula="guesses ~ maxeig + n_supplied + log2_remaining"
                                                  " + I(log2_remaining**2) + I(log2_remaining**3)")
    r["supplied_as_categories"] = ols(d, formula="guesses ~ maxeig + C(n_supplied) + log2_remaining")
    r["mixed_model"] = mixed(d)
    return {k: {"estimate": v["estimate"], "ci95": v["ci95"]} for k, v in r.items()}


def main():
    stimuli = json.loads((ROOT / "data/stimuli/e1_stimuli.json").read_text())
    by_id = {s["stimulus_id"]: s for s in stimuli}
    people = add_position(human_e1(get_game(4, 4), stimuli), by_id)
    b1 = json.loads((ROOT / "results/study_b/b1_controlled.json").read_text())["controlled"]["humans"]["controlled"]
    assert ols(people) == b1, "people's controlled cost must equal b1_controlled.json"

    out = {
        "status": "post hoc (chosen after the raw costs of the simulated models were known); specification and "
                  "reading rules fixed before the first run",
        "specification": f"OLS, guesses (unsolved = 16) ~ {CONTROLS}; Simple and Max-EIG games; standard errors "
                         "clustered by position; the specification of results/study_b/b1_controlled.json",
        "games": "results/study_a/e1_simulation[_converged].csv, as stored; no new simulation",
        "bootstrap": f"positions resampled within condition ({N_BOOT} resamples); every agent refitted on the same "
                     "resampled positions",
        "alternatives_note": "the seven specifications of b1_controlled.json -> gpt_oss_robustness; "
                             "paper_specification is the regression of Cheyette et al. (2025): guesses as made ~ "
                             "condition + initial entropy (nats)",
        "humans": b1,
        "procedures": {},
    }
    for procedure, suffix in SUFFIX.items():
        raw = simulated(procedure, by_id)
        stored = json.loads(Path(f"{SIM}{suffix}.json").read_text())["models"]
        data = {m: add_position(d, by_id) for m, d in raw.items()}
        rng = np.random.default_rng([0, zlib.crc32(f"e1_simulation_controlled{suffix}".encode())])
        draws = paired_bootstrap({"humans": people, **data}, rng)
        rows = {}
        for m, d in data.items():
            assert round(effect(d), 2) == stored[m]["maxeig_minus_simple"], m
            c = ols(d)
            alt = alternatives(raw[m], d, by_id)
            rows[m] = {
                "raw_maxeig_minus_simple": stored[m]["maxeig_minus_simple"],
                "controlled": c,
                "difference_from_humans": {"estimate": r3(c["estimate"] - b1["estimate"]),
                                           "ci95": pct(draws[m] - draws["humans"])},
                "share_of_humans": {"estimate": r3(c["estimate"] / b1["estimate"]), "ci95": pct(draws[m] / draws["humans"])},
                "alternatives": alt,
                "range_over_alternatives": [min(v["estimate"] for v in alt.values()),
                                            max(v["estimate"] for v in alt.values())],
            }
        b, l = rows["bounded"]["controlled"]["estimate"], rows["leaky"]["controlled"]["estimate"]
        out["procedures"][procedure] = {
            "models": rows,
            "bounded_minus_leaky": {"estimate": r3(b - l), "ci95": pct(draws["bounded"] - draws["leaky"])},
        }
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
