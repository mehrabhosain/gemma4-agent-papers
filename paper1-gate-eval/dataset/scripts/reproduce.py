"""Gate-Eval: rebuild Tables 1-2, Figures 1-4 and the in-text numbers of the write-up from the released dataset, on CPU.

  python reproduce.py --data <dataset root> --work <writable dir>          # fast path, about one minute
  python reproduce.py --data <dataset root> --work <writable dir> --full   # also re-runs the two execution-heavy analyses

The dataset root holds runs2/ (the 984 proposals), scripts/, precomputed/ and the repository-scale JSON exports.
Everything is copied into --work first (Kaggle input mounts are read-only), then run with the scripts' own commands:

  python analyze.py runs2/gemma-4-e4b-it runs2/gemma-4-e2b-it > runs2/summary.md
  python token_cost.py runs2/gemma-4-e4b-it runs2/gemma-4-e2b-it
  python truncation_sensitivity.py
  python d2_majority.py runs2 > runs2/d2_majority.md
  python figures.py --runs runs2 --out figures
  (--full) python posthoc.py runs2/gemma-4-e4b-it runs2/gemma-4-e2b-it > runs2/posthoc.md
  (--full) python agreement_baseline.py runs2/<tag> --problems runs2/<tag>/problems.jsonl [--first-attempt] > runs2/agreement[_first]_<tag>.md

The fast path takes posthoc.md and the four agreement_*.md from precomputed/ (they execute every proposal's tests in
subprocesses: about 2.5 minutes for posthoc.py and about 17 minutes per agreement_baseline.py run on one CPU core). The final
step (check_paper_numbers.py) checks the listed numeric targets against the regenerated analyses and the repository exports,
and prints Table 2 rebuilt from the per-candidate rows.
No model is loaded, nothing is downloaded, and no competition data is read: the repository-scale files hold task ids,
labels and verdicts only.
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, time

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.1f}s] {msg}", flush=True)


def find_data():
    for pat in ("/kaggle/input/*/runs2", "/kaggle/input/*/*/runs2", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dataset", "runs2")):
        hits = glob.glob(pat)
        if hits:
            return os.path.dirname(hits[0])
    sys.exit("dataset not found: pass --data")


def run(cmd, cwd, out=None):
    log("$ " + " ".join(cmd) + (f" > {out}" if out else ""))
    with (open(os.path.join(cwd, out), "w", encoding="utf-8") if out else open(os.devnull, "w")) as f:
        r = subprocess.run([sys.executable, "-B"] + cmd, cwd=cwd, stdout=f if out else subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit(f"FAILED ({r.returncode}): {' '.join(cmd)}\n{r.stderr[-3000:]}")
    return r.stdout or ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=None)
    ap.add_argument("--work", default=os.path.join(os.getcwd(), "gate_eval_work"))
    ap.add_argument("--full", action="store_true", help="re-run posthoc.py and agreement_baseline.py instead of using precomputed/")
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
    for s in glob.glob(os.path.join(data, "scripts", "*.py")):
        shutil.copy(s, work)
    runs = os.path.join(work, "runs2")
    if os.path.isdir(runs):
        shutil.rmtree(runs)
    shutil.copytree(os.path.join(data, "runs2"), runs)

    # 1. Table 1 main rows, D subset, diagnostics, paired differences
    run(["analyze.py", "runs2/gemma-4-e4b-it", "runs2/gemma-4-e2b-it"], work, "runs2/summary.md")
    # 2. token cost per accepted correct proposal
    tok = run(["token_cost.py", "runs2/gemma-4-e4b-it", "runs2/gemma-4-e2b-it"], work)
    # 3. truncation sensitivity
    trunc = run(["truncation_sensitivity.py"], work)
    # 4-5. execution-heavy analyses: precomputed unless --full
    pre = os.path.join(data, "precomputed")
    names = ["posthoc.md"] + [f"agreement{p}_{t}.md" for t in ("gemma-4-e4b-it", "gemma-4-e2b-it") for p in ("", "_first")]
    if a.full:
        run(["posthoc.py", "runs2/gemma-4-e4b-it", "runs2/gemma-4-e2b-it"], work, "runs2/posthoc.md")
        for t in ("gemma-4-e4b-it", "gemma-4-e2b-it"):
            run(["agreement_baseline.py", f"runs2/{t}", "--problems", f"runs2/{t}/problems.jsonl"], work, f"runs2/agreement_{t}.md")
            run(["agreement_baseline.py", f"runs2/{t}", "--problems", f"runs2/{t}/problems.jsonl", "--first-attempt"], work, f"runs2/agreement_first_{t}.md")
    else:
        for n in names:
            shutil.copy(os.path.join(pre, n), runs)
        log(f"copied precomputed {', '.join(names)} (use --full to regenerate)")
    # 6. agreement vs gates
    run(["d2_majority.py", "runs2"], work, "runs2/d2_majority.md")
    # 7. figures (also numbers.json: G2L, majority points, cascade counts, confidence histogram)
    run(["figures.py", "--runs", "runs2", "--out", "figures"], work)
    # 8-9. repository scale: Table 2 from the per-candidate export; receipt counts
    table2 = json.load(open(os.path.join(data, "repo_scale_table2_rows.json"), encoding="utf-8"))
    receipts = json.load(open(os.path.join(data, "repo_scale_receipt_counts.json"), encoding="utf-8"))
    ev_path = os.path.join(data, "repo_scale_evidence.json")   # per-test validity + receipt events re-derived from the traces
    evidence = json.load(open(ev_path, encoding="utf-8")) if os.path.exists(ev_path) else None
    # 10. Table 2 from the rows, then check the listed numeric targets
    sys.path.insert(0, work)
    import check_paper_numbers as C
    with open(os.path.join(work, "table2.md"), "w", encoding="utf-8") as f:
        f.write(C.table2_markdown(table2))
    mode = "FULL (--full: posthoc.md and agreement_*.md regenerated by execution)" if a.full else "FAST (posthoc.md and agreement_*.md copied from precomputed/; everything else regenerated)"
    log("mode: " + mode)
    with open(os.path.join(work, "mode.txt"), "w", encoding="utf-8") as f:
        f.write(mode + "\n")
    n_ok, n_fail = C.check(work, tok, trunc, table2, receipts, a.full, evidence)
    log(f"paper numbers: {n_ok} checked, {n_fail} mismatches")
    log("outputs: runs2/summary.md (Table 1), table2.md (Table 2), runs2/d2_majority.md, runs2/posthoc.md, figures/fig1-4.png, figures/numbers.json, figures/README.md")
    if n_fail:
        sys.exit(1)


if __name__ == "__main__":
    main()
