"""What if the same number of records had been kept at random, without reading them? The reason for withdrawing the
claim of the first version that removing irrelevant records weakened the correlation. Uses that version's 146 foods.
Run from the repository root: python -I v2/random_check.py. Writes v2/results/random_check.json."""
import json
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = runpy.run_path(str(HERE / "run.py"), run_name="v2")
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

DRAWS, SEED = 1000, 20261218
f = M["prepare_scatter_data"](M["load_claims"](), M["load_sources"](), M["_read_counts"](), max_tier=M["TIER_ORG"])
raw, kept = f.l2_raw.astype(int).to_numpy(), int(f.l2_screened.sum())
rng, rho, zero = np.random.default_rng(SEED), [], []
for _ in range(DRAWS):
    x = rng.multivariate_hypergeometric(raw, kept)
    rho.append(stats.spearmanr(f.n_sources, x)[0])
    zero.append(int((x == 0).sum()))
q = lambda v: [float(a) for a in np.percentile(v, [50, 2.5, 97.5])]  # noqa: E731
out = {"foods": len(f), "records": int(raw.sum()), "kept": kept, "draws": DRAWS,
       "rank_correlation_before_screening": float(stats.spearmanr(f.n_sources, raw)[0]),
       "rank_correlation_after_screening": float(stats.spearmanr(f.n_sources, f.l2_screened)[0]),
       "rank_correlation_kept_at_random": q(rho), "zero_foods_after_screening": int((f.l2_screened == 0).sum()),
       "zero_foods_kept_at_random": q(zero)}
(HERE / "results" / "random_check.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out))
