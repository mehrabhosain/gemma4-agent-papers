"""Task-cluster sign tests of each 40-call variant against C0, pooling Runs 1 and 2 (review 1d45 must-fix 4).

  python -B analysis/cluster_tests.py [ROWS_DIR [OUT_DIR]]   # reads ROWS_DIR/run1|run2/rows.jsonl; writes OUT_DIR/pooled_run1_run2/task_cluster_vs_c0.json
  (both default to analysis/; the release reproduce runs it as: cluster_tests.py precomputed .)

Per task: d = (variant's resolved count over both runs) - (C0's resolved count over both runs), each in {0, 1, 2}.
A task is "up" if d > 0, "down" if d < 0, tied if d = 0. Exact two-sided sign test (binomial, p = 0.5) over up + down tasks.
This counts tasks, not task-runs, so a task's two runs are never treated as independent pairs.
All tasks are kept (the Run 1 httpx_3672 setup failure is a shared 0 for every arm, so it cannot change any d).
"""
import json, sys, collections
from pathlib import Path
from scipy.stats import binomtest

A = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else A
C0 = "C0_idris_v24_31b"
VARIANTS = ["C2_calls40_31b", "C3_evidence_calls40_31b", "C4_small_results_31b"]


def main():
    res = collections.defaultdict(lambda: collections.defaultdict(int))
    tasks = set()
    for run in ("run1", "run2"):
        for line in (A / run / "rows.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            res[r["variant"]][r["task_id"]] += int(bool(r["resolved"]))
            tasks.add(r["task_id"])
    out = {"method": __doc__.split("Per task:")[1].strip(), "control": C0, "n_tasks": len(tasks), "variants": []}
    for v in VARIANTS:
        d = [res[v][t] - res[C0][t] for t in sorted(tasks)]
        up, down = sum(x > 0 for x in d), sum(x < 0 for x in d)
        out["variants"].append({"variant": v, "tasks_up": up, "tasks_down": down, "tasks_tied": len(d) - up - down,
                                "exact_sign_p": float(binomtest(up, up + down, 0.5).pvalue) if up + down else 1.0})
    dst = OUT / "pooled_run1_run2" / "task_cluster_vs_c0.json"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for v in out["variants"]:
        print(v)


if __name__ == "__main__":
    main()
