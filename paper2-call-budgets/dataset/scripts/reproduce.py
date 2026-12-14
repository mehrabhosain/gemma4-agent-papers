"""Paper 2: rebuild Tables 2-3, the C5 numbers (Section 4.3), the claim-audit counts and both figures from the released
per-run rows, on CPU, then check every number printed in the write-up.

  python reproduce.py --data <dataset root> --work <writable dir>      # about 15 seconds

The dataset root holds scripts/ and precomputed/ (per-run rows.jsonl, numbers.json, claim flags, hand adjudications).
Everything is copied into --work first (Kaggle input mounts are read-only), then these steps run:

  1. python check_rows_safe.py precomputed            every string in the released rows is a hash, locator, id or label
  2. python run_offline_tests.py --pre precomputed    analysis unit tests that need no raw logs (7 that do are skipped)
  3. python recompute_all.py --pre precomputed --out .   numbers.json for dryrun, run1, run2, run3 and the Run 1+2 pool,
                                                       recomputed from rows.jsonl and compared with the precomputed copies
  3b. python cluster_tests.py precomputed .           task-cluster sign tests vs C0 (Table 2), Runs 1+2
  3c. python matched_shard.py precomputed .           Table 3 pre-edit rows on the same task ids in both runs
  4. python paper_tables.py --root . --pre precomputed > tables.md     Table 2, Table 3, Section 4.3, Section 4.4
  5. python paper_figures.py                          fig_budget_time.png (Figure 1), fig_replication.png (Figure 2)
  6. python check_paper_numbers.py --numbers paper_numbers.json --root . --pre precomputed
                                                       every number in the paper vs the recomputed values: "0 mismatches"

No model is loaded, nothing is downloaded, and no competition data is read: the raw agent traces are not released
(they contain competition task and repository material); the rows keep only ids, labels, counts, times, hashes and
trace locators. Building rows.jsonl from the raw traces (parse_runs.py / g2b_adapter.py / refresh_runs.py) therefore
cannot be rerun from this dataset.
"""
import argparse, glob, os, shutil, subprocess, sys, time

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.1f}s] {msg}", flush=True)


def find_data():
    here = os.path.dirname(os.path.abspath(__file__))
    for pat in ("/kaggle/input/*/precomputed", "/kaggle/input/*/*/precomputed", os.path.join(here, "..", "precomputed"), os.path.join(here, "..", "dataset", "precomputed")):
        hits = glob.glob(pat)
        if hits:
            return os.path.dirname(hits[0])
    sys.exit("dataset not found: pass --data")


def run(cmd, cwd, out=None):
    log("$ python " + " ".join(cmd) + (f" > {out}" if out else ""))
    r = subprocess.run([sys.executable, "-B"] + cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8")
    if out:
        with open(os.path.join(cwd, out), "w", encoding="utf-8") as f:
            f.write(r.stdout)
    else:
        print(r.stdout.rstrip(), flush=True)
    if r.returncode:
        sys.exit(f"FAILED ({r.returncode}): {' '.join(cmd)}\n{r.stdout[-3000:]}")
    return r.stdout


def main():
    if hasattr(sys.stdout, "reconfigure"):  # tables contain an en dash; keep the log UTF-8 on any console
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=None, help="dataset root (holds scripts/ and precomputed/)")
    ap.add_argument("--work", default=os.path.join(os.getcwd(), "paper2_work"))
    ap.add_argument("--numbers", default=None, help="paper_numbers.json (default: <data>/scripts/paper_numbers.json)")
    a = ap.parse_args()
    data = os.path.abspath(a.data or find_data())
    work = os.path.abspath(a.work)
    os.makedirs(work, exist_ok=True)
    for k in ("TEMP", "TMP", "MPLCONFIGDIR"):  # keep scratch inside --work
        os.environ[k] = os.path.join(work, "tmp")
    os.makedirs(os.environ["TEMP"], exist_ok=True)
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    os.environ["PYTHONUTF8"] = "1"

    log(f"dataset {data} -> work {work}")
    for s in glob.glob(os.path.join(data, "scripts", "*")):
        if os.path.isfile(s):
            shutil.copy(s, work)
    pre = os.path.join(work, "precomputed")
    if os.path.isdir(pre):
        shutil.rmtree(pre)
    shutil.copytree(os.path.join(data, "precomputed"), pre)
    numbers = os.path.abspath(a.numbers) if a.numbers else os.path.join(work, "paper_numbers.json")
    if not os.path.exists(numbers):
        sys.exit(f"paper_numbers.json not found: {numbers}")

    run(["check_rows_safe.py", "precomputed"], work)
    run(["run_offline_tests.py", "--pre", "precomputed"], work)
    run(["recompute_all.py", "--pre", "precomputed", "--out", "."], work)
    run(["cluster_tests.py", "precomputed", "."], work)
    run(["matched_shard.py", "precomputed", "."], work)
    run(["paper_tables.py", "--root", ".", "--pre", "precomputed"], work, "tables.md")
    print(open(os.path.join(work, "tables.md"), encoding="utf-8").read(), flush=True)
    run(["paper_figures.py"], work)
    run(["paper_tables_v09.py", "--root", "."], work, "tables_v09.md")   # v0.9: Tables 2-3 with Run 4
    print(open(os.path.join(work, "tables_v09.md"), encoding="utf-8").read(), flush=True)
    run(["paper_figures_v09.py"], work)                                  # v0.9: Figures 1-2 (Runs 1, 2 and 4)
    out = run(["check_paper_numbers.py", "--numbers", numbers, "--root", ".", "--pre", "precomputed"], work)
    log("outputs: tables.md (Tables 2-3, Sections 4.3-4.4), fig_budget_time.png, fig_replication.png, "
        "<run>/numbers.json (recomputed), <run>/*.png (analysis figures)")
    if " 0 mismatches" not in out:
        sys.exit(1)


if __name__ == "__main__":
    main()
