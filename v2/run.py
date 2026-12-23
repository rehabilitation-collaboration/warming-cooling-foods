"""Analysis of the replacement version. Run from the repository root: python -I v2/run.py

Reads the published data and the model code of the first version (src/), v2/reading.csv (the author's reading) and
v2/energy_only.csv (kept pairs whose title and abstract name energy expenditure or metabolism but no other thermal
outcome; made from abstracts that are not shared). Writes v2/results/results.json."""
import json
import os
import sys
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from src.analysis import _read_counts, prepare_scatter_data  # noqa: E402
from src.claim_mapping import aggregate_axis_a, load_claims, load_sources  # noqa: E402
from src.definitions import TIER_INDIVIDUAL, TIER_ORG  # noqa: E402
from src.gap_models import prepare_model_frame, presence_logit  # noqa: E402

DRAWS, SEED, Z = 1000, 20261223, 1.959963984540054
GROUPS = ("kept", "first_kept_then_left_out", "left_out_food_without_study")


def frame(tier):
    """Foods of a source set with the number of sources that call each one warming or cooling (neutral not counted)."""
    f = prepare_scatter_data(load_claims(), load_sources(), _read_counts(), max_tier=tier)
    a = aggregate_axis_a(load_claims(), load_sources(), max_tier=tier).set_index("food_key")
    f["n_sources"] = f.food_key.map(a.n_warm + a.n_cool).astype(int)
    return f[f.n_sources > 0].reset_index(drop=True)


def model(f, counts):
    d = f.copy()
    d["l2_screened"] = d.food_key.map(counts).fillna(0).astype(int)
    m = prepare_model_frame(d)
    adj, una = presence_logit(m), presence_logit(m, adjust_l1=False)
    if not (adj.get("converged") and una.get("converged")):
        raise RuntimeError("model did not converge")
    return {"foods": len(m), "studies": int(m.l2_screened.sum()), "zero_foods": int((m.l2_screened == 0).sum()),
            "adjusted": adj["terms"]["n_sources"], "unadjusted": una["terms"]["n_sources"], "volume": adj["terms"]["log_l1"]}


def wilson(k, n):
    p, d = k / n, 1 + Z * Z / n
    c, h = (p + Z * Z / (2 * n)) / d, Z * (p * (1 - p) / n + Z * Z / (4 * n * n)) ** 0.5 / d
    return c - h, c + h


def reading_summary(r):
    if set(r.author_answer) - {"yes", "no", "unclear"} or r.duplicated(["food_key", "pmid"]).any():
        raise ValueError("reading.csv has an empty or unknown answer, or a pair twice")
    out = {"n": len(r), "same_as_model": int((r.author_answer == r.model_answer).sum()),
           "with_other_material": int((r.other_material_cited == "yes").sum())}
    for g in GROUPS:
        x = r[r.group == g]
        n, yes, no = len(x), int((x.author_answer == "yes").sum()), int((x.author_answer == "no").sum())
        k = yes if g == "kept" else no
        lo, hi = wilson(k, n)
        out[g + "_foods"] = int(x.food_key.nunique())
        out[g + "_most_from_one_food"] = int(x.food_key.value_counts().iloc[0])
        out[g] = {"n": n, "yes": yes, "no": no, "unclear": n - yes - no, "agree": k, "share": k / n, "lo": lo, "hi": hi}
    return out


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


def flow(f, sc, kept, energy, main):
    counts = _read_counts()
    k, s = kept[kept.food_key.isin(f.food_key)], sc[sc.food_key.isin(f.food_key)]
    everything = sc[sc.food_key.isin(counts.food_key)]
    for column, x in (("l2_raw", s), ("l2_screened", k)):
        if (f.set_index("food_key")[column].astype(int) != x.food_key.value_counts().reindex(f.food_key).fillna(0).astype(int)).any():
            raise ValueError(f"the screening file and {column} differ for a food")
    third, both = pd.read_csv("data/screening_thirdpass.csv", dtype=str), sc[(sc.coder1 == "include") & (sc.coder2 == "include")]
    none, listed = f[f.l2_screened == 0], f[f.n_sources >= 3]
    a = main["adjusted"]
    return {"queried_foods": len(counts), "records_all": len(everything), "records_main": len(s), "pairs": len(k),
            "pmids": int(k.pmid.nunique()), "labels_differed": int((everything.coder1 != everything.coder2).sum()),
            "energy_only": int(energy.food_key.isin(f.food_key).sum()), "with_study": main["foods"] - main["zero_foods"],
            "zero_share": main["zero_foods"] / main["foods"],
            "zero_no_record": int((none.l2_raw == 0).sum()), "zero_all_left_out": int((none.l2_raw > 0).sum()),
            "listed3": len(listed), "listed3_zero": int((listed.l2_screened == 0).sum()),
            "reviews": int(k.sublabels.str.contains("review").sum()), "combined": int(k.sublabels.str.contains("confounded").sum()),
            "both_kept": len(both), "both_kept_left_out": int((both.final_label == "exclude").sum()),
            "third_records": len(third), "third_foods": int(third.food_key.nunique()),
            "third_kept": int((third.author_ruling == "include").sum()),
            "l1_median": float(f.l1.median()), "l1_max": int(f.l1.max()), "sources_median": float(f.n_sources.median()),
            "sources_max": int(f.n_sources.max()), "one_source": int((f.n_sources == 1).sum()),
            "one_source_study": int(((f.n_sources == 1) & (f.l2_screened > 0)).sum()),
            "nine_lo": a["or_lo"] ** 8, "nine_hi": a["or_hi"] ** 8}


def compute():
    text = {"dtype": str, "keep_default_na": False}
    sc = pd.read_csv("data/screening.csv", **text)
    reading, energy = pd.read_csv("v2/reading.csv", **text), pd.read_csv("v2/energy_only.csv", **text)
    f9, f15 = frame(TIER_ORG), frame(TIER_INDIVIDUAL)
    kept = sc[sc.final_label == "include"]
    out = set(zip(energy.food_key, energy.pmid))
    rest = kept[[x not in out for x in zip(kept.food_key, kept.pmid)]]
    if len(kept) - len(rest) != len(energy):
        raise ValueError("energy_only.csv lists a pair that was not kept")
    v = reading_summary(reading)
    beta = {g: (v[g]["yes"] + .5, v[g]["n"] - v[g]["yes"] + .5) for g in GROUPS}
    main = model(f9, kept.food_key.value_counts())
    r = {"main": main, "sources_15": model(f15, kept.food_key.value_counts()),
         "without_energy_only": model(f9, rest.food_key.value_counts()),
         "without_reviews_combined": model(f9, kept[~kept.sublabels.str.contains("review|confounded")].food_key.value_counts()),
         "error_found": screening_error(f9, sc, beta, False), "error_found_and_missed": screening_error(f9, sc, beta, True)}
    pools_ = r["error_found"]["pool_sizes"]
    fl = flow(f9, sc, kept, energy, main)
    fl["pool_kept"], fl["pool_first"], fl["pool_rest"] = pools_
    fl["not_in_pools"] = fl["records_main"] - sum(pools_)
    return {**r, "flow": fl, "reading": v}


if __name__ == "__main__":
    Path("v2/results/results.json").write_text(json.dumps(compute(), indent=1) + "\n")
    print("wrote v2/results/results.json")
