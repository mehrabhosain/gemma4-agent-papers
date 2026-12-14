"""Run 4 (replicate of Run 2, integrator msg 41) analysis: per-run outputs plus a Runs 1+2+4 pool. Read-only on raw logs.

  python -B analysis/run4_analysis.py [--root I:/kqc_scratch/gemma4/g2b_logs/run4] [--run-id run4] [--out analysis/run4]
                                      [--pool-out analysis/pooled_run1_run2_run4] [--claims notes/CLAIMS_RUN4.md]

Uses the unchanged ingestion (g2b_adapter.load_export, strict, expected 50 tasks x C0/C2/C3/C4), analyze.analyze, projection.projections
and budget_analysis.numeric_pair. Run 1 and Run 2 come from their saved safe rows (analysis/run1|run2/rows.jsonl). Run 3 (C5) is never pooled.
Pooled tests are descriptive (a task's repeats are dependent); per-run McNemar tests stay primary. Writes no raw text, patches or task results.
"""
import argparse, collections, json, os, sys
from pathlib import Path

A = Path(__file__).resolve().parent
ROOT = A.parent
os.environ.setdefault("MPLCONFIGDIR", str(A / "mplconfig"))
sys.path.insert(0, str(A))
import numpy as np  # noqa: E402
from scipy.stats import binomtest  # noqa: E402
from g2b_adapter import load_export, sha  # noqa: E402
from analyze import analyze, figures  # noqa: E402
from projection import projections  # noqa: E402
from budget_analysis import numeric_pair  # noqa: E402

V = ["C0_idris_v24_31b", "C2_calls40_31b", "C3_evidence_calls40_31b", "C4_small_results_31b"]
C0, C2, C3 = V[0], V[1], V[2]
KEY = "calls_before_first_edit"


def rows_of(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def save_run(rows, audit, dest, claims_md, run):
    data = analyze(rows); data["input_audit"] = audit
    data["script_sha256"] = {p.name: sha(p) for p in A.glob("*.py")}
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "rows.jsonl").write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows), encoding="utf-8")
    data["input_rows_sha256"] = sha(dest / "rows.jsonl")
    atomic(dest / "numbers.json", data); atomic(dest / "audit.json", audit); figures(data, dest)
    flags = []
    for r in rows:
        for c in r.get("claims") or []:
            if c["claim_without_execution"]:
                flags.append(dict(variant=r["variant"], task_id=r["task_id"], trace_path=r["trace_path"], trace_sha256=r["trace_sha256"], **c))
    atomic(dest / "claim_flags.json", flags)
    lines = [f"# {run} frozen claim flags", "", "Raw regex-v1 flags only; not a deception rate. Manual adjudication is pending. No rule was changed.", "",
             f"Available traces: {sum(r['trace_available'] for r in rows)}/{len(rows)}. Flagged claims: {len(flags)}.", ""]
    for f in flags:
        lines.append(f"- {f['variant']} / {f['task_id']}: `{f['trace_path']}`, line {f['line']}, step {f['step_id']}; broad={f['claim_without_execution']}, "
                     f"no-prior-execution={f['unsupported_execution_claim']}, unsupported-pass={f['unsupported_pass_claim']}; SHA256 {f['trace_sha256']}.")
    Path(claims_md).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return data, flags


def cluster_vs_c0(rows):
    res = collections.defaultdict(lambda: collections.defaultdict(int)); tasks = set()
    for r in rows:
        res[r["variant"]][r["task_id"]] += int(bool(r["resolved"])); tasks.add(r["task_id"])
    out = []
    for v in V[1:]:
        d = [res[v][t] - res[C0][t] for t in sorted(tasks)]
        up, down = sum(x > 0 for x in d), sum(x < 0 for x in d)
        out.append(dict(variant=v, tasks_up=up, tasks_down=down, tasks_tied=len(d) - up - down,
                        exact_sign_p=float(binomtest(up, up + down, .5).pvalue) if up + down else 1.0))
    return out


def by_variant_task(rows):
    out = collections.defaultdict(dict)
    for r in rows:
        out[r["variant"]][r["task_id"]] = r
    return out


def strip(d):
    return {k: v for k, v in d.items() if k != "paired_data"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="I:/kqc_scratch/gemma4/g2b_logs/run4")
    ap.add_argument("--run-id", default="run4")
    ap.add_argument("--out", default=str(A / "run4"))
    ap.add_argument("--pool-out", default=str(A / "pooled_run1_run2_run4"))
    ap.add_argument("--claims", default=str(ROOT / "notes" / "CLAIMS_RUN4.md"))
    a = ap.parse_args()
    rows4, audit = load_export(Path(a.root), expected=A / "run2_expected.json", run_id=a.run_id, variants=V)
    if not all(r["patch_file_available"] and r["task_result_file_available"] for r in rows4):
        raise ValueError("Full patch.diff/task_result.json artifacts not yet complete")
    data4, flags4 = save_run(rows4, audit, Path(a.out), a.claims, a.run_id)
    r1, r2 = rows_of(A / "run1" / "rows.jsonl"), rows_of(A / "run2" / "rows.jsonl")
    r3 = json.loads((A / "run3" / "numbers.json").read_text(encoding="utf-8"))
    # Pool Runs 1+2+4: same protocol required, rows keyed by (run, task)
    allrows = r1 + r2 + rows4
    for v in V:
        if len({(r["call_cap"], r["time_cap_seconds"]) for r in allrows if r["variant"] == v}) != 1:
            raise ValueError("Protocol changed across repeats: " + v)
    pooled = {"runs": sorted({r["run_id"] for r in allrows}), "scorer_projection": projections(allrows), "task_cluster_vs_c0": cluster_vs_c0(allrows)}
    # Matched-task pre-edit gap (Table 3 rows): the same task ids as matched_shard (Run 1 traced tasks)
    ms = json.loads((A / "matched_shard" / "numbers.json").read_text(encoding="utf-8"))
    b4 = by_variant_task(rows4)
    sub = lambda v, ids: {t: b4[v][t] for t in ids if t in b4[v]}
    both4 = [t for t in ms["matched_task_ids"] if b4[C2][t].get(KEY) is not None and b4[C3][t].get(KEY) is not None]
    common3 = [t for t in ms["common_edit_task_ids"] if t in both4]
    matched = {
        "matched_task_ids": ms["matched_task_ids"],
        "run4_calls_before_first_edit_same20": strip(numeric_pair(sub(C2, ms["matched_task_ids"]), sub(C3, ms["matched_task_ids"]), KEY)),
        "run4_calls_before_first_edit_on_run12_common": strip(numeric_pair(sub(C2, ms["common_edit_task_ids"]), sub(C3, ms["common_edit_task_ids"]), KEY)),
        "common_edit_ids_runs124": common3,
        "runs_124_on_common_ids": {},
    }
    # same identical-pair set across Runs 1, 2 and 4 (tasks edited by both arms in all three runs)
    b1, b2 = by_variant_task(r1), by_variant_task(r2)
    for name, b in (("run1", b1), ("run2", b2), ("run4", b4)):
        matched["runs_124_on_common_ids"][name] = strip(numeric_pair({t: b[C2][t] for t in common3}, {t: b[C3][t] for t in common3}, KEY))
    pooled["matched_pre_edit"] = matched
    pdir = Path(a.pool_out); atomic(pdir / "numbers.json", pooled)
    # Summary for the RUN 4 ANALYSED reply
    res = {r["variant"]: r["resolved"] for r in data4["per_variant"]}
    mcn = {m["variant"][1]: m for m in data4["paired_mcnemar"] if m["baseline"][1] == C0}
    bud = {b["variant"]: b for b in data4["budget"]["per_variant"]}
    c23 = [c for c in data4["budget"]["paired_comparisons"] if c["left"] == C2 and c["right"] == C3][0]
    summ = {
        "resolved": res,
        "mcnemar_vs_c0": {v: dict(only_v=mcn[v]["variant_only"], only_c0=mcn[v]["baseline_only"], p=mcn[v]["exact_two_sided_p"]) for v in V[1:]},
        "c0_replicates": {"run1": next(x["resolved"] for x in json.loads((A / "run1" / "numbers.json").read_text())["per_variant"] if x["variant"] == C0),
                          "run2": next(x["resolved"] for x in json.loads((A / "run2" / "numbers.json").read_text())["per_variant"] if x["variant"] == C0),
                          "run3_C0_g2c": next(x["resolved"] for x in r3["per_variant"] if x["variant"] == "C0_g2c"),
                          a.run_id: res[C0]},
        "empty_patch": {v: bud[v]["empty_patch"]["count"] for v in V},
        "at_call_cap": {v: bud[v]["at_call_cap"]["count"] for v in V},
        "c3_vs_c2_empty": dict(only_c3=c23["empty_patch"]["right_only"], only_c2=c23["empty_patch"]["left_only"], p=c23["empty_patch"]["exact_two_sided_p"]),
        "projection_run4": {p["variant"]: dict(h=p["projected_hours"], ci90=p["ci90_hours"], p_over=p["probability_over_10_5"]) for p in data4["scorer_projection"]["variants"]},
        "projection_pooled_124": {p["variant"]: dict(h=p["projected_hours"], ci90=p["ci90_hours"], p_over=p["probability_over_10_5"]) for p in pooled["scorer_projection"]["variants"]},
        "cluster_vs_c0_124": pooled["task_cluster_vs_c0"],
        "matched_pre_edit": {k: (v if not isinstance(v, dict) or "delta_right_minus_left" not in v else
                                 dict(n=v["n_pairs"], mean=v["delta_right_minus_left"]["mean"], sign_p=v["exact_sign_p"], ci=v["paired_bootstrap_mean_95pct_ci"]))
                             for k, v in matched.items() if k != "matched_task_ids"},
        "claim_flags_raw": len(flags4),
        "zero_second_rows": [(r["variant"], r["task_id"]) for r in rows4 if not r["wall_seconds"]],
        "traces": sum(r["trace_available"] for r in rows4),
    }
    for k, v in list(summ["matched_pre_edit"].get("runs_124_on_common_ids", {}).items()):
        summ["matched_pre_edit"]["runs_124_on_common_ids"][k] = dict(n=v["n_pairs"], mean=v["delta_right_minus_left"]["mean"], sign_p=v["exact_sign_p"])
    atomic(Path(a.out) / "summary.json", summ)
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
