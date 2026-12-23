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
    names = {"kept": "Kept by the screening", "first_kept_then_left_out": "Left out, though one or both models had kept them",
             "left_out_food_without_study": "Left out, foods with no study kept"}
    rows = ["| Group of pairs | Read | Meets the criteria | Does not | Cannot tell | Agrees with the screening, % (95% CI) |", "|---" * 6 + "|"]
    for g, name in names.items():
        x = R["reading"][g]
        rows.append(f"| {name} | {x['n']} | {x['yes']} | {x['no']} | {x['unclear']} | "
                    f"{100 * x['share']:.0f} ({100 * x['lo']:.0f} to {100 * x['hi']:.0f}) |")
    return rows


def table2():
    ci = lambda t: f"{t['or']:.3f} ({t['or_lo']:.3f} to {t['or_hi']:.3f})"  # noqa: E731
    q = lambda x, d: f"{x[0]:.{d}f} ({x[1]:.{d}f} to {x[2]:.{d}f})"  # noqa: E731
    rows = ["| Analysis | Foods | Foods with no study | Odds ratio, adjusted (95% interval) | Odds ratio, unadjusted (95% interval) |", "|---" * 5 + "|"]
    for k, name in (("main", "Main analysis, 9 sources"), ("sources_15", "15 sources"),
                    ("without_energy_only", "Without studies of energy expenditure only"),
                    ("without_reviews_combined", "Without reviews and combined interventions")):
        rows.append(f"| {name} | {R[k]['foods']} | {R[k]['zero_foods']} | {ci(R[k]['adjusted'])} | {ci(R[k]['unadjusted'])} |")
    for k, name in (("error_found", "Screening error at the rates found in the reading"),
                    ("error_found_and_missed", "Same, plus assumed misses in foods with no study")):
        rows.append(f"| {name} | {R['main']['foods']} | {q(R[k]['zero_foods'], 0)} | {q(R[k]['or_with_sampling_error'], 3)} | not computed |")
    return rows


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
    figure1()
    print("wrote table1.md, table2.md and figure1.png")
