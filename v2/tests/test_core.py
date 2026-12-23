"""Checks of v2/run.py. Run from the repository root: python -I v2/tests/test_core.py"""
import runpy
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1] / "run.py"), run_name="v2")
pd, text = M["pd"], {"dtype": str, "keep_default_na": False}
sc, reading = pd.read_csv("data/screening.csv", **text), pd.read_csv("v2/reading.csv", **text)
f = M["frame"](M["TIER_ORG"])
assert "soybean" not in set(f.food_key) and len(f) == 145, "neutral food left out"
kept = sc[sc.final_label == "include"].food_key.value_counts()
main, fewer = M["model"](f, kept), M["model"](f, kept.drop("milk"))
assert fewer["zero_foods"] == main["zero_foods"] + 1 and fewer["studies"] == main["studies"] - kept["milk"], "counts follow the pairs"
energy = pd.read_csv("v2/energy_only.csv", **text)
v = M["reading_summary"](reading, sc, f, energy)
all15 = M["frame"](M["TIER_INDIVIDUAL"]).set_index("food_key").n_sources
assert (all15["tofu"], all15["potato"], all15["edamame"]) == (8, 5, 1), "a source counts once per food; the wrong row is out"
assert v["kept"]["yes"] >= 32 and v["left_out_food_without_study"]["yes"] <= 1, "rule set before the reading"
assert v["found_foods_without_study"] == 0, "the text says that all of these foods already had a kept study"
assert v["kept_ordinary"]["n"] + v["kept_exceptions"]["n"] == v["kept"]["n"] == 40, "types add up"
swapped = reading.assign(group=[{"V001": "first_kept_then_left_out", "V011": "left_out_food_without_study"}.get(i, g)
                               for i, g in zip(reading.id, reading.group)])
outside = sc[(sc.final_label == "include") & ~sc.food_key.isin(f.food_key)].iloc[0]
first_kept = reading.index[reading.group == "kept"][0]
other_food = reading.copy()
other_food.loc[first_kept, ["food_key", "pmid"]] = [outside.food_key, outside.pmid]
one_group_empty = reading.assign(group=[""] + list(reading.group[1:]))
for bad in (reading.assign(author_answer=""), pd.concat([reading, reading.head(1)]), one_group_empty, swapped, other_food):
    try:
        M["reading_summary"](bad, sc, f, energy)
    except ValueError:
        continue
    raise AssertionError("an empty answer, a repeated pair or a wrong group must stop the run")
r = M["compute"]()
assert r["main"]["zero_foods"] - r["with_first_kept"]["zero_foods"] == r["flow"]["first_kept_zero_foods"] == 12, "foods that change"
lo, hi = M["wilson"](32, 40)
assert (round(lo, 3), round(hi, 3)) == (0.652, 0.895), "Wilson interval"
print("all checks passed")
