"""An analysis planned for this version, run, and left out of the article.

It removed kept pairs from the main model and added pairs that had been left out, at the rates of disagreement between
the author and the screening. The author judged by four criteria. The screening also kept reviews and combined
interventions, which the instructions to the author did not mention. The rates therefore mix screening error with a difference in rules,
and the analysis does not show the effect of screening error. It is kept here for the record.
Run from the repository root: python -I v2/dropped_analysis.py. Writes v2/results/dropped_analysis.json."""
import json
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = runpy.run_path(str(HERE / "run.py"), run_name="v2")
import numpy as np  # noqa: E402

pd, model, Z, GROUPS = M["pd"], M["model"], M["Z"], M["GROUPS"]
DRAWS, SEED = 1000, 20261223


def pools(f, sc):
    """Food of each pair: kept; left out though a model had kept it; other pairs of foods with no kept study."""
    s = sc[sc.food_key.isin(f.food_key)]
    kept, out = s[s.final_label == "include"], s[s.final_label == "exclude"]
    first = (out.coder1 == "include") | (out.coder2 == "include")
    none = set(f.food_key) - set(kept.food_key)
    return kept.food_key.to_numpy(), out[first].food_key.to_numpy(), out[~first & out.food_key.isin(none)].food_key.to_numpy()


def screening_error(f, sc, beta, missed, n=DRAWS, fixed=None):
    """Main model with kept pairs removed and left-out pairs added at rates drawn from the author's reading."""
    rng, (kept, first, rest) = np.random.default_rng(SEED), pools(f, sc)
    point, full, p05, studies, zero = [], [], [], [], []
    for _ in range(n):
        a, b = fixed or (rng.beta(*beta["kept"]), rng.beta(*beta["first_kept_then_left_out"]))
        c = rng.beta(*beta["left_out_food_without_study"]) if missed else 0.0
        foods = np.concatenate([x[rng.random(len(x)) < rate] for x, rate in ((kept, a), (first, b), (rest, c))])
        r = model(f, pd.Series(foods).value_counts())
        t = r["adjusted"]
        se = (np.log(t["or_hi"]) - np.log(t["or_lo"])) / (2 * Z)
        point.append(t["or"])
        full.append(np.exp(rng.normal(t["beta"], se)))
        p05.append(t["p"] < .05)
        studies.append(r["studies"])
        zero.append(r["zero_foods"])
    q = lambda v: [float(x) for x in np.percentile(v, [50, 2.5, 97.5])]  # noqa: E731
    return {"pool_sizes": [len(kept), len(first), len(rest)], "draws": n, "or_point": q(point),
            "or_with_sampling_error": q(full), "share_p_below_05": float(np.mean(p05)), "studies": q(studies), "zero_foods": q(zero)}


text = {"dtype": str, "keep_default_na": False}
sc, f = pd.read_csv("data/screening.csv", **text), M["frame"](M["TIER_ORG"])
v = M["reading_summary"](pd.read_csv("v2/reading.csv", **text), sc, f, pd.read_csv("v2/energy_only.csv", **text))
beta = {g: (v[g]["yes"] + .5, v[g]["n"] - v[g]["yes"] + .5) for g in GROUPS}
out = {"disagreement_found": screening_error(f, sc, beta, False), "with_assumed_misses": screening_error(f, sc, beta, True)}
(HERE / "results" / "dropped_analysis.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out))
