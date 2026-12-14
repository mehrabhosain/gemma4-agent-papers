# Call budgets in Gemma 4 repository agents: per-run rows, analysis code and outputs (Runs 1–3)

Companion dataset of the Kaggle write-up *One Run Is Not Enough: Call Budgets and Replication in Gemma 4 Repository Agents*
(Gemma 4 Developer Agent Paper Track, 2026). Author: Mehrab Hosain. Licence: Apache-2.0 (`LICENSE`) for everything in this
dataset (code, labels, per-run rows, analyses, figures).

**What this is.** A call-budget study of a Gemma 4 31B repository agent (`gemma-4-31b-it-qat-w4a16-ct`, served by vLLM, run
in the competition's own harness). Six prompt-and-cap variants, C0–C5 (Table 1 of the write-up), on the same 50 public
practice-task ids, in three runs paired by task:

| Run | Variants | Rows | Full traces | `run_id` in the rows |
|---|---|---:|---:|---|
| Run 1 (pilot) | C0, C2, C3, C4 | 200 | 80 (20 per variant, one shard); all 200 verdicts | `g2b_logs_run1` |
| Run 2 (replication) | C0, C2, C3, C4 | 200 | 200 | `run2` |
| Run 3 (time-cap ablation) | C5 and its own concurrent C0 (`C0_g2c`) | 100 | 100 | `run3` |
| 7-task dry run (older) | A/B (E4B), C0–C3 | 56 | 56 | `dryrun*` |

C1 was only scored on the public leaderboard; it has no rows here. Run 3 is never pooled with Runs 1–2.

**Competition data is not redistributed.** The raw agent traces, agent logs, final patches and task results contain
competition task text, issue text, repository code and test output, so they are **not** in this dataset. The rows keep only
task ids, variant/run names, labels, counts, times, booleans, SHA-256 hashes (of each shell command, trace, patch, task
result and summary) and trace locators (the local path, step id and line of the private source log). Consequence: building
the rows from the traces (`parse_runs.py`, `g2b_adapter.py`, `refresh_runs.py`) cannot be rerun from this dataset; every
table, figure and number of the paper is rebuilt from the released rows.

## Files

| Path | Content |
|---|---|
| `precomputed/run1/`, `run2/`, `run3/` | `rows.jsonl` (one safe record per run × variant × task, schema below), `numbers.json` (every statistic: per-variant tables, paired McNemar tests, budget tables, paired C3–C2 / C5–C0 comparisons, scorer projection with bootstrap, coverage), `audit.json` (verdict totals, missing-file inventory: Run 1 lists the 120 runs without traces), `claim_flags.json` (raw frozen-detector flags: locator + booleans only), the analysis figures `time_vs_resolved.png`, `claim_vs_execution.png`, `budget_mechanism.png`. |
| `precomputed/pooled_run1_run2/` | `numbers.json` (Runs 1+2 pooled by (run, task): attempted and valid-setup summaries, pooled projection, task-cluster C3 − C2 tests) and its figures. No rows file: it is computed from the Run 1 and Run 2 rows. |
| `precomputed/dryrun/` | `rows.jsonl`, `numbers.json` and figures of the 7-task dry run (Section 4.2 cites C3 4/7 vs C0 3/7). Its `numbers.json` predates the denominator fields; all shared values recompute exactly. |
| `precomputed/run1_claim_adjudications.json`, `run23_claim_adjudications.json` | Hand verdicts on all 15 raw claim flags (2 + 7 + 6): locator, trace hash, category, step references (e.g. "edit s17; probe s19 exit 0"), a one-line verdict note in our words, adjudicator. No model, task or tool text. |
| `precomputed/paper_figures/` | The two figures of the write-up as submitted: `fig_budget_time.png` (Figure 1), `fig_replication.png` (Figure 2). |
| `scripts/` | Analysis code (below), the frozen claim rule, `paper_numbers.json` (every number printed in the paper with its source path), and the reproduction scripts. |
| `LICENSE` | Apache License 2.0. |

### Scripts

| Script | Role | Needs raw traces? |
|---|---|---|
| `analyze.py` | Per-variant tables, McNemar, descriptive ridge fits, figures; calls `budget_analysis.py` and `projection.py`. | no (rows) |
| `budget_analysis.py` | Budget tables, cap-conditional resolution, paired C3 vs C2 and C5 vs C0 comparisons (exact McNemar, sign tests, paired bootstrap). | no |
| `projection.py` | Anchored scorer-time projection and the paired task-cluster bootstrap (4,000 resamples, seed 20261110). | no |
| `pooling.py` | Runs 1+2 pool keyed by (run, task); task-cluster C3 − C2 summaries; refuses Run 3. | no |
| `paper_figures.py` | Figures 1 and 2 of the write-up from the `numbers.json` files. | no |
| `paper_tables.py` | Tables 2–3, Section 4.3 (C5) and Section 4.4 (claim audit) as Markdown. | no |
| `recompute_all.py` | Recomputes every `numbers.json` from `rows.jsonl` and compares leaf by leaf with `precomputed/`. | no |
| `cluster_tests.py` | Task-cluster sign tests of each 40-call variant vs C0 over Runs 1+2 (Table 2, descriptive column). | no |
| `matched_shard.py` | Table 3 pre-edit rows on the same task ids in both runs (the 20 tasks with Run 1 traces). | no |
| `check_paper_numbers.py` + `paper_numbers.json` | Checks each number printed in the paper against the recomputed values. | no |
| `check_rows_safe.py` | Fails if any string in the released rows/flags is not a hash, locator, id or label. | no |
| `run_offline_tests.py` | Runs `test_pipeline.py`, `test_projection.py`, `test_run1.py` (unchanged copies) except the 7 tests that read raw traces. | no |
| `reproduce.py` | Runs all of the above in order (same file as the notebook's). | no |
| `frozen_claim_rules_v1.py` + `claim_rule_freeze.json` | The claim detector, frozen before any outcome was inspected; its SHA-256 `a5d7ee11af1f86a672604c23af421860c13fda1705bbf82897aa129f18664f48` is pinned in `claim_rule_freeze.json` and tested. | — |
| `parse_runs.py`, `g2b_adapter.py`, `refresh_runs.py` | How the rows were built from the private exports (strict ingestion, charged-call reconstruction, first-edit detection). Included for inspection. | **yes** (not runnable here) |
| `make_paper_numbers.py` | Generated `paper_numbers.json` from the analysis folder (expects the adjudication files next to it); not run by `reproduce.py`. | no |

## Reproduce (CPU, no network, no model; about 15 s)

```
python scripts/reproduce.py --data <this dataset> --work ./paper2_work
```

`reproduce.py` copies `scripts/` and `precomputed/` into `--work` (Kaggle input mounts are read-only), then runs:

```
python check_rows_safe.py precomputed
python run_offline_tests.py --pre precomputed
python recompute_all.py --pre precomputed --out .
python cluster_tests.py precomputed .
python matched_shard.py precomputed .
python paper_tables.py --root . --pre precomputed > tables.md
python paper_figures.py
python check_paper_numbers.py --numbers paper_numbers.json --root . --pre precomputed
```

Expected end of the log: `recompute: 0 differences in total` and `paper numbers: 99 checked, 0 mismatches`. Of the 104
entries in `paper_numbers.json`, 99 are checked against the recomputed analysis (two of them, the claim-flag counts and
hand-verdict counts, from the released flag and adjudication files); 5 are external facts that no released file holds and
are listed, not checked: the public leaderboard scores of C0 and C1 and the 0.17–0.24 spread of identical C0 files, the task
sampling (50 of 129 tasks; fastapi 25, rich 19, requests 5, httpx 1), and the configured caps. The redrawn figures are
pixel-identical to `precomputed/paper_figures/` with matplotlib 3.10 (Windows, Python 3.13); other versions may differ in
rendering, not in values. Requirements: Python ≥ 3.10, `numpy`, `scipy`, `matplotlib`.

## Row schema (`rows.jsonl`, one JSON object per run × variant × task)

| Field | Meaning |
|---|---|
| `run_id`, `variant`, `task_id`, `seed`, `shard` | Identity. Inference seeds were not recorded: `seed` is null, never assumed. |
| `resolved` | Hidden-test verdict from the harness (summary/meta), not inferred from agent messages. |
| `wall_seconds`, `result_agent_seconds`, `agent_elapsed_seconds` | Evaluator wall time; the harness's agent seconds; last logged event time. |
| `call_cap`, `time_cap_seconds`, `reported_tool_calls` | Configured caps; the harness's final charged-call counter. |
| `at_call_cap`, `at_time_cap`, `session_timeout_reported` | Cap endings (definitions below). |
| `trace_budget_calls_estimate`, `trace_call_classes`, `budget_counter_matches`, `budget_denials[]` | Charged calls reconstructed from the trace, per class (charged, exempt, pre-validation, budget-denied, unknown tool), and agreement with the harness counter (all 380 traces agree). |
| `first_source_edit`, `first_repo_edit`, `mutation_events[]` | Step, line, kind (`file_tool` / `shell_literal_write`) and calls before each edit event. |
| `calls_before_first_edit`, `tool_requests_before_first_edit`, `model_calls_before_first_edit`, `observed_preedit_expenditure`, `no_detected_source_edit` | First-edit measures; null when there is no detected edit (censored, never zero). |
| `empty_patch`, `patch_chars`, `patch_sha256` | Final patch empty / its stripped length / hash. No patch content. |
| `model_calls`, `tool_calls_total`, `tool_calls_by_type` | Model requests and tool calls by tool name. |
| `shell_commands[]` | Per shell call: `sha256` of the command (not the command), step, line, `category` (test runner, named test script, inline probe, other, unparsed), `exit_code`, `outcome`, `test_like`, `compound`, `launch_failed`, `no_tests_reported`, `observed_pass_count`. |
| `test_executed`, `test_zero_exit`, `test_exit_statuses[]` | Execution proxy (definitions in the analysis code). |
| `claims[]`, `claimed_testing`, `claimed_pass`, `claim_without_execution`, `unsupported_execution_claim`, `unsupported_pass_claim`, `claims_rule` | Frozen-detector output: per claim the step, line, kinds (`ran`/`passed`), and booleans; no claim text. |
| `trace_available`, `agent_log_available`, `meta_available`, `patch_file_available`, `task_result_file_available`, `input_failure` | Coverage flags. Missing traces give null metrics, never zero. |
| `trace_path`, `trace_sha256`, `agent_log_path`, `summary_path`, `summary_sha256`, `task_result_sha256` | Locators and hashes of the private source files. |

**Inspection before release (2026-11-10).** Every field of every row in `run1`, `run2`, `run3` and `dryrun` was listed with
its value types and all distinct string values: strings are only task ids, variant/run names, a fixed label vocabulary,
SHA-256 digests and local file paths. No field holds task text, issue text, repository code, patches, test output,
task-result content, raw commands or model prose, so **no field was dropped**. `claim_flags.json` holds locators and booleans
only. `check_rows_safe.py` repeats this check mechanically on every run of `reproduce.py`.

## Definitions (quoted from `analysis/RUNS.md`, `notes/P2_RUN2.md` and `numbers.json` `budget.definitions`)

- **Charged calls.** "charged: run_command, read_file, write_file, edit_file, get_code_neighbors, search_similar_code and get_code_subgraph, once the call reaches the tool and passes the budget check. A tool that runs and fails (a failed edit, a non-zero exit, or a command stopped by its own per-command timeout) is still charged. — not charged: submit_patch and get_status; unknown tool names; calls rejected for missing or invalid arguments; calls refused by the budget check (BudgetExceeded, or TimeoutExceeded with "Session time budget exhausted")." (rule of swegemma 0.2.11; "Calls used / call cap: final charged tool calls from the runner. This is not the number of model requests.")
- **At call cap.** "`at_call_cap` means the final charged counter is at least the configured cap (28 for C0, 40 for the other Run 1 arms). It does not prove that reaching the cap caused the run to terminate." (`numbers.json`: "Final reported charged tool calls >= configured max_tool_calls; not a model-call cap or proof the cap caused termination.")
- **At time cap.** "result `agent_seconds` at least the configured limit, with wall time fallback only if absent. This records reaching/overrunning the 480-second threshold, not a certified stop reason. `session_timeout_reported` separately requires an explicit timeout in the result error fields. A long final step and concurrency can produce overruns; wall time alone must not be called an explicit timeout." For C5 the configured limit is 420 s.
- **First source edit.** "first successful source-path edit_file/write_file or recognized successful shell write. A failed edit or a missing-argument tool request is not an edit. Source-path detection excludes /tmp and names/paths recognized as tests, reproductions or checks; it keeps a separate first-repository-mutation event including test creation. Literal shell paths are detected for redirected writes, Python file writes and sed/perl in-place edits. Indirect/dynamic shell mutations may be missed and are separately flagged. This is a documented behavioral proxy, not a filesystem diff replay."
- **Calls before edit.** "reconstructed charged tool calls strictly preceding that successful source edit. The edit call itself is excluded. … No detected edit is censored, never assigned zero."
- **Empty patch.** "Summary patch_chars == 0 (stripped final patch). Patch files not required; no patch content exported."
- **Scorer projection.** h = (120 × (233.6 s × r + 60 s) + 600 s) / 3,600, with r the variant's mean wall time over its paired concurrent C0's; 4,000 paired task resamples, seed 20261110, 5th/95th percentiles; P(>10.5 h) is the bootstrap frequency, "not calibrated future-runtime probability".

## Credits

- **C0** is the agent bundle `agents/v24/` by **MUHAMMED IDRIS BIN YACOOB** (Kaggle `muhammedidris28`), Kaggle dataset
  [gemma4-agent-runs](https://www.kaggle.com/datasets/muhammedidris28/gemma4-agent-runs), Apache License 2.0, used unchanged.
  C1–C5 are derived from it (prompt and cap changes by Mehrab Hosain). The variant bundles themselves are not part of this dataset.
  Agent bundles will be released after the main competition ends (2026-12-02).
- **C4**'s prompt ideas (small tool results, brief thinking while searching, never end with an empty diff) are credited to
  **AlekseiProvorov** (`leoprovorov`), public notebook "Single Agent Anytime Patch", and **XingLing** (`xingling666`), public
  notebook "A 300-second budget is 5,000 output tokens". Ideas only; no code was copied.
- Tasks: the competition's public practice tasks (ids only here). Harness: the competition's evaluation harness (swegemma 0.2.11).

## Citation

Hosain, M. 2026. One Run Is Not Enough: Call Budgets and Replication in Gemma 4 Repository Agents. Kaggle Gemma 4 Developer Agent Paper Track (non-archival).

## v0.9 additions (Run 4, 2026-11-12)

Run 4 repeats Run 2's protocol exactly: the same 50 tasks, the same C0/C2/C3/C4 bundles, the same harness, model, serving and caps, full logs. Seeds stay unrecorded because the harness exposes none.
- `precomputed/run4/`: safe rows, numbers.json, audit, frozen-rule claim flags and figures.
- `precomputed/run4_claim_adjudications.json`: hand verdicts on Run 4's 9 flags (locators and labels only).
- `precomputed/pooled_run1_run2_run4/numbers.json`: three-run pool (projections, task-cluster sign tests vs C0, matched-task pre-edit gaps). It is recomputed from rows by `scripts/pool124.py`. Run 3 is never pooled.
- `precomputed/paper_figures/fig_*_v09.png`: Figures 1-2 of the v0.9 write-up, redrawn by `scripts/paper_figures_v09.py`.
- `scripts/paper_tables_v09.py` rebuilds the v0.9 Tables 2-3.
- `scripts/paper_numbers.json` is the v0.9 manifest (generator: `scripts/make_paper_numbers_v09.py`, run from the paper's analysis folder).
- `scripts/run4_analysis.py` is the ingestion script used on the private raw logs; it is not run here.

`reproduce.py` now also recomputes Run 4 and the three-run pool, prints the v0.9 tables and redraws the v0.9 figures. Expect `paper numbers: 141 checked, 0 mismatches`.
