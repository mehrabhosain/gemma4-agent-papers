# Gemma 4 Developer Agent: two research writeups, code and data

This repository holds two papers by Mehrab Hosain for the Kaggle competition
[Google - The Gemma 4 Developer Agent Paper Track](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper)
(2026), with the code and labelled data needed to rebuild every table, figure and number in them.

Both papers are competition writeups. They were not peer reviewed.

| Folder | Paper | What it measures |
|---|---|---|
| [`paper1-gate-eval/`](paper1-gate-eval/) | **Gate-Eval: Auditing Gemma 4 Acceptance Gates from Functions to Repositories** | How far a small coding model's patches can be trusted under different acceptance gates. The data has 984 Gemma 4 E4B/E2B proposals on HumanEval+, each with the model's own claim, its executed tests, repair rounds, a code-blind reviewer's verdict and hidden-oracle labels. A smaller repository-scale study is included. |
| [`paper2-call-budgets/`](paper2-call-budgets/) | **One Run Is Not Enough: Call Budgets and Replication in Gemma 4 Repository Agents** | Which prompt-and-cap changes to a Gemma 4 31B repository agent survive replication under the competition's 12-hour budget. Three runs are paired by task on 50 public practice tasks. |

## Main findings

**Paper 1 (Gate-Eval)**
- Self-claims are close to useless as an acceptance signal. Trusting an E4B "PASS" admits 28.9 wrong proposals per 100.
- Requiring the author's executed tests cuts false accepts to 3.7 per 100, at a cost of 8.9 points of yield.
- Repair raises yield, but some repairs pass only because the model rewrote its own tests.
- A code-blind LLM reviewer's yield cost comes mostly from false alarms on correct code.

**Paper 2 (call budgets)**
- A 40-call, 120-turn variant beat the 28-call, 80-turn baseline in only two of three paired runs (+3, +3 and 0
  tasks; none significant). It also projected to about 10.7 h of the 12-hour scorer budget.
- Explanations taken from the pilot changed when the same tasks were rerun. The pre-edit call gap, for example, shrank
  in one replicate and came back in another.
- AI-assisted review of 24 detector flags found no claim that an unexecuted test had run.

See each paper for the exact numbers, confidence intervals and limitations.

## Layout

```
paper1-gate-eval/
  paper/WRITEUP.md, paper/figures/      the writeup as submitted (Figures 1-4, PNG and PDF)
  dataset/                              harness, analysis scripts, 984 labelled proposals, precomputed outputs
  notebook/                             CPU reproduction notebook and script
paper2-call-budgets/
  paper/WRITEUP.md, paper/figures/      the writeup as submitted (v0.9, Figures 1-2)
  dataset/                              per-run rows (task ids, labels, counts, hashes), analysis code, outputs
  notebook/                             CPU reproduction notebook and script
```

Each `dataset/` folder is the same as the public Kaggle dataset:
[gate-eval-gemma4](https://www.kaggle.com/datasets/mehrabhosain/gate-eval-gemma4) (DOI
[10.34740/kaggle/dsv/21929182](https://doi.org/10.34740/kaggle/dsv/21929182)) and
[gemma4-call-budgets-paper2](https://www.kaggle.com/datasets/mehrabhosain/gemma4-call-budgets-paper2) (DOI
[10.34740/kaggle/dsv/22060157](https://doi.org/10.34740/kaggle/dsv/22060157)).

## Reproduce (CPU only, no GPU, no internet, no model download)

You need Python 3.11 or later with `numpy`, `scipy` and `matplotlib`.

```bash
# Paper 1: about 1 minute (add --full to regenerate the slow analyses, about 70 minutes)
cd paper1-gate-eval
python -B notebook/reproduce.py --data dataset --work /tmp/gate-eval-repro
# expected last line: paper numbers: 273 checked, 0 mismatches

# Paper 2: a few seconds
cd ../paper2-call-budgets
python -B notebook/reproduce.py --data dataset --work /tmp/p2-repro
# expected last line: paper numbers: 141 checked, 0 mismatches
```

To generate new Paper 1 proposals you need a GPU and the Gemma 4 weights from Hugging Face. Run
`dataset/scripts/gate_eval.py`; `--mock` runs a self-test without a model.

Paper 2's rows were built from private agent traces that contain competition data, so they cannot be rebuilt here. Every
table, figure and number is rebuilt from the released rows instead (see `paper2-call-budgets/dataset/README.md`).

## What is not here

- **No competition data.** Under the competition rules it may not be redistributed. That covers task text, issue text,
  repository snapshots, hidden tests, raw agent traces, patches and the hosts' sample agent. Repository-scale results are
  given by task id only.
- No model weights and no Kaggle submission bundles.

## Licences

- **Code, data, labels and analysis outputs:** Apache License 2.0 ([`LICENSE`](LICENSE)).
- **Paper text and figures** (`*/paper/`): Creative Commons Attribution 4.0 International ([`LICENSE-docs`](LICENSE-docs)).
- **Third-party material keeps its own licence:**
  - HumanEval prompts (OpenAI, MIT): see `paper1-gate-eval/dataset/LICENSE-HumanEval`.
  - HumanEval+ extended tests (EvalPlus, Apache-2.0).
  - Gemma 4 model outputs are subject to the Gemma terms of use.

## Credits

- HumanEval: Chen et al., 2021. HumanEval+ / EvalPlus: Liu et al., NeurIPS 2023.
- Gemma 4 models: Google DeepMind (Gemma Team, 2026).
- Paper 2's base agent (variant C0) is the Apache-2.0 agent bundle v24 by M. I. B. Yacoob, from the Kaggle dataset
  `muhammedidris28/gemma4-agent-runs`. The ideas behind variant C4's prompt come from public notebooks by Provorov and
  XingLing (no code was copied).
- Competition and harness: Google DeepMind and Kaggle, "Google - The Gemma 4 Developer Agent Competition" (2026).

Full reference lists are at the end of each paper.

## AI use

The author set the research questions and directed both studies. AI assistants wrote code, ran experiments and checks, and
helped draft the papers. The author reviewed and approved all results and the final texts.

## Cite

See [`CITATION.cff`](CITATION.cff), or cite the Kaggle writeups:

> Hosain, M. (2026). *Gate-Eval: Auditing Gemma 4 Acceptance Gates from Functions to Repositories.* Kaggle, Google - The
> Gemma 4 Developer Agent Paper Track.
>
> Hosain, M. (2026). *One Run Is Not Enough: Call Budgets and Replication in Gemma 4 Repository Agents.* Kaggle, Google -
> The Gemma 4 Developer Agent Paper Track.

Datasets:

> Hosain, M. (2026). *Gate-Eval: Gemma 4 acceptance-gate proposals* [Data set]. Kaggle.
> https://doi.org/10.34740/kaggle/dsv/21929182
>
> Hosain, M. (2026). *Gemma 4 agent call budgets and replication* [Data set]. Kaggle.
> https://doi.org/10.34740/kaggle/dsv/22060157
