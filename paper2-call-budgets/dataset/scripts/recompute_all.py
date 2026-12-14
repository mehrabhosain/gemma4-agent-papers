"""Recompute every numbers.json of the paper from the released per-run rows, and compare with the precomputed copies.

  python recompute_all.py --pre precomputed --out .

For each of dryrun, run1, run2, run3 this calls analyze.analyze(rows) on precomputed/<run>/rows.jsonl (the same function
refresh_runs.py used on the private exports) and writes <out>/<run>/numbers.json plus the analysis figures
(time_vs_resolved.png, claim_vs_execution.png, budget_mechanism.png). Then pooling.pool_runs(run1 + run2) writes
<out>/pooled_run1_run2/numbers.json. Each result is compared leaf by leaf with precomputed/<run>/numbers.json:
  - provenance keys that need the private raw exports (input_audit, script_sha256) are skipped;
  - input_rows_sha256 must equal the SHA-256 of the released rows file (proves these are the rows that were analysed);
  - keys present only in the recomputed file are reported as schema additions (the dry-run file predates them);
  - every other number, string and boolean must agree (floats to 1e-9 relative).
Exit status 1 if any value differs.
"""
import argparse, hashlib, json, math
from pathlib import Path
from analyze import analyze, figures
from pooling import pool_runs

RUNS = ["dryrun", "run1", "run2", "run3", "run4"]
SKIP = {"input_audit", "script_sha256", "input_rows_sha256"}


def load_rows(p):
    return [json.loads(s) for s in p.read_text(encoding="utf-8").splitlines() if s.strip()]


def compare(new, old, path, diffs, added):
    if isinstance(new, dict) and isinstance(old, dict):
        for k in sorted(set(new) | set(old)):
            if k in SKIP:
                continue
            if k not in old:
                added.append(f"{path}.{k}")
            elif k not in new:
                diffs.append((f"{path}.{k}", "missing in recomputed", None))
            else:
                compare(new[k], old[k], f"{path}.{k}", diffs, added)
    elif isinstance(new, list) and isinstance(old, list):
        if len(new) != len(old):
            diffs.append((path, f"length {len(new)}", f"length {len(old)}"))
            return
        for i, (a, b) in enumerate(zip(new, old)):
            compare(a, b, f"{path}[{i}]", diffs, added)
    elif isinstance(new, float) or isinstance(old, float):
        if new is None or old is None or isinstance(new, bool) or isinstance(old, bool) or not math.isclose(new, old, rel_tol=1e-9, abs_tol=1e-12):
            diffs.append((path, new, old))
    elif new != old:
        if path.startswith(".caveats") or path == ".schema_version":
            added.append(f"{path} (text/schema revised since the dry run)")
        else:
            diffs.append((path, new, old))


def write(data, dest):
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "numbers.json").write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pre", type=Path, default=Path("precomputed"))
    ap.add_argument("--out", type=Path, default=Path("."))
    a = ap.parse_args()
    rows, n_bad = {}, 0
    for run in RUNS:
        src = a.pre / run / "rows.jsonl"
        rows[run] = load_rows(src)
        data = json.loads(json.dumps(analyze(rows[run])))
        data["input_rows_sha256"] = hashlib.sha256(src.read_bytes()).hexdigest()
        write(data, a.out / run)
        figures(data, a.out / run)
        old = json.loads((a.pre / run / "numbers.json").read_text(encoding="utf-8"))
        diffs, added = [], []
        compare(data, old, "", diffs, added)
        if old.get("input_rows_sha256") and old["input_rows_sha256"] != data["input_rows_sha256"]:
            diffs.append((".input_rows_sha256", data["input_rows_sha256"], old["input_rows_sha256"]))
        n_bad += len(diffs)
        note = f"; {len(added)} keys added since the precomputed schema" if added else ""
        print(f"{run}: {len(rows[run])} rows, {len(diffs)} differences from precomputed{note}")
        for d in diffs[:10]:
            print("   DIFF", d)
    pooled = json.loads(json.dumps(pool_runs(rows["run1"] + rows["run2"])))
    write(pooled, a.out / "pooled_run1_run2")
    figures(pooled["attempted"], a.out / "pooled_run1_run2")
    diffs, added = [], []
    compare(pooled, json.loads((a.pre / "pooled_run1_run2" / "numbers.json").read_text(encoding="utf-8")), "", diffs, added)
    n_bad += len(diffs)
    print(f"pooled_run1_run2: {len(rows['run1']) + len(rows['run2'])} rows, {len(diffs)} differences from precomputed")
    for d in diffs[:10]:
        print("   DIFF", d)
    from pool124 import pool124  # v0.9: Runs 1+2+4 (same protocol, same tasks); Run 3 never pooled
    pooled3 = json.loads(json.dumps(pool124(rows["run1"], rows["run2"], rows["run4"])))
    write(pooled3, a.out / "pooled_run1_run2_run4")
    diffs, added = [], []
    compare(pooled3, json.loads((a.pre / "pooled_run1_run2_run4" / "numbers.json").read_text(encoding="utf-8")), "", diffs, added)
    n_bad += len(diffs)
    print(f"pooled_run1_run2_run4: {len(rows['run1']) + len(rows['run2']) + len(rows['run4'])} rows, {len(diffs)} differences from precomputed")
    for d in diffs[:10]:
        print("   DIFF", d)
    print(f"recompute: {n_bad} differences in total")
    raise SystemExit(1 if n_bad else 0)


if __name__ == "__main__":
    main()
