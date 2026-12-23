"""Checks of v2/run.py. Run from the repository root: python -I v2/tests/test_core.py"""
import runpy
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1] / "run.py"), run_name="v2")
pd = M["pd"]
sc = pd.read_csv("data/screening.csv", dtype=str, keep_default_na=False)
f = M["frame"](M["TIER_ORG"])
kept = sc[sc.final_label == "include"].food_key.value_counts()
main = M["model"](f, kept)
beta = dict.fromkeys(M["GROUPS"], (1, 1))

same = M["screening_error"](f, sc, beta, False, n=3, fixed=(1.1, -1.0))
assert same["or_point"][0] == main["adjusted"]["or"] and same["studies"][1] == main["studies"], "no error must give the main model"
lost = M["screening_error"](f, sc, beta, False, n=3, fixed=(0.5, -1.0))
assert lost["studies"][2] < main["studies"] and lost["zero_foods"][1] >= main["zero_foods"], "removing pairs must lower the counts"
added = M["screening_error"](f, sc, beta, False, n=3, fixed=(1.1, 1.1))
assert added["studies"][0] == main["studies"] + added["pool_sizes"][1], "adding every pair must raise the count by the pool"
lo, hi = M["wilson"](32, 40)
assert (round(lo, 3), round(hi, 3)) == (0.652, 0.895), "Wilson interval"
assert "soybean" not in set(f.food_key) and len(f) == 145, "neutral food left out"
print("all checks passed")
