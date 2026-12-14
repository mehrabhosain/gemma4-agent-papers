"""Matched-population replication check for Table 3 (integrator msg 38; both P2 editors' top analytic point).

  python -B analysis/matched_shard.py [ROWS_DIR [OUT_DIR]]   # reads ROWS_DIR/run1|run2/rows.jsonl; writes OUT_DIR/matched_shard/numbers.json
  (both default to analysis/; the release reproduce runs it as: matched_shard.py precomputed .)

Run 1 kept traces only for its shard-1 tasks, so its C3 - C2 calls-before-first-edit comparison covers a different task population
than Run 2's (all 50 tasks). This script restricts both runs to the SAME task ids: the tasks with Run 1 traces for both C2 and C3.
On that matched set it reports, per run:
  - calls_before_first_edit: C3 minus C2 over tasks where both arms made a detected source edit (same rule and functions as
    budget_analysis.numeric_pair: exact sign test, 10,000 paired bootstrap resamples, seed 20261110);
  - calls_before_first_edit_common: the same, restricted to tasks where both arms edited in BOTH runs (identical pairs in both runs);
  - empty_patch: C3 vs C2 (exact McNemar via budget_analysis.binary_pair) on the matched tasks.
No row is imputed; runs with no detected source edit are censored exactly as in the main analysis.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from budget_analysis import numeric_pair, binary_pair  # noqa: E402

A = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE
C2, C3 = "C2_calls40_31b", "C3_evidence_calls40_31b"
KEY = "calls_before_first_edit"


def load(run):
    rows = [json.loads(l) for l in (A / run / "rows.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    return {v: {r["task_id"]: r for r in rows if r["variant"] == v} for v in (C2, C3)}


def strip(d):
    return {k: v for k, v in d.items() if k != "paired_data"}


def main():
    r1, r2 = load("run1"), load("run2")
    tasks = sorted(t for t in r1[C2] if r1[C2][t].get("trace_available") and r1[C3].get(t, {}).get("trace_available"))
    sub = lambda run, v: {t: run[v][t] for t in tasks}
    both = lambda run, t: run[C2][t].get(KEY) is not None and run[C3][t].get(KEY) is not None
    common = [t for t in tasks if both(r1, t) and both(r2, t)]
    subc = lambda run, v: {t: run[v][t] for t in common}
    out = {"method": __doc__.split("On that matched set")[0].strip().splitlines()[-1].strip(),
           "matched_task_ids": tasks, "n_matched_tasks": len(tasks), "common_edit_task_ids": common, "runs": {}}
    for name, run in (("run1", r1), ("run2", r2)):
        out["runs"][name] = {
            "calls_before_first_edit": strip(numeric_pair(sub(run, C2), sub(run, C3), KEY)),
            "calls_before_first_edit_common": strip(numeric_pair(subc(run, C2), subc(run, C3), KEY)),
            "empty_patch": binary_pair(sub(run, C2), sub(run, C3), "empty_patch"),
        }
    dst = OUT / "matched_shard" / "numbers.json"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("matched tasks", len(tasks), "common-edit tasks", len(common))
    for name in ("run1", "run2"):
        x = out["runs"][name]
        for k in ("calls_before_first_edit", "calls_before_first_edit_common"):
            c = x[k]
            print(name, k, "pairs", c["n_pairs"], "mean", round(c["delta_right_minus_left"]["mean"], 2) if c["n_pairs"] else None,
                  "+/-/0", c["positive"], c["negative"], c["tied"], "sign p", round(c["exact_sign_p"], 3), "ci", c["paired_bootstrap_mean_95pct_ci"])
        e = x["empty_patch"]
        print(name, "empty C3-only/C2-only", e["right_only"], e["left_only"], "p", round(e["exact_two_sided_p"], 3), "n", e["n_pairs"])


if __name__ == "__main__":
    main()
