# v2: analysis of the replacement version

The first posted version misreported who screened the records (see the notice at the top of the repository README).
This folder holds the analysis of the version that replaces it. The files outside `v2/` belong to the first version
and are kept unchanged for the record, except the notice in `README.md`, and `CORRECTIONS.md`.

## Run

From the repository root, with Python 3.14.3 and the packages in `v2/requirements.txt`:

```
python -I v2/tests/test_core.py
python -I v2/run.py
python -I v2/random_check.py
python -I v2/dropped_analysis.py
python -I v2/report.py
python -I v2/paper/build.py
```

`run.py` writes the results to `results/results.json`. It also writes `results/foods.csv`,
with one row per food. `report.py` makes the tables from these files, and the figure from the
same published data. `random_check.py` gives the reason for withdrawing the claim that removing irrelevant records weakened the correlation.
`paper/build.py` fills these numbers into `paper/template.md` and writes the manuscript and its PDF. Numbers about how
the first version was made (such as 201 of 380 abstracts, or the author's check of the sources) come from its records
and are typed in the template. `dropped_analysis.py` is an analysis that was planned and run but is not in the article; the
reason is at its top.

## Inputs

- `data/screening.csv`, `data/screening_thirdpass.csv`, `data/claims.csv`, `data/sources.csv`, `data/pubmed_counts.csv` and the model code in `src/`:
  the published files of the first version. No label was changed.
- `reading.csv`: the 100 pairs of food and paper read by the author. `group` is what the screening had done with the
  pair, `author_answer` the author's judgement, `model_answer` the answer of a language model made for this check, and
  `other_material_cited` whether the answer sheet cites material beyond the title and abstract.
- `energy_only.csv`: the 53 kept pairs (52 in the main set) whose title and abstract name energy expenditure or
  metabolism but no other thermal outcome. It was made by a word search in the abstracts, which are not shared.

## Differences between the first version's files and its article

- `data/coding_protocol.md` gives 89.5% for candidates recovered exactly and 175 foods; the article gave 94.0% and
  190 foods searched. `data/screening_protocol.md` gives 12 confirmed records; the article gave 11.
- `requirements.txt` lists beautifulsoup4 4.15.0, lxml 6.1.1, requests 2.34.2 and pytest 9.1.1. The versions used were
  4.14.3, 6.0.2, 2.32.5 and 9.0.2.
- Where these files say that the author adjudicated or labelled records by hand, a language model did so. The author
  approved the decisions and read some records.
- `data/coding_protocol.md` names the nine sources as the main set from 3 August 2026. The analysis plan of 7 August,
  which is not in the repository, used all 15, and the main set was changed to the nine after estimates had been seen.
- `data/screening_protocol.md` says that no record was left out for a missing word. Some reasons in
  `data/screening.csv` do name the lack of thermogenesis wording.
- `data/screening.csv` also keeps reviews (`review`) and combined interventions (`confounded`) in `sublabels`. A mark given by either model
  was kept. The separate marks of the two models are not published.
- `data/claims.csv` gives one page of the six individual writers the food edamame where the page says ingenmame (kidney
  beans). The nine main sources are not affected, and the odds ratio with 15 sources is the same to three decimals
  without this row (1.063). `results/foods.csv` uses the Japanese names of the nine sources.
