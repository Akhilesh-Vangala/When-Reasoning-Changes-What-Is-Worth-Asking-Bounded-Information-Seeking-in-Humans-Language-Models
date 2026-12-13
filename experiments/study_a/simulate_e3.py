"""Study A, post hoc: do the fitted human models play the way people do in free play?

A fitted model should produce the behavior it was fitted to, not only assign it a high likelihood. Each Experiment 3
participant's fitted parameters (unbounded, leaky and bounded) play that participant's own 10 games, with the same
secrets, from the first guess, 5 times each: 50 games per participant and model, 1,950 per model.
- Play follows the model's choice rule (mastermind.human_models.simulate_game).
- People had a 15-guess limit, and so do the models.
- Both fitting procedures are run: converged (primary) and the paper's greedy search.

Measures (computed by the same functions as for people and the language models; nothing here is a test):
- every measure of `play_measures` in experiments/study_b/analyze_b1.py: solve rate, guesses to solve, information
  per guess, the share of guesses still possible, the share of guesses using 1-4 distinct colors (all guesses and
  first guesses), and EIG and V* relative to the best query;
- the share of guesses using 1-4 distinct colors after the first guess (`structure` in
  experiments/study_b/query_structure.py);
- for three headline measures, the model minus people, with a 95% CI from a paired bootstrap over the 39
  participants (each resample takes the same people for both; 20,000 resamples). The measures are the single-color
  share of all guesses, the single-color share after the first guess, and EIG relative to the best query.
These measures were fixed before the first run.

Status: post hoc, chosen after Study A's results were seen; descriptive.

  python experiments/study_a/simulate_e3.py run --procedure converged      # simulation, parallel over participants
  python experiments/study_a/simulate_e3.py run --procedure greedy
  python experiments/study_a/simulate_e3.py summarize --procedure converged
  python experiments/study_a/simulate_e3.py summarize --procedure greedy

`run` writes results/study_a/e3_simulation[_converged].csv (one row per simulated game, guesses as
code:black-white). `summarize` writes results/study_a/e3_simulation[_converged].json.
"""
import argparse
import ast
import csv
import json
import os
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from mastermind import human_models as hm  # noqa: E402
from mastermind.engine import get_game  # noqa: E402
from mastermind.states import HUMAN_E3, HUMAN_E3_CLEAN, load_human_games, n_distinct  # noqa: E402

sys.path.insert(0, str(ROOT / "experiments/study_b"))
from analyze_b1 import play_measures  # noqa: E402
from query_structure import structure  # noqa: E402

FITS = ROOT / "results/study_a/e3_fits"
CACHE = ROOT / "data/model_cache/bounded_cache_v1.npz"
OUT = ROOT / "results/study_a/e3_simulation"
SUFFIX = {"greedy": "", "converged": "_converged"}
REPS = 5
MAX_GUESSES = 15
SEED = 2027
N_BOOT = 20000


def people_games(mm):
    """Each cleaned participant's games, keyed by uniqueid: [(secret, [(guess, (black, white)), ...]), ...]."""
    keep = {r["uniqueid"] for r in csv.DictReader(open(HUMAN_E3_CLEAN)) if r["game"] == "Mastermind"}
    rows = defaultdict(list)
    for r in csv.DictReader(open(HUMAN_E3)):
        if r["uniqueid"] in keep:
            rows[(r["uniqueid"], r["trial_id"])].append(r)
    out = defaultdict(list)
    for (uid, trial), rs in sorted(rows.items(), key=lambda kv: (kv[0][0], int(kv[0][1]))):
        rs.sort(key=lambda r: int(r["guess_number"]))
        secrets = {r["true_code"] for r in rs}
        assert len(secrets) == 1
        game = [(mm.index(ast.literal_eval(r["guess"])), (int(r["n_green"]), int(r["n_yellow"]))) for r in rs]
        out[uid].append((mm.index(ast.literal_eval(secrets.pop())), game))
    return dict(out)


def fit_files(procedure):
    return sorted(FITS.with_name(FITS.name + SUFFIX[procedure]).glob("participant_*.json"))


def run_participant(args):
    procedure, path = args
    task = hm.Task()
    cache = hm.BoundedCache(CACHE)
    fit = json.loads(Path(path).read_text())
    idx = fit["participant"]
    secrets = [s for s, _ in people_games(task.mm)[fit["uniqueid"]]]
    rows = []
    for i, model in enumerate(hm.MODELS):
        p = fit["fits"][model]["params"]
        tables = hm._tables(task, model, p, cache)
        rng = np.random.default_rng([SEED, list(SUFFIX).index(procedure), idx, i])
        for g, secret in enumerate(secrets):
            for rep in range(REPS):
                game = hm.simulate_game(task, model, p, secret, rng, cache, tables, max_guesses=MAX_GUESSES)
                moves = " ".join(f"{task.mm.to_str(q)}:{b}-{w}" for q, (b, w) in game)
                rows.append((model, idx, g, rep, task.mm.to_str(secret), moves))
    return rows


def run(procedure, workers):
    files = fit_files(procedure)
    with Pool(workers) as pool:
        parts = pool.map(run_participant, [(procedure, str(f)) for f in files])
    path = OUT.with_name(OUT.name + SUFFIX[procedure] + ".csv")
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["model", "participant", "game", "rep", "secret", "guesses"])
        for rows in parts:
            w.writerows(rows)
    print(path, sum(map(len, parts)), "games")


def per_guess(mm, games):
    """Per guess: distinct colors, whether it is a first guess, and EIG relative to the best query (None once a
    single code is left), computed as in play_measures."""
    out = []
    for g in games:
        mask = np.ones(mm.N, bool)
        for t, (q, (b, w)) in enumerate(g):
            rel = None
            if mask.sum() > 1:
                e = mm.eig(mask)
                rel = e[q] / e.max()
            out.append((n_distinct(mm, q), t == 0, rel))
            mask = mm.consistent([(q, (b, w))], mask)
    return out


def headline_counts(mm, games):
    """Sums and counts for the three headline measures, for one participant's games."""
    g = per_guess(mm, games)
    later = [x for x in g if not x[1]]
    rel = [x[2] for x in g if x[2] is not None]
    return np.array([sum(x[0] == 1 for x in g), len(g),
                     sum(x[0] == 1 for x in later), len(later),
                     sum(rel), len(rel)], float)


def ratios(c):
    return np.stack([c[..., 0] / c[..., 1], c[..., 2] / c[..., 3], c[..., 4] / c[..., 5]], -1)


def summarize(procedure):
    mm = get_game(4, 4)
    people = people_games(mm)
    fits = [json.loads(f.read_text()) for f in fit_files(procedure)]
    uids = [f["uniqueid"] for f in fits]
    assert sorted(uids) == sorted(people)

    human_games = [g for u in uids for _, g in people[u]]
    b1 = json.loads((ROOT / "results/study_b/b1_summary.json").read_text())["humans_free_play_E3"]
    qs = json.loads((ROOT / "results/study_b/b1_query_structure.json").read_text())["agents"]["people"]
    ref = play_measures(mm, load_human_games(mm))
    assert play_measures(mm, human_games) == ref and {k: ref[k] for k in ("solve_rate", "eig_relative_to_max_mean")} == \
        {k: b1[k] for k in ("solve_rate", "eig_relative_to_max_mean")}
    s_people = structure(mm, human_games)
    assert {str(k): v for k, v in s_people["after_first_guess"].items()} == {str(k): v for k, v in qs["after_first_guess"].items()}

    sim = defaultdict(lambda: defaultdict(list))
    for r in csv.DictReader(open(OUT.with_name(OUT.name + SUFFIX[procedure] + ".csv"))):
        moves = []
        for m in r["guesses"].split():
            code, fb = m.split(":")
            b, w = fb.split("-")
            moves.append((mm.index([int(c) for c in code]), (int(b), int(w))))
        sim[r["model"]][int(r["participant"])].append(moves)

    rng = np.random.default_rng(0)
    boot = rng.integers(len(fits), size=(N_BOOT, len(fits)))
    c_people = np.stack([headline_counts(mm, [g for _, g in people[u]]) for u in uids])
    names = ["single_color_share_all_guesses", "single_color_share_after_first_guess", "eig_relative_to_max_mean"]

    def headline(c, measures, after_first):
        point = ratios(c.sum(0))
        h = {n: round(float(v), 3) for n, v in zip(names, point)}
        # the per-participant counts reproduce the pooled measures
        assert h == {names[0]: measures["distinct_colors_per_guess"][1], names[1]: after_first[1],
                     names[2]: measures["eig_relative_to_max_mean"]}, h
        return h

    out = {"status": "post hoc (chosen after Study A's results were seen); descriptive; measures fixed before the "
                     "first run",
           "procedure": procedure,
           "design": (f"each Experiment 3 participant's fitted parameters ({procedure} fits) play that participant's "
                      f"own games (same secrets) {REPS} times from the first guess, limit {MAX_GUESSES} guesses; "
                      "measures from analyze_b1.play_measures and query_structure.structure; model minus people with "
                      f"a paired bootstrap over participants ({N_BOOT:,} resamples)"),
           "participants": len(fits),
           "people": {**ref, "after_first_guess": s_people["after_first_guess"],
                      "headline": headline(c_people, ref, s_people["after_first_guess"])},
           "models": {}}
    for model in hm.MODELS:
        games = [g for f in fits for g in sim[model][f["participant"]]]
        c_model = np.stack([headline_counts(mm, sim[model][f["participant"]]) for f in fits])
        res = play_measures(mm, games)
        res["after_first_guess"] = structure(mm, games)["after_first_guess"]
        res["headline"] = headline(c_model, res, res["after_first_guess"])
        diff = ratios(c_model[boot].sum(1)) - ratios(c_people[boot].sum(1))
        point = ratios(c_model.sum(0)) - ratios(c_people.sum(0))
        res["minus_people"] = {n: {"estimate": round(float(point[j]), 3),
                                   "ci95": [round(float(np.percentile(diff[:, j], 2.5)), 3),
                                            round(float(np.percentile(diff[:, j], 97.5)), 3)]}
                               for j, n in enumerate(names)}
        out["models"][model] = res
    path = ROOT / f"results/study_a/e3_simulation{SUFFIX[procedure]}.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({m: {"solve_rate": v["solve_rate"], "guesses_to_solve": v["guesses_to_solve"],
                          **v["headline"], "minus_people": v["minus_people"]} for m, v in out["models"].items()}, indent=1))
    print("people", out["people"]["headline"], out["people"]["solve_rate"], out["people"]["guesses_to_solve"])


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
