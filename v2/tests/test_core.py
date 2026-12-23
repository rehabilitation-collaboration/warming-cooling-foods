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
v = M["reading_summary"](reading, sc)
assert v["kept"]["yes"] >= 32 and v["left_out_food_without_study"]["yes"] <= 1, "rule set before the reading"
assert v["kept_ordinary"]["n"] + v["kept_exceptions"]["n"] == v["kept"]["n"] == 40, "types add up"
one_group_empty = reading.assign(group=[""] + list(reading.group[1:]))
for bad in (reading.assign(author_answer=""), pd.concat([reading, reading.head(1)]), one_group_empty):
    try:
        M["reading_summary"](bad, sc)
    except ValueError:
        continue
    raise AssertionError("an empty answer, a repeated pair or an empty group must stop the run")
lo, hi = M["wilson"](32, 40)
assert (round(lo, 3), round(hi, 3)) == (0.652, 0.895), "Wilson interval"
print("all checks passed")
