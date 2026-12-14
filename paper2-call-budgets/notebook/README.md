# Paper 2 reproduction notebook (CPU)

`reproduce.ipynb` is the Kaggle notebook to attach to the write-up *One Run Is Not Enough: Call Budgets and Replication in
Gemma 4 Repository Agents* as a project link. It has one code cell that runs `scripts/reproduce.py` from the attached dataset
(`dataset/`), then a cell that displays the rebuilt `tables.md` (Table 2, Table 3, Section 4.3 C5 numbers, Section 4.4
claim-audit counts) and the two redrawn figures. No GPU, no internet, no model download, no competition data.

`reproduce.py` checks the released rows are safe (hashes, locators, ids and labels only), runs the 24 offline unit tests
(7 that read raw traces are skipped), recomputes every `numbers.json` from the per-run rows and compares it with the
precomputed copies, rebuilds the tables and figures, and ends with `check_paper_numbers.py`, which compares every number
in `paper_numbers.json` (the numbers printed in the paper, each with its `numbers.json` path) against the recomputed values.

Licence: Apache-2.0, like the dataset (`dataset/LICENSE`).

Tested locally (Windows, Python 3.13.5, numpy 2.4.4, scipy 1.17.1, matplotlib 3.10.9, 2026-11-10):

```
python -B notebook/reproduce.py --data dataset --work <scratch dir>
...
offline tests: 24 run, 0 failed, 7 skipped
dryrun: 56 rows, 0 differences from precomputed; 58 keys added since the precomputed schema
run1: 200 rows, 0 differences from precomputed
run2: 200 rows, 0 differences from precomputed
run3: 100 rows, 0 differences from precomputed
pooled_run1_run2: 400 rows, 0 differences from precomputed
recompute: 0 differences in total
...
99 numbers checked against the recomputed analysis (5 external, listed above, not checkable from released data)
paper numbers: 99 checked, 0 mismatches
```

About 6 s. The notebook's two cells were also executed locally (IPython display stubbed): same result, both figures
pixel-identical to `precomputed/paper_figures/`.

`reproduce.py`, `check_paper_numbers.py` and `paper_numbers.json` here are identical to the copies in `dataset/scripts/`
(the notebook runs the dataset copies).
