"""Tables and the figure from v2/results/results.json. Run from the repository root: python -I v2/report.py"""
import json
import runpy
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
M = runpy.run_path(str(HERE / "run.py"), run_name="v2")
R = json.loads((OUT / "results.json").read_text())


def table1():
    names = {"kept_exceptions": "Kept, reviews and combined interventions", "kept_ordinary": "Kept, all other studies",
             "first_kept_then_left_out": "Left out, though one or both models had kept them",
             "left_out_food_without_study": "Left out, foods with no study kept"}
    rows = ["| Group of pairs | Read | Meets the four criteria | Does not | Cannot tell | Meets, % (95% CI) |", "|---" * 6 + "|"]
    for g, name in names.items():
        x = R["reading"][g]
        rows.append(f"| {name} | {x['n']} | {x['yes']} | {x['no']} | {x['unclear']} | "
                    f"{100 * x['share']:.0f} ({100 * x['lo']:.0f} to {100 * x['hi']:.0f}) |")
    return rows


def table2():
    ci = lambda t: f"{t['or']:.3f} ({t['or_lo']:.3f} to {t['or_hi']:.3f})"  # noqa: E731
    rows = ["| Analysis | Foods | Foods with no study | Odds ratio, adjusted (95% CI) | Odds ratio, unadjusted (95% CI) |", "|---" * 5 + "|"]
    for k, name in (("main", "Main analysis, 9 sources"), ("sources_15", "15 sources"),
                    ("without_energy_only", "Without studies that name energy expenditure or metabolism only"),
                    ("without_reviews_combined", "Without reviews and combined interventions"),
                    ("with_first_kept", "With every pair that a model had first kept")):
        rows.append(f"| {name} | {R[k]['foods']} | {R[k]['zero_foods']} | {ci(R[k]['adjusted'])} | {ci(R[k]['unadjusted'])} |")
    return rows


def table3():
    f = M["pd"].read_csv(OUT / "foods.csv")
    f = f[(f.sources >= 3) & (f.kept_pairs == 0)]
    m = M["frame"](M["TIER_ORG"])
    if len(f) != R["flow"]["listed3_zero"] or set(f.food) != set(m[(m.n_sources >= 3) & (m.l2_screened == 0)].food_key):
        raise ValueError("foods.csv does not agree with results.json")
    rows = ["| Food | Sources: warming | Sources: cooling | Literature volume | Records in the thermal search |", "|---" * 5 + "|"]
    return rows + [f"| {x.food} | {x.sources_warming} | {x.sources_cooling} | {x.literature_volume:,} | {x.thermal_records} |" for x in f.itertuples()]


def figure1():
    pd, f = M["pd"], M["frame"](M["TIER_ORG"])
    f["bin"] = pd.cut(f.n_sources, [0, 1, 2, 4, 9], labels=["1", "2", "3-4", "5-9"])
    s = f.assign(has=f.l2_screened > 0).groupby("bin", observed=True).has.agg(["sum", "size"])
    p = 100 * s["sum"] / s["size"]
    lim = [[100 * x for x in M["wilson"](int(k), int(n))] for k, n in zip(s["sum"], s["size"])]
    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.errorbar(range(len(s)), p, yerr=[[a - b[0] for a, b in zip(p, lim)], [b[1] - a for a, b in zip(p, lim)]],
                fmt="o", color="#1f4e79", capsize=4)
    ax.set_xticks(range(len(s)), [f"{i}\n{k} of {n} foods" for i, k, n in zip(s.index, s["sum"], s["size"])])
    ax.set(ylim=(0, 100), xlabel="Number of sources listing the food", ylabel="Foods with at least one study, %")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "figure1.png", dpi=200, metadata={"Software": None})


if __name__ == "__main__":
    (OUT / "table1.md").write_text("\n".join(table1()) + "\n")
    (OUT / "table2.md").write_text("\n".join(table2()) + "\n")
    (OUT / "table3.md").write_text("\n".join(table3()) + "\n")
    figure1()
    print("wrote table1.md, table2.md, table3.md and figure1.png")
