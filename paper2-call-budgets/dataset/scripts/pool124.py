"""Three-run pool for the v0.9 draft: Runs 1, 2 and 4 (identical protocol, same 50 tasks). Pure function of the safe rows.

Same computations as analysis/run4_analysis.py (which wrote analysis/pooled_run1_run2_run4/numbers.json):
  scorer_projection   projection.projections over all three runs (task-cluster bootstrap carries a task's runs together)
  task_cluster_vs_c0  per task: variant's resolved count over the runs minus C0's; exact sign test over up + down tasks (descriptive)
  matched_pre_edit    C3 - C2 calls before the first source edit on the same task ids (tasks with Run 1 traces for C2 and C3;
                      common = tasks both arms edited in Runs 1 and 2, then restricted to those also edited in Run 4)
Run 3 (C5) is never pooled. Pooled tests are descriptive; per-run McNemar tests stay primary.
"""
import collections
from scipy.stats import binomtest
from projection import projections
from budget_analysis import numeric_pair

V = ["C0_idris_v24_31b", "C2_calls40_31b", "C3_evidence_calls40_31b", "C4_small_results_31b"]
C0, C2, C3 = V[0], V[1], V[2]
KEY = "calls_before_first_edit"


def _by(rows):
    out = collections.defaultdict(dict)
    for r in rows:
        out[r["variant"]][r["task_id"]] = r
    return out


def _strip(d):
    return {k: v for k, v in d.items() if k != "paired_data"}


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


def pool124(r1, r2, r4):
    allrows = r1 + r2 + r4
    for v in V:
        if len({(r["call_cap"], r["time_cap_seconds"]) for r in allrows if r["variant"] == v}) != 1:
            raise ValueError("Protocol changed across repeats: " + v)
    b1, b2, b4 = _by(r1), _by(r2), _by(r4)
    both = lambda b, t: b[C2][t].get(KEY) is not None and b[C3][t].get(KEY) is not None
    matched = sorted(t for t in b1[C2] if b1[C2][t].get("trace_available") and b1[C3].get(t, {}).get("trace_available"))
    common12 = [t for t in matched if both(b1, t) and both(b2, t)]
    sub = lambda b, v, ids: {t: b[v][t] for t in ids if t in b[v]}
    common124 = [t for t in common12 if both(b4, t)]
    mp = {"matched_task_ids": matched,
          "run4_calls_before_first_edit_same20": _strip(numeric_pair(sub(b4, C2, matched), sub(b4, C3, matched), KEY)),
          "run4_calls_before_first_edit_on_run12_common": _strip(numeric_pair(sub(b4, C2, common12), sub(b4, C3, common12), KEY)),
          "common_edit_ids_runs124": common124,
          "runs_124_on_common_ids": {n: _strip(numeric_pair({t: b[C2][t] for t in common124}, {t: b[C3][t] for t in common124}, KEY))
                                     for n, b in (("run1", b1), ("run2", b2), ("run4", b4))}}
    return {"runs": sorted({r["run_id"] for r in allrows}), "scorer_projection": projections(allrows),
            "task_cluster_vs_c0": cluster_vs_c0(allrows), "matched_pre_edit": mp}
