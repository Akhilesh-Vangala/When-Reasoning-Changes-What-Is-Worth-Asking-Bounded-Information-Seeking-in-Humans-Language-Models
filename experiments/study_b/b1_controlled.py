"""B1, exploratory: the Max-EIG minus Simple effect under Study A's controlled specification, for people, the ideal
player and every model, on the same 113 Simple and Max-EIG positions of Experiment 1.

Status. Post hoc and exploratory: the specification was chosen after the B1 results were seen. It is the one Study A
reports for people (`controlled_effect.controlled` in results/study_a/e1_reproduction.json). The planned B1 result
(results/study_b/b1_summary.json, results/primary_tests.json) is unchanged.

Why. The raw contrast (mean guesses after Max-EIG histories minus after Simple ones) mixes the cost of a complex
history with how much uncertainty the history leaves. Max-EIG histories leave fewer codes, so an ideal player is
faster after them. Study A removes this by controlling for the number of supplied guesses and log2 of the codes left.

Specification. Guesses after the supplied history (unsolved = 16, as in analyze_b1) ~ Max-EIG + number of supplied
guesses + log2(codes remaining); ordinary least squares on all Simple and Max-EIG games; standard errors clustered by
position. People are also given with Study A's clustering by participant (it must reproduce 2.41 [1.34, 3.48]).

Sections of the output
  controlled          every agent. Intervals and p-values only where the solve-rate rule allows inference (people,
                      and models solving at least half of their free-play games); point estimates for the others.
  reference           the ideal player (greedy maximum-EIG continuation from each position) and an agent that ignores
                      the supplied history (the same player started from scratch on the same secret)
  gpt_oss_vs_people   paired bootstrap over positions: difference and share of people's effect
  gpt_oss_robustness  people and gpt-oss under alternative specifications
  unsolved_scoring    every agent with unsolved games scored 16, 20 or 25, plus solve rates
  hazard              discrete-time model of solving on each turn with the same controls (censoring-aware)
  capability          descriptive: models ordered by free-play query quality and by solve rate; Spearman with an
                      exact permutation p over the six models
  self_check          raw contrasts reproduce b1_summary.json; people's participant-clustered estimate reproduces
                      Study A

  python experiments/study_b/b1_controlled.py
"""
import itertools
import json
import sys
import warnings
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments/study_b"))
sys.path.insert(0, str(ROOT / "experiments/study_a"))
from mastermind.engine import get_game  # noqa: E402
from analyze_b1 import human_e1, model_e1, effect  # noqa: E402
from e1_reproduction import load_games  # noqa: E402

OUT = ROOT / "results/study_b/b1_controlled.json"
CONDS = ["Simple", "Max-EIG"]
CONTROLS = "maxeig + n_supplied + log2_remaining"
N_BOOT = 20000
GPT = "gpt-oss-120b"
LABEL = {"humans": "people", "claude-haiku-5-5": "Claude Haiku 5.5", "claude-opus-5-5": "Claude Opus 5.5",
         "gpt-oss-120b": "gpt-oss-120b", "olmo2-32b": "OLMo-2-32B", "phi-4": "Phi-4", "qwen3-32b": "Qwen3-32B"}


def r3(x):
    return round(float(x), 3)


def p4(x):
    """p-values to 4 significant figures, so reruns give identical files."""
    return float(f"{float(x):.4g}")


def add_position(df, by_id, unsolved=16):
    """Restrict to Simple and Max-EIG games and attach the position's controls."""
    d = df[df.condition.isin(CONDS)].copy()
    d["maxeig"] = (d.condition == "Max-EIG").astype(float)
    d["n_supplied"] = [len(by_id[s]["supplied"]) for s in d.stimulus]
    d["log2_remaining"] = [float(np.log2(by_id[s]["codes_remaining"])) for s in d.stimulus]
    d["guesses"] = np.where(d.solved, d.guesses, unsolved).astype(float)
    return d.reset_index(drop=True)


def ols(d, formula=f"guesses ~ {CONTROLS}", cluster="stimulus", term="maxeig"):
    fit = smf.ols(formula, data=d).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d[cluster])[0]})
    lo, hi = fit.conf_int().loc[term]
    return {"estimate": r3(fit.params[term]), "se": r3(fit.bse[term]), "ci95": [r3(lo), r3(hi)],
            "p": p4(fit.pvalues[term]), "games": int(len(d)), "positions": int(d.stimulus.nunique())}


def point(d, formula=f"guesses ~ {CONTROLS}", term="maxeig"):
    return r3(smf.ols(formula, data=d).fit().params[term])


def mixed(d):
    """Random intercept for each position, same fixed effects."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        res = smf.mixedlm(f"guesses ~ {CONTROLS}", d, groups=d["stimulus"]).fit(reml=False)
    b, se = float(res.params["maxeig"]), float(res.bse["maxeig"])
    return {"estimate": r3(b), "ci95": [r3(b - 1.96 * se), r3(b + 1.96 * se)], "p": p4(res.pvalues["maxeig"])}


def moments(d):
    """Per position: X'X and X'y of the controlled design, so the bootstrap can resample positions quickly."""
    X = np.column_stack([np.ones(len(d)), d.maxeig, d.n_supplied, d.log2_remaining])
    y = d.guesses.to_numpy(float)
    out = {}
    for s, idx in d.groupby("stimulus").indices.items():
        out[s] = (X[idx].T @ X[idx], X[idx].T @ y[idx])
    return out


def paired_bootstrap(dfs, rng, n=N_BOOT, chunk=2000):
    """Resample positions with replacement within condition; refit every agent on the same resampled positions.
    Returns {agent: array of Max-EIG coefficients}."""
    mom = {a: moments(d) for a, d in dfs.items()}
    cond_of = dfs[next(iter(dfs))].groupby("stimulus").condition.first()
    pos = {c: sorted(cond_of[cond_of == c].index) for c in CONDS}
    for a, m in mom.items():
        assert set(m) == set(cond_of.index), f"{a}: positions differ"
    draws = {a: [] for a in dfs}
    for start in range(0, n, chunk):
        k = min(chunk, n - start)
        picks = [rng.integers(len(pos[c]), size=(k, len(pos[c]))) for c in CONDS]
        for a, m in mom.items():
            XtX = np.zeros((k, 4, 4))
            Xty = np.zeros((k, 4))
            for c, pk in zip(CONDS, picks):
                A = np.stack([m[s][0] for s in pos[c]])
                b = np.stack([m[s][1] for s in pos[c]])
                XtX += A[pk].sum(1)
                Xty += b[pk].sum(1)
            draws[a].append(np.linalg.solve(XtX, Xty[..., None])[:, 1, 0])
    return {a: np.concatenate(v) for a, v in draws.items()}


def pct(x):
    return [r3(np.percentile(x, 2.5)), r3(np.percentile(x, 97.5))]


def hazard(d):
    """Person-period data, one row per turn at risk; solved on that turn or not. An unsolved game is censored after
    the last guess actually made. Turn dummies (10+ pooled), Max-EIG and the two position controls; standard errors
    clustered by position. Negative = slower to solve after Max-EIG histories (the human direction)."""
    rows = []
    for gid, r in enumerate(d.itertuples()):
        for t in range(1, r.turns + 1):
            rows.append({"stimulus": r.stimulus, "turn": t, "maxeig": r.maxeig, "n_supplied": r.n_supplied,
                         "log2_remaining": r.log2_remaining, "event": int(r.solved and t == r.turns)})
    pp = pd.DataFrame(rows)
    X = pd.get_dummies(pp["turn"].clip(upper=10), prefix="t", drop_first=True, dtype=float)
    X = sm.add_constant(X.assign(maxeig=pp.maxeig, n_supplied=pp.n_supplied, log2_remaining=pp.log2_remaining))
    res = sm.GLM(pp["event"], X, family=sm.families.Binomial()).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(pp["stimulus"])[0]})
    return {"log_odds_maxeig": r3(res.params["maxeig"]), "se": r3(res.bse["maxeig"]), "p": p4(res.pvalues["maxeig"])}


def exact_spearman(x, y):
    """Spearman rho and the exact two-sided permutation p (all orderings of six models)."""
    rho = spearmanr(x, y).statistic
    perms = [spearmanr(x, p).statistic for p in itertools.permutations(y)]
    p = np.mean([abs(r) >= abs(rho) - 1e-12 for r in perms])
    return {"rho": r3(rho), "p_exact": p4(p), "permutations": len(perms)}


def main():
    mm = get_game(4, 4)
    stimuli = json.loads((ROOT / "data/stimuli/e1_stimuli.json").read_text())
    by_id = {s["stimulus_id"]: s for s in stimuli}
    b1 = json.loads((ROOT / "results/study_b/b1_summary.json").read_text())
    study_a = json.loads((ROOT / "results/study_a/e1_reproduction.json").read_text())["controlled_effect"]
    models = sorted(f.name[:-len("_e1_T0.jsonl")] for f in (ROOT / "results/study_b/b1").glob("*_e1_T0.jsonl"))

    raw = {"humans": human_e1(mm, stimuli)}
    raw["humans"]["participant"] = [g["uniqueid"] for g in load_games(mm)]  # same order as human_e1
    for m in models:
        raw[m] = model_e1(m, stimuli)
    eligible = {"humans": True, **{m: bool(b1[m]["eligible_for_inference"]) for m in models}}

    # Reference agents: one deterministic game per position
    pos = [s for s in stimuli if s["condition"] in CONDS]
    ref = {
        "ideal_player": pd.DataFrame([{"stimulus": s["stimulus_id"], "condition": s["condition"],
                                       "guesses": s["ideal_guesses_to_solve"], "solved": True} for s in pos]),
        "history_ignoring_player": pd.DataFrame([{"stimulus": s["stimulus_id"], "condition": s["condition"],
                                                  "guesses": len(mm.play_greedy_eig(mm.index(s["secret"]))),
                                                  "solved": True} for s in pos]),
    }

    out = {
        "status": "exploratory, post hoc: specification chosen after the B1 results were seen; the planned B1 "
                  "result (b1_summary.json, primary_tests.json) is unchanged",
        "specification": f"OLS, guesses (unsolved = 16) ~ {CONTROLS}; Simple and Max-EIG games; standard errors "
                         "clustered by position. Study A's specification for people (results/study_a).",
        "note": "estimate = extra guesses after Max-EIG histories, holding the number of supplied guesses and the codes "
                "they leave fixed. Positive = the human cost of complex feedback; 0 = no cost.",
        "solve_rate_rule": "intervals and p-values only for people and for models solving at least half of their "
                           "free-play games (gpt-oss, Haiku, Opus); point estimates for the others",
    }

    # 1. Controlled estimate, every agent
    data = {a: add_position(d, by_id) for a, d in raw.items()}
    ctrl = {}
    for a, d in data.items():
        row = {"label": LABEL[a], "eligible_for_inference": eligible[a],
               "solve_rate_by_condition": {c: r3(d[d.condition == c].solved.mean()) for c in CONDS},
               "raw_maxeig_minus_simple": round(effect(d), 2)}
        if eligible[a]:
            row["controlled"] = ols(d)
        else:
            row["controlled"] = {"estimate": point(d), "games": int(len(d)), "note": "point estimate only (below the solve-rate rule)"}
        ctrl[a] = row
    ctrl["humans"]["controlled_clustered_by_participant"] = ols(data["humans"], cluster="participant")
    out["controlled"] = ctrl

    # 2. Reference agents
    out["reference"] = {}
    for a, d in ref.items():
        d = add_position(d, by_id)
        out["reference"][a] = {"controlled": ols(d), "raw_maxeig_minus_simple": round(effect(d), 2)}
    out["reference"]["ideal_player"]["note"] = "greedy maximum-EIG continuation from each position (the B1 'ideal' column)"
    out["reference"]["history_ignoring_player"]["note"] = (
        "the same player started from scratch on each position's secret, ignoring the supplied history: "
        "what an agent unaffected by the history scores")

    # 3. gpt-oss vs people, paired over positions
    rng = np.random.default_rng([0, zlib.crc32(b"b1_controlled")])
    draws = paired_bootstrap({"humans": data["humans"], GPT: data[GPT]}, rng)
    h_est, g_est = ctrl["humans"]["controlled"]["estimate"], ctrl[GPT]["controlled"]["estimate"]
    out["gpt_oss_vs_people"] = {
        "people": h_est, "gpt_oss": g_est,
        "people_bootstrap_ci95": pct(draws["humans"]), "gpt_oss_bootstrap_ci95": pct(draws[GPT]),
        "difference": {"estimate": r3(g_est - h_est), "ci95": pct(draws[GPT] - draws["humans"])},
        "share_of_people": {"estimate": r3(g_est / h_est), "ci95": pct(draws[GPT] / draws["humans"])},
        "method": f"paired bootstrap: positions resampled within condition ({N_BOOT} resamples); both refit on the same "
                  "resampled positions",
    }

    # 4. Robustness of gpt-oss's estimate (people alongside)
    rob = {}
    for a in ("humans", GPT):
        d16 = data[a]
        r = {"focal": ctrl[a]["controlled"]["estimate"]}
        for u in (20, 25):
            r[f"unsolved_scored_{u}"] = ols(add_position(raw[a], by_id, unsolved=u))["estimate"]
        # Cheyette et al.'s regression: guesses as made (unsolved not imputed) ~ condition + initial entropy in nats
        dp = d16.assign(entropy_nats=d16.log2_remaining * np.log(2), made=d16.turns.astype(float))
        r["paper_specification"] = ols(dp, formula="made ~ maxeig + entropy_nats")["estimate"]
        r["without_one_code_positions"] = ols(d16[d16.log2_remaining > 0])["estimate"]
        r["cubic_in_log2_remaining"] = ols(d16, formula="guesses ~ maxeig + n_supplied + log2_remaining"
                                                         " + I(log2_remaining**2) + I(log2_remaining**3)")["estimate"]
        r["supplied_as_categories"] = ols(d16, formula="guesses ~ maxeig + C(n_supplied) + log2_remaining")["estimate"]
        r["mixed_model"] = mixed(d16)["estimate"]
        rob[a] = r
    alts = [k for k in rob[GPT] if k != "focal"]
    out["gpt_oss_robustness"] = {
        "rows": rob,
        "gpt_oss_range_over_alternatives": [min(rob[GPT][k] for k in alts), max(rob[GPT][k] for k in alts)],
        "note": "paper_specification: guesses as made, unsolved not imputed, ~ condition + initial entropy (nats), "
                "no control for the number of supplied guesses; without_one_code_positions drops positions with one "
                "code left; mixed_model adds a random intercept per position",
    }

    # 5. Unsolved scoring, every agent
    uns = {}
    for a in data:
        row = {"label": LABEL[a]}
        for u in (16, 20, 25):
            row[f"controlled_unsolved_{u}"] = point(add_position(raw[a], by_id, unsolved=u))
        one = data[a][(data[a].condition == "Max-EIG") & (data[a].log2_remaining == 0)]
        row["solve_rate_by_condition"] = ctrl[a]["solve_rate_by_condition"]
        row["one_code_solve_rate"] = r3(one.solved.mean())
        row["unsolved_share"] = r3((~data[a].solved).mean())
        uns[a] = row
    out["unsolved_scoring"] = {"rows": uns, "note": "point estimates; for models that rarely solve, the size depends "
                                                    "on the score given to unsolved games, so only the sign is read"}

    # 6. Hazard with the same controls
    hz = {}
    for a, d in data.items():
        h = hazard(d)
        hz[a] = h if eligible[a] else {"log_odds_maxeig": h["log_odds_maxeig"], "note": "point estimate only"}
    out["hazard"] = {"rows": hz, "uncontrolled_in_b1_summary": {a: b1[a]["hazard_check"]["log_odds_maxeig"]
                                                                  for a in ["humans"] + [m for m in models if eligible[m]]},
                     "note": "negative = slower to solve after Max-EIG histories (the human direction). The B1 "
                             "table's hazard has no position controls; Max-EIG histories leave fewer codes, which "
                             "speeds solving, so without controls that advantage hides part of the cost."}

    # 7. Capability (descriptive)
    cap = {r["model"]: r for r in b1["capability"]["models"]}
    est = [ctrl[m]["controlled"]["estimate"] for m in models]
    out["capability"] = {
        "rows": [{"model": LABEL[m], "eig_relative_to_max": cap[m]["eig_relative_to_max"],
                  "free_play_solve_rate": cap[m]["free_play_solve_rate"], "controlled": ctrl[m]["controlled"]["estimate"],
                  "eligible_for_inference": eligible[m]} for m in sorted(models, key=lambda m: cap[m]["eig_relative_to_max"])],
        "spearman_with_query_quality": exact_spearman([cap[m]["eig_relative_to_max"] for m in models], est),
        "spearman_with_solve_rate": exact_spearman([cap[m]["free_play_solve_rate"] for m in models], est),
        "note": "descriptive only: six models that differ in family, size and reasoning setting; three estimates are "
                "point estimates from models below the solve-rate rule",
    }

    # 8. Self-check
    for a in data:
        want = b1[a].get("signature_effect_maxeig_minus_simple", b1[a].get("descriptive", {}).get("maxeig_minus_simple"))
        assert ctrl[a]["raw_maxeig_minus_simple"] == want, (a, ctrl[a]["raw_maxeig_minus_simple"], want)
    sa = study_a["controlled"]
    mine = ctrl["humans"]["controlled_clustered_by_participant"]
    assert round(mine["estimate"], 2) == sa["max_eig_minus_simple"] and [round(x, 2) for x in mine["ci95"]] == sa["ci95"]
    out["self_check"] = {"raw_contrasts_match_b1_summary": sorted(data),
                         "people_participant_clustered_matches_study_a": sa}

    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
