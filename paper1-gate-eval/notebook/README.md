# Gate-Eval reproduction notebook (CPU)

`reproduce.ipynb` is the Kaggle notebook to attach to the write-up as a project link. It has one code cell that runs
`reproduce.py` from the attached dataset (`../dataset/`, also published as a Kaggle dataset), then displays the
complete regenerated `summary.md` (Table 1 and diagnostics), Table 2 rebuilt from the per-candidate rows (`table2.md`),
the agreement comparison, `posthoc.md` (labelled precomputed or regenerated) and the four figures, after the check
report. No GPU, no internet, no model download.

Licence: the notebook is Apache-2.0, like the dataset's code, outputs and labels (`dataset/LICENSE`); the
dataset's HumanEval prompts keep OpenAI's MIT notice (`dataset/LICENSE-HumanEval`); HumanEval+ is by EvalPlus
(Apache-2.0). No competition data is read.

Tested locally (Windows, Python 3.13, one CPU core, 2026-11-09, v5.2 checker):

```
python notebook/reproduce.py --data dataset --work <scratch dir>
...
[  49.8s] mode: FAST (posthoc.md and agreement_*.md copied from precomputed/; everything else regenerated)
273 numbers match the write-up (posthoc/agreement from precomputed/; run --full to regenerate them)
[  49.9s] paper numbers: 273 checked, 0 mismatches
```

Fast path: about 60 s (analyze 11 s, d2_majority 14 s, figures incl. the G2L re-execution 35 s). `--full` also re-runs
`posthoc.py` (about 2.5 min) and the four `agreement_baseline.py` runs (about 17 min each on one core; they execute every
proposal's tests in subprocesses): about 70 minutes in all.

`reproduce.py` and `check_paper_numbers.py` here are identical to the copies in `dataset/scripts/`.
