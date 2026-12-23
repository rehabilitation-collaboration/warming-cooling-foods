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
import pandas as pd  # noqa: E402

from src.analysis import _read_counts, prepare_scatter_data  # noqa: E402
from src.claim_mapping import aggregate_axis_a, load_claims, load_sources  # noqa: E402
from src.definitions import TIER_INDIVIDUAL, TIER_ORG  # noqa: E402
from src.gap_models import prepare_model_frame, presence_logit  # noqa: E402

Z = 1.959963984540054
GROUPS = {"kept": 40, "first_kept_then_left_out": 30, "left_out_food_without_study": 30}  # pairs read in each group
EXCEPTIONS = "review|confounded"  # sub-labels of the two kinds of study kept although they do not meet all four criteria


def claims():
    """The published claims without the one row where kidney beans (ingenmame) were given the name of green soybeans."""
    c = load_claims()
    wrong = (c.food_en == "edamame") & (c.food_ja == "いんげん豆")
    if wrong.sum() != 1:
        raise ValueError("claims.csv does not hold the one wrong row for edamame")
    return c[~wrong]


def frame(tier):
    """Foods of a source set with the number of sources that call each one warming or cooling (neutral not counted).
    A source that lists a food as both counts once."""
    c, sources = claims(), load_sources()
    f = prepare_scatter_data(c, sources, _read_counts(), max_tier=tier)
    used = c[c.source_id.isin(sources[sources.tier <= tier].source_id) & c.direction.isin(["warm", "cool"])]
    f["n_sources"] = f.food_key.map(used.groupby("food_key").source_id.nunique()).fillna(0).astype(int)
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


def reading_summary(r, sc, f, energy):
    if set(r.author_answer) - {"yes", "no", "unclear"} or r.duplicated(["food_key", "pmid"]).any():
        raise ValueError("reading.csv has an empty or unknown answer, or a pair twice")
    if r.group.value_counts().to_dict() != GROUPS:
        raise ValueError("reading.csv does not have the planned number of pairs in each group")
    label = r.merge(sc, on=["food_key", "pmid"], how="left", validate="one_to_one")
    first = (label.coder1 == "include") | (label.coder2 == "include")
    studied = set(sc[sc.final_label == "include"].food_key)
    fits = {"kept": label.final_label == "include", "first_kept_then_left_out": (label.final_label == "exclude") & first,
            "left_out_food_without_study": (label.final_label == "exclude") & ~label.food_key.isin(studied)}
    if not all(fits[g][label.group == g].all() for g in GROUPS):
        raise ValueError("reading.csv puts a pair in a group that does not fit its screening label")
    if not set(r[r.group != "first_kept_then_left_out"].food_key) <= set(f.food_key):
        raise ValueError("a pair of a group drawn from the nine sources has a food that they do not list")
    out = {"n": len(r), "same_as_model": int((r.author_answer == r.model_answer).sum()),
           "with_other_material": int((r.other_material_cited == "yes").sum())}
    exception = label.sublabels.str.contains(EXCEPTIONS)
    kept = r.group == "kept"
    parts = {"kept": kept, "kept_ordinary": kept & ~exception, "kept_exceptions": kept & exception,
             **{g: r.group == g for g in list(GROUPS)[1:]}}
    for g, rows in parts.items():
        x = r[rows]
        n, yes, no = len(x), int((x.author_answer == "yes").sum()), int((x.author_answer == "no").sum())
        lo, hi = wilson(yes, n)
        out[g] = {"n": n, "yes": yes, "no": no, "unclear": n - yes - no, "share": yes / n, "lo": lo, "hi": hi,
                  "foods": int(x.food_key.nunique()), "most_from_one_food": int(x.food_key.value_counts().iloc[0])}
    found = r[(r.group == "first_kept_then_left_out") & (r.author_answer == "yes")]
    out["first_kept_of_studied_foods"] = int(r[r.group == "first_kept_then_left_out"].food_key.isin(studied).sum())
    out["first_kept_zero_food_pairs"] = out["first_kept_then_left_out"]["n"] - out["first_kept_of_studied_foods"]
    single, read_foods = set(f[f.l2_screened == 1].food_key), set(r.food_key)
    out["single_study_foods_read"] = len(single & set(r[kept].food_key))
    out["foods_with_study_read"] = len(read_foods & set(f[f.l2_screened > 0].food_key))
    out["foods_without_study_read"] = len(read_foods & set(f[f.l2_screened == 0].food_key))
    e = r[kept].merge(energy[["food_key", "pmid"]], on=["food_key", "pmid"])
    out["energy_only"] = {"n": len(e), "yes": int((e.author_answer == "yes").sum())}
    out["found_foods_without_study"] = int((~found.food_key.isin(studied)).sum())
    return out


def flow(f, sc, kept, energy, main):
    counts = _read_counts()
    k, s = kept[kept.food_key.isin(f.food_key)], sc[sc.food_key.isin(f.food_key)]
    everything = sc[sc.food_key.isin(counts.food_key)]
    for column, x in (("l2_raw", s), ("l2_screened", k)):
        if (f.set_index("food_key")[column].astype(int) != x.food_key.value_counts().reindex(f.food_key).fillna(0).astype(int)).any():
            raise ValueError(f"the screening file and {column} differ for a food")
    third, both = pd.read_csv("data/screening_thirdpass.csv", dtype=str), sc[(sc.coder1 == "include") & (sc.coder2 == "include")]
    none, listed = f[f.l2_screened == 0], f[f.n_sources >= 3]
    share = lambda a, b: float((f[f.n_sources.between(a, b)].l2_screened > 0).mean())  # noqa: E731
    top = listed[listed.l2_screened == 0].sort_values(["n_sources", "food_key"], ascending=[False, True]).food_key[:4].tolist()
    first = s[s.food_key.isin(none.food_key) & ((s.coder1 == "include") | (s.coder2 == "include"))]
    names = sorted(set(first.food_key) & set(listed.food_key))
    a = main["adjusted"]
    return {"queried_foods": len(counts), "records_all": len(everything), "records_main": len(s), "pairs": len(k),
            "pmids": int(k.pmid.nunique()), "labels_differed": int((everything.coder1 != everything.coder2).sum()),
            "energy_only": int(energy.food_key.isin(f.food_key).sum()), "with_study": main["foods"] - main["zero_foods"],
            "zero_share": main["zero_foods"] / main["foods"],
            "zero_no_record": int((none.l2_raw == 0).sum()), "zero_all_left_out": int((none.l2_raw > 0).sum()),
            "listed3": len(listed), "listed3_zero": int((listed.l2_screened == 0).sum()),
            "reviews": int(k.sublabels.str.contains("review").sum()), "combined": int(k.sublabels.str.contains("confounded").sum()),
            "constituent": int(k.sublabels.str.contains("constituent").sum()), "one_pair_foods": int((f.l2_screened == 1).sum()),
            **{f"l1_median_{a}_{b}": float(f[f.n_sources.between(a, b)].l1.median()) for a, b in ((1, 1), (2, 2), (3, 4), (5, 9))},
            "both_kept": len(both), "both_kept_left_out": int((both.final_label == "exclude").sum()),
            "first_kept_zero_foods": int(first.food_key.nunique()), "first_kept_zero_pairs": len(first),
            "first_kept_listed3": ", ".join(names[:-1]) + " and " + names[-1],
            "third_wrong": int((third.third_verdict == "include-candidate").sum()),
            "third_unsure": int((third.third_verdict == "uncertain").sum()),
            "third_records": len(third), "third_foods": int(third.food_key.nunique()),
            "third_kept": int((third.author_ruling == "include").sum()),
            "l1_median": float(f.l1.median()), "l1_max": int(f.l1.max()), "sources_median": float(f.n_sources.median()),
            "sources_max": int(f.n_sources.max()), "one_source": int((f.n_sources == 1).sum()),
            "one_source_study": int(((f.n_sources == 1) & (f.l2_screened > 0)).sum()),
            "share_3_4": share(3, 4), "share_5_9": share(5, 9), "listed3_zero_top": ", ".join(top[:3]) + " and " + top[3],
            "nine_lo": a["or_lo"] ** 8, "nine_hi": a["or_hi"] ** 8}


def food_table():
    """All foods of the main set: sources, literature volume, records found by the thermal search and kept pairs."""
    f, a = frame(TIER_ORG), aggregate_axis_a(claims(), load_sources(), max_tier=TIER_ORG).set_index("food_key")
    c = claims()
    c = c[c.source_id.isin(load_sources().query("tier == @TIER_ORG").source_id)]
    f["food_ja"] = f.food_key.map(c.groupby("food_en").food_ja.agg(lambda x: x.mode()[0]))
    if f.food_ja.isna().any():
        raise ValueError("a food has no Japanese name in the nine sources")
    t = f.assign(sources_warming=f.food_key.map(a.n_warm), sources_cooling=f.food_key.map(a.n_cool))
    t = t.rename(columns={"food_key": "food", "n_sources": "sources", "l1": "literature_volume",
                          "l2_raw": "thermal_records", "l2_screened": "kept_pairs"})
    cols = ["food", "food_ja", "sources", "sources_warming", "sources_cooling", "literature_volume", "thermal_records", "kept_pairs"]
    return t[cols].astype({c: int for c in cols[2:]}).sort_values(["sources", "food"], ascending=[False, True])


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
    v = reading_summary(reading, sc, f9, energy)
    main = model(f9, kept.food_key.value_counts())
    any_model = sc[(sc.final_label == "include") | (sc.coder1 == "include") | (sc.coder2 == "include")]
    r = {"main": main, "sources_15": model(f15, kept.food_key.value_counts()),
         "without_energy_only": model(f9, rest.food_key.value_counts()),
         "without_reviews_combined": model(f9, kept[~kept.sublabels.str.contains(EXCEPTIONS)].food_key.value_counts()),
         "with_first_kept": model(f9, any_model.food_key.value_counts())}
    return {**r, "flow": flow(f9, sc, kept, energy, main), "reading": v}


if __name__ == "__main__":
    Path("v2/results/results.json").write_text(json.dumps(compute(), indent=1) + "\n")
    food_table().to_csv("v2/results/foods.csv", index=False, lineterminator="\n")
    print("wrote v2/results/results.json and foods.csv")
