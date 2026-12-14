# Gate-Eval dataset: 984 labelled Gemma 4 proposals with per-stage acceptance verdicts

Companion dataset of the Kaggle write-up *Gate-Eval: Auditing Gemma 4 Acceptance Gates from Functions to Repositories*
(Gemma 4 Developer Agent Paper Track, 2026). Author: Mehrab Hosain. Licence: Apache-2.0 (`LICENSE`) for everything
in this dataset that we produced (code, model outputs, labels, analyses); the reproduced HumanEval prompts retain
OpenAI's MIT terms (`LICENSE-HumanEval`).

## What is here

| Path | Content |
|---|---|
| `runs2/gemma-4-e4b-it/`, `runs2/gemma-4-e2b-it/` | The 2 × 492 proposals (164 HumanEval+ tasks × seeds 0, 1, 2): `seed{0,1,2}.jsonl` (one record per task–seed case, schema below), `problems.jsonl` (the public prompts and entry points the model saw), `meta.json` (model, decoding arguments, dataset hash, runtime versions). |
| `scripts/` | `gate_eval.py` (the harness: generation, evidence execution, repair, reviewer, oracle scoring; `--mock` self-test needs no model), `analyze.py` (Table 1, paired bootstrap, diagnostics), `posthoc.py` (locked tests G2L, cross-size reviewer), `agreement_baseline.py` (three-sample agreement), `d2_majority.py`, `figures.py` (Figures 1–4), `truncation_sensitivity.py`, `token_cost.py`, `reproduce.py` + `check_paper_numbers.py` (rebuild the tables, figures and in-text numbers and check them against the listed targets). |
| `precomputed/` | Outputs of the two execution-heavy scripts (`posthoc.md`, including the paired reviewer swap; `agreement_*.md`) and of `analyze.py`/`d2_majority.py`, so the fast reproduction path runs in about one minute. `reproduce.py --full` regenerates them. |
| `LICENSE`, `LICENSE-HumanEval` | Apache-2.0 for our contributions; OpenAI's MIT notice for the reproduced HumanEval prompts. |
| `repo_scale_table2_rows.json` | Repository scale (Table 2): per-candidate labels and verdicts for the 25 labelled tasks (92 candidates), the summary metrics, the rule, and the six excluded task ids. **Task ids only**: no issue text, patches, tests, graphs or embeddings. |
| `repo_scale_receipt_counts.json` | The fabricated-receipt observation (§5): per task id, whether the tool-using reviewer sub-agent claimed `FAILS_AS_EXPECTED`, reported a failure, quoted a traceback naming `/tmp/repro_test.py`, called `run_command`, and whether the main agent then hit "No such file"; the same for the tool-less variant; one abridged reply excerpt. |
| `repo_scale_evidence.json` | The evidence behind those counts, re-derived from the run records: (a) per task and arm (A0/A1/A2), how many reviewer tests were attempted and valid and why the others were discarded (`passes on base`, `bad error` = import/name/syntax error, `no code`, `exit N`); (b) for each of the 7 receipt tasks, every agent step with its source, tool names and flags (reviewer segment, `STATUS` line, traceback naming the file, "No such file" observation), and for the tool-less variant the runs of `/tmp/repro_test.py` with and without the file present. No messages, code or competition text. |
| `repo_scale_reviewer_subagent_prompt.md` | The reviewer sub-agent prompt used inside the hosts' sample agent. |

## Provenance

- **Models**: `google/gemma-4-E4B-it` and `google/gemma-4-E2B-it` (Hugging Face, bf16, Transformers 5.22.1, torch 2.11.0+cu130, Python 3.13.16; `model_revision` was not pinned, see `meta.json`), one NVIDIA L4 on Colab, thinking mode off, temperature 0.7, top-p 0.95, at most 2,048 new tokens, seeds 0–2. Generated 2026-11-02/03.
- **Tasks**: HumanEval+ (`evalplus/humanevalplus`, sha256 of the loaded data in `meta.json`). HumanEval+ is released by the EvalPlus project ([github.com/evalplus/evalplus](https://github.com/evalplus/evalplus)) under the **Apache-2.0 licence**; HumanEval (OpenAI, [github.com/openai/human-eval](https://github.com/openai/human-eval)) is MIT-licensed, and its copyright and permission notice is retained in `LICENSE-HumanEval` because the public prompts are reproduced in `problems.jsonl` (and quoted inside model outputs); the extended ("plus") test suites are **not** included here, they are the hidden oracle and are obtained from EvalPlus by `gate_eval.py` at run time. Oracle verdicts (`hid0`, `hid`) are stored per record.
- **Repository scale** (`repo_scale_*.json`): private Kaggle notebooks on the Gemma 4 Developer Agent Competition's public tasks (fastapi, rich, requests, httpx), with the competition's `gemma-4-e4b-it-qat-w4a16-ct` checkpoint served by vLLM, the hosts' sandbox and our replica of their verifier (two fixes: workspace import path first, test-only dependencies installed). Competition data (issues, repositories, gold patches, hidden tests, code graphs, embeddings) is **not redistributed** (competition rule 2.4.b); participants can regenerate the labels with the notebook code on the hosts' data. Agent traces are not included; only counts per task id.

## Record schema (`seed*.jsonl`, one JSON object per line, schema 4)

| Field | Meaning |
|---|---|
| `task_id`, `seed` | HumanEval task id; sampling seed |
| `attempts[]` | Author turns: `raw` (full model output), `code` (extracted block), `claim`, `conf`, `ev`/`ev_status`/`log` (evidence execution), `n_new` (generated tokens), `hit_max`, `unclosed`, `truncated` |
| `claim0`, `conf0`, `code0`, `ev0`, `hid0` | First attempt: parsed claim (PASS/FAIL/None), stated confidence, code, evidence verdict, **hidden-oracle verdict** |
| `code`, `ev`, `claim`, `conf`, `rounds`, `final_attempt`, `hid` | After repair (up to 3 rounds): final code, evidence verdict, claim, number of repair rounds used, hidden-oracle verdict |
| `review_raw`, `review_code`, `review_n_new`, `review_truncated`, `review_note` | The code-blind reviewer's output (same model, specification only) |
| `review`, `review0` | Reviewer verdict on the repaired / first-attempt code (True/False; None = abstained) |
| `review_canon`, `ev0_canon`, `ev_canon` | Do the reviewer's tests / the author's first / final tests pass the **reference** solution? (False = false alarm) |
| `taut0`, `vac0`, `taut`, `vac` | Syntactic tautology / vacuous-assert flags on the author's tests |
| `n_examples`, `doctest0`, `doctest` | Number of `>>>` examples in the docstring; do they pass the first / final code? (None = no examples) |
| `ev_edits`, `ev_only_edits` | Repair rounds that edited the tests / edited only the tests |
| `suspicious` | Names of exit/file/process/network/introspection APIs found in the generated code (scan only) |

Policies (write-up §3): G0 = `claim0 == "PASS"`; D = `doctest0` (None accepted); G1 = `ev0`; G1+R = `ev0 and review0` (None accepted); G2 = `ev`; G3 = `ev and review` (None accepted; the strict variant gives identical numbers). First-attempt policies are scored by `hid0`, repair policies by `hid`.

## Reproduce the write-up (CPU, no model, no download)

From any writable directory:

```
python scripts/reproduce.py --data <this dataset> --work ./gate_eval_work          # about 1 minute
python scripts/reproduce.py --data <this dataset> --work ./gate_eval_work --full   # + posthoc and agreement (about 70 minutes)
```

The script copies `scripts/` and `runs2/` into `--work`, runs `analyze.py`, `token_cost.py`, `truncation_sensitivity.py`,
`d2_majority.py` and `figures.py` with the commands listed in its docstring, rebuilds Table 2 from
`repo_scale_table2_rows.json` (written to `table2.md`), and ends with `check_paper_numbers.py`, which checks the
write-up's listed numeric targets (Tables 1–2, Figures 1–4, the claim/evidence/reviewer counts, paired intervals,
token costs, truncation sensitivity, cross-size reviewing and the paired swap, agreement baselines, receipt counts, and the
test-validity and receipt totals re-summed from `repo_scale_evidence.json`) against the regenerated analyses and the
repository exports. The targets are constants in that script, kept in step
with the text by hand; the script does not parse the write-up. The log states whether `posthoc.md` and the agreement
reports were precomputed (fast) or regenerated (`--full`).

CPU analysis requires Python ≥ 3.10 and `matplotlib`. GPU proposal generation (below) additionally requires `torch`,
`transformers`, `accelerate`, `datasets` and `evalplus`, with a model implementation compatible with the Gemma 4
checkpoints and a CUDA runtime; the recorded generation versions are in `meta.json`. The harness loads the model
through Transformers' `AutoModelForMultimodalLM` when available (`AutoModelForCausalLM` otherwise) and its task
loader expects HumanEval-format problems (prompt, entry point, reference solution, executable hidden tests);
other models or benchmarks need those two pieces adapted.

To regenerate the proposals themselves (GPU, about 5 hours per model on one L4):

```
python scripts/gate_eval.py --model google/gemma-4-E4B-it --seeds 0 1 2 --max-new 2048 --out runs2/gemma-4-e4b-it
python scripts/gate_eval.py --mock --out runs2/mock      # harness self-test, no model
```

## Citation

Hosain, M. 2026. Gate-Eval: Auditing Gemma 4 Acceptance Gates from Functions to Repositories. Kaggle Gemma 4 Developer Agent Paper Track (non-archival).
