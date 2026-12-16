"""Study A, post hoc descriptive: do people come to ask simple questions over their ten free-play games?

Cheyette et al. report that players learned to open with single-color guesses. This script counts single-color guesses
by game number (1 to 10) in Experiment 3, for people and for the simulated games of the fitted human models, which
play the same secrets in the same order (e3_simulation[_converged].csv). It runs no new simulation.

The fitted models have one set of parameters per person and keep no memory between games, so their share cannot change
with practice except by chance and through the order of the secrets. The comparison shows what a static model leaves
out; it is not a test that such a model could pass.

Measures
  share_by_game       share of all guesses in a game with that number that use a single color, pooled over people, as
                      in the overall share of b1_summary.json and e3_simulation[_converged].json; 95% intervals from
                      a bootstrap over the 39 people (20,000 resamples)
  late_minus_early    the share in games 6-10 minus the share in games 1-5, with the same bootstrap
  first_guess_by_game share of games whose first guess uses a single color
  three_single_color_openings_by_game
                      share of games whose first three guesses are three different single-color codes. The
                      author-hosted manuscript of Cheyette et al. (2025) reports 11% in the first game and 51% in the
                      last for this strategy; the released data do not give these values, and the released scripts do
                      not define the count.

Status: post hoc and descriptive, chosen after Study A's results were seen.

  python experiments/study_a/simple_queries_by_game.py

Writes results/study_a/e3_simple_queries_by_game.json.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments/study_a"))
from mastermind import human_models as hm  # noqa: E402
from mastermind.engine import get_game  # noqa: E402
from mastermind.states import n_distinct  # noqa: E402
from simulate_e3 import N_BOOT, fit_files, people_games  # noqa: E402

SIM = ROOT / "results/study_a/e3_simulation"
OUT = ROOT / "results/study_a/e3_simple_queries_by_game.json"
SUFFIX = {"converged": "_converged", "greedy": ""}
GAMES = 10


def r3(x):
    return round(float(x), 3)


def summary(counts, opens, boot):
    """counts: people x games x (single-color guesses, guesses); opens: people x games x (first guess, three openings,
    games played)."""
    draws = counts[boot].sum(1)  # resamples x games x 2
    share = draws[..., 0] / draws[..., 1]
    half = lambda c: c[..., 5:, 0].sum(-1) / c[..., 5:, 1].sum(-1) - c[..., :5, 0].sum(-1) / c[..., :5, 1].sum(-1)  # noqa: E731
    total = counts.sum(0)
    o = opens.sum(0)
    own = half(counts)
    return {
        "share_all_games": r3(total[:, 0].sum() / total[:, 1].sum()),
        "share_by_game": [r3(v) for v in total[:, 0] / total[:, 1]],
        "share_by_game_ci95": [[r3(np.percentile(share[:, g], q)) for q in (2.5, 97.5)] for g in range(GAMES)],
        "late_minus_early": {"estimate": r3(half(total)), "ci95": [r3(np.percentile(half(draws), q)) for q in (2.5, 97.5)],
                             "people_up": int((own > 0).sum()), "people_down": int((own < 0).sum())},
        "first_guess_by_game": [r3(v) for v in o[:, 0] / o[:, 2]],
        "three_single_color_openings_by_game": [r3(v) for v in o[:, 1] / o[:, 2]],
    }


def tally(games_by_person):
    """games_by_person: for each person, (game number, [query, ...]) pairs."""
    mm = get_game(4, 4)
    counts = np.zeros((len(games_by_person), GAMES, 2))
    opens = np.zeros((len(games_by_person), GAMES, 3))
    for i, games in enumerate(games_by_person):
        for g, queries in games:
            single = [n_distinct(mm, q) == 1 for q in queries]
            counts[i, g] += sum(single), len(single)
            three = len(queries) >= 3 and all(single[:3]) and len(set(queries[:3])) == 3
            opens[i, g] += single[0], three, 1
    return counts, opens


def main():
    mm = get_game(4, 4)
    people = people_games(mm)
    uids = [json.loads(f.read_text())["uniqueid"] for f in fit_files("converged")]
    boot = np.random.default_rng(0).integers(len(uids), size=(N_BOOT, len(uids)))
    b1 = json.loads((ROOT / "results/study_b/b1_summary.json").read_text())["humans_free_play_E3"]
    res = summary(*tally([[(g, [q for q, _ in game]) for g, (_, game) in enumerate(people[u])] for u in uids]), boot)
    assert res["share_all_games"] == b1["distinct_colors_per_guess"]["1"]
    out = {"status": "post hoc, descriptive (chosen after Study A's results were seen)",
           "measure": "share of guesses that use a single color, by game number (1 to 10) in Experiment 3's free play",
           "bootstrap": f"over the {len(uids)} people ({N_BOOT:,} resamples)",
           "people": res, "models": {}}
    for procedure, suffix in SUFFIX.items():
        stored = json.loads(Path(f"{SIM}{suffix}.json").read_text())["models"]
        rows = {m: [[] for _ in uids] for m in hm.MODELS}
        for r in csv.DictReader(open(f"{SIM}{suffix}.csv")):
            queries = [mm.index([int(c) for c in move.split(":")[0]]) for move in r["guesses"].split()]
            rows[r["model"]][int(r["participant"])].append((int(r["game"]), queries))
        out["models"][procedure] = {}
        for m, games in rows.items():
            s = summary(*tally(games), boot)
            assert s["share_all_games"] == stored[m]["distinct_colors_per_guess"]["1"], (procedure, m)
            out["models"][procedure][m] = s
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    show = {"people": res, **{f"{p} {m}": v for p, d in out["models"].items() for m, v in d.items()}}
    for k, v in show.items():
        print(f"{k:20s}", v["share_by_game"], v["late_minus_early"], "openings", v["three_single_color_openings_by_game"][0],
              v["three_single_color_openings_by_game"][-1], "first", v["first_guess_by_game"][0], v["first_guess_by_game"][-1])


if __name__ == "__main__":
    main()
