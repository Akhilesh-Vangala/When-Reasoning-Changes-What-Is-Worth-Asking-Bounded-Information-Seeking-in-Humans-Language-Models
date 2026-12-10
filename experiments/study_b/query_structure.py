"""B1 free play, post hoc descriptive: how many distinct colors each guess uses, with and without the first guess.

Status. Post hoc and descriptive, added after the B1 results were seen. Nothing here is a test.

Why. People's simplest queries use a single color. Models' first guesses largely copy the example codes in the prompt
(1122 and 1234), so a comparison that includes first guesses could reflect the prompt rather than a preference. This
file gives the shares of guesses with 1, 2, 3 and 4 distinct colors over all guesses (as in b1_summary.json), over
first guesses only, and over every guess after the first, for people (Experiment 3), the ideal player and each model.
Invalid turns are left out, as in analyze_b1.

  python experiments/study_b/query_structure.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments/study_b"))
sys.path.insert(0, str(ROOT / "experiments/study_a"))
from mastermind.engine import get_game  # noqa: E402
from mastermind.states import load_human_games, n_distinct  # noqa: E402
from analyze_b1 import free_play_games  # noqa: E402

SUMMARY = ROOT / "results/study_b/b1_summary.json"
OUT = ROOT / "results/study_b/b1_query_structure.json"


def shares(xs):
    return {k: round(xs.count(k) / len(xs), 3) for k in (1, 2, 3, 4)}


def structure(mm, games):
    games = [g for g in games if g]
    first = [n_distinct(mm, g[0][0]) for g in games]
    later = [n_distinct(mm, q) for g in games for q, _ in g[1:]]
    return {"games": len(games), "guesses": len(first) + len(later), "later_guesses": len(later),
            "all_guesses": shares(first + later), "first_guess": shares(first), "after_first_guess": shares(later)}


def main():
    mm = get_game(4, 4)
    summary = json.loads(SUMMARY.read_text())
    agents = {"people": (load_human_games(mm), summary["humans_free_play_E3"]),
              "ideal_player": ([mm.play_greedy_eig(s) for s in range(mm.N)], summary["ideal_free_play"])}
    for m, res in summary.items():
        if isinstance(res, dict) and res.get("free_play"):
            agents[m] = (free_play_games(mm, m)[1], res["free_play"])

    out = {"status": "post hoc, descriptive",
           "measure": "share of guesses using 1, 2, 3 or 4 distinct colors; invalid turns left out",
           "agents": {}}
    for name, (games, reported) in agents.items():
        s = structure(mm, games)
        # self-check: the all-guess and first-guess shares reproduce b1_summary.json
        assert s["all_guesses"] == {k: reported["distinct_colors_per_guess"][str(k)] for k in (1, 2, 3, 4)}, name
        assert s["first_guess"] == {k: reported["distinct_colors_first_guess"][str(k)] for k in (1, 2, 3, 4)}, name
        out["agents"][name] = s
    single_later = {n: a["after_first_guess"][1] for n, a in out["agents"].items() if n not in ("people", "ideal_player")}
    out["single_color_after_first_guess"] = {"people": out["agents"]["people"]["after_first_guess"][1],
                                             "models_min": min(single_later.values()), "models_max": max(single_later.values())}
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["single_color_after_first_guess"]))


if __name__ == "__main__":
    main()
