"""Study A, post hoc: do the fitted human models show people's raw cost in Experiment 1?

A fitted model should produce the pattern it is meant to explain, not only fit the choices it was fitted to.
Each Experiment 3 participant's fitted parameters (unbounded, leaky and bounded) continue every Experiment 1
position with a supplied history: 56 Simple and 57 Max-EIG positions. The 19 positions without a supplied
history are not part of the contrast. The supplied guesses update the model's belief through the model's own
likelihood, so the bounded model reads them through its approximations. Play then follows the model's choice
rule (as in mastermind.human_models.simulate_game) until it solves or reaches the 15-guess limit.

The parameters come from other people in another experiment, so the simulation is a prediction, not a fit.

Each participant's parameters play each position 5 times: 39 x 5 = 195 games per position and model.

Measures (people's measures in experiments/study_b/analyze_b1.py, computed by the same functions):
  - guesses after the supplied history, with unsolved games scored 16;
  - Max-EIG minus Simple, with a bootstrap 95% CI over positions (20,000 resamples);
  - the difference from people, with its CI;
  - the same contrast over solved games only;
  - solve rate and mean guesses by condition;
  - the one-code subset (Max-EIG histories that leave one code).
These measures were fixed before the first run.

Status: post hoc, chosen after Study A's results were seen.

  python experiments/study_a/simulate_e1.py run --procedure converged      # simulation, parallel over participants
  python experiments/study_a/simulate_e1.py run --procedure greedy
  python experiments/study_a/simulate_e1.py summarize --procedure converged
  python experiments/study_a/simulate_e1.py summarize --procedure greedy

`run` writes results/study_a/e1_simulation[_converged].csv (one row per simulated game).
`summarize` writes results/study_a/e1_simulation[_converged].json.
"""
import argparse
import csv
import json
import os
import sys
import zlib
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import softmax

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from mastermind import human_models as hm  # noqa: E402

sys.path.insert(0, str(ROOT / "experiments/study_b"))
from analyze_b1 import UNSOLVED, boot_ci, effect, effect_solved, human_e1  # noqa: E402

FITS = ROOT / "results/study_a/e3_fits"
CACHE = ROOT / "data/model_cache/bounded_cache_v1.npz"
STIMULI = ROOT / "data/stimuli/e1_stimuli.json"
OUT = ROOT / "results/study_a/e1_simulation"
SUFFIX = {"greedy": "", "converged": "_converged"}
REPS = 5
MAX_GUESSES = 15
SEED = 2026


def continue_game(task, model, p, supplied, secret, rng, tables, max_guesses=MAX_GUESSES):
    """hm.simulate_game, started from the belief after the supplied history (read through the model's
    likelihood). Returns the guesses the model made."""
    mm = task.mm
    n = mm.N
    lik, liklog = tables
    onehot = task.onehot_flat
    belief = np.full(n, 1.0 / n)
    for q, o in supplied:
        belief = belief * lik[q * hm.N_OUT + o]
        belief /= belief.sum()
    game = []
    for _ in range(max_guesses):
        p_out = (onehot @ belief).reshape(n, hm.N_OUT)
        z = (lik @ belief).reshape(n, hm.N_OUT)
        a = (liklog @ belief).reshape(n, hm.N_OUT)
        with np.errstate(divide="ignore", invalid="ignore"):
            kl = np.where(z > 0, a / z - np.log2(z), 0.0)
        logits = (p["lam"] * belief + (p_out * kl).sum(-1)) / p["tau"]
        q = int(rng.choice(n, p=softmax(logits)))
        b, w = mm.decode(mm.table[q, secret])
        game.append((q, (b, w)))
        if b == mm.P:
            break
        belief = belief * lik[q * hm.N_OUT + mm.encode(b, w)]
        belief /= belief.sum()
    return game


def check_against_simulate_game(task, cache, fit):
    """With no supplied history, continue_game must play exactly the game hm.simulate_game plays."""
    for i, model in enumerate(hm.MODELS):
        p = fit["fits"][model]["params"]
        tables = hm._tables(task, model, p, cache)
        for s in range(3):
            secret = (37 * s + 11 * i) % task.mm.N
            a = hm.simulate_game(task, model, p, secret, np.random.default_rng([SEED, 99, i, s]), cache, tables)
            b = continue_game(task, model, p, [], secret, np.random.default_rng([SEED, 99, i, s]), tables)
            assert a == b, (model, s)


def positions(mm):
    rows = []
    for s in json.loads(STIMULI.read_text()):
        if s["condition"] not in ("Simple", "Max-EIG"):
            continue
        supplied = [(mm.index(g["guess"]), mm.encode(g["black"], g["white"])) for g in s["supplied"]]
        rows.append((s["stimulus_id"], supplied, mm.index(s["secret"])))
    return rows


def run_participant(args):
    procedure, idx = args
    task = hm.Task()
    cache = hm.BoundedCache(CACHE)
    fit = json.loads((FITS.with_name(FITS.name + SUFFIX[procedure]) / f"participant_{idx:02d}.json").read_text())
    if idx == 0:
        check_against_simulate_game(task, cache, fit)
    pos = positions(task.mm)
    rows = []
    for i, model in enumerate(hm.MODELS):
        p = fit["fits"][model]["params"]
        tables = hm._tables(task, model, p, cache)
        rng = np.random.default_rng([SEED, list(SUFFIX).index(procedure), idx, i])
        for sid, supplied, secret in pos:
            for rep in range(REPS):
                g = continue_game(task, model, p, supplied, secret, rng, tables)
                rows.append((model, idx, sid, rep, len(g), int(g[-1][1][0] == task.mm.P)))
    return rows


def run(procedure, workers):
    n = len(list(FITS.with_name(FITS.name + SUFFIX[procedure]).glob("participant_*.json")))
    with Pool(workers) as pool:
        parts = pool.map(run_participant, [(procedure, i) for i in range(n)])
    path = OUT.with_name(OUT.name + SUFFIX[procedure] + ".csv")
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["model", "participant", "stimulus", "rep", "guesses_made", "solved"])
        for rows in parts:
            w.writerows(rows)
    print(path, sum(map(len, parts)), "games")


def summarize(procedure):
    from mastermind.engine import get_game

    mm = get_game(4, 4)
    stimuli = json.loads(STIMULI.read_text())
    by_id = {s["stimulus_id"]: s for s in stimuli}
    human = human_e1(mm, stimuli)
    h_ci, h_draws = boot_ci(human, np.random.default_rng(0))  # people's stream in analyze_b1
    b1 = json.loads((ROOT / "results/study_b/b1_summary.json").read_text())["humans"]
    assert h_ci == b1["ci95"] and round(effect(human), 2) == b1["signature_effect_maxeig_minus_simple"]

    sim = pd.read_csv(OUT.with_name(OUT.name + SUFFIX[procedure] + ".csv"))
    sim["condition"] = sim.stimulus.map(lambda s: by_id[s]["condition"])
    sim["codes_remaining"] = sim.stimulus.map(lambda s: by_id[s]["codes_remaining"])
    sim["solved"] = sim.solved.astype(bool)
    sim["guesses"] = np.where(sim.solved, sim.guesses_made, UNSOLVED)

    def measures(df):
        one = df[(df.condition == "Max-EIG") & (df.codes_remaining == 1)]
        return {"games": int(len(df)),
                "solve_rate_by_condition": df.groupby("condition").solved.mean().round(3).to_dict(),
                "mean_guesses_by_condition": df.groupby("condition").guesses.mean().round(2).to_dict(),
                "maxeig_minus_simple": round(effect(df), 2),
                "maxeig_minus_simple_solved_games_only": round(effect_solved(df), 2),
                "one_code_subset": {"games": int(len(one)), "mean_guesses": round(float(one.guesses.mean()), 2),
                                    "solve_rate": round(float(one.solved.mean()), 3)}}

    hum = human[human.condition.isin(["Simple", "Max-EIG"])]
    out = {"status": "post hoc (chosen after Study A's results were seen); measures fixed before the first run",
           "procedure": procedure,
           "design": (f"each Experiment 3 participant's fitted parameters ({procedure} fits) continue each of the "
                      f"{sim.stimulus.nunique()} Experiment 1 positions with a supplied history {REPS} times; "
                      f"guesses after the history, unsolved = {UNSOLVED} (limit {MAX_GUESSES}); bootstrap over "
                      "positions within condition, 20,000 resamples, as for people in analyze_b1"),
           "participants": int(sim.participant.nunique()),
           "games_per_position_per_model": int(sim.groupby(["model", "stimulus"]).size().median()),
           "humans": {**measures(hum), "ci95": h_ci},
           "ideal_player_effect": round(float(hum.groupby("stimulus").first().groupby("condition").ideal.mean()
                                              .pipe(lambda m: m["Max-EIG"] - m["Simple"])), 2),
           "models": {}}
    for model in hm.MODELS:
        df = sim[sim.model == model]
        ci, draws = boot_ci(df, np.random.default_rng([0, zlib.crc32(f"{model}_e1_simulation{SUFFIX[procedure]}".encode())]))
        diff = draws - h_draws
        res = measures(df)
        res["ci95"] = ci
        res["difference_from_humans"] = {"estimate": round(effect(df) - effect(human), 2),
                                         "ci95": [round(float(np.percentile(diff, 2.5)), 2),
                                                  round(float(np.percentile(diff, 97.5)), 2)]}
        out["models"][model] = res
    path = ROOT / f"results/study_a/e1_simulation{SUFFIX[procedure]}.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["run", "summarize"])
    ap.add_argument("--procedure", choices=list(SUFFIX), default="converged")
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    a = ap.parse_args()
    if a.command == "run":
        run(a.procedure, a.workers)
    else:
        summarize(a.procedure)


if __name__ == "__main__":
    main()
