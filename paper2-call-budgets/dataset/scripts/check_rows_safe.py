"""Release safety check: every string in the released rows and claim files must be a locator, hash, id or label.

  python check_rows_safe.py <precomputed dir>

The released per-run rows (precomputed/<run>/rows.jsonl) and flag files (claim_flags.json,
run1_claim_adjudications.json, run23_claim_adjudications.json) were inspected field by field before release. This script re-checks it mechanically:
every string value must be one of
  - a SHA-256 hex digest (commands, traces, patches, task results and summaries are kept only as hashes),
  - a local file path (a trace locator: where the private raw log lives on the author's disk),
  - a task id (<repo>_<number>), a variant or run name, or a value from a short fixed label vocabulary,
  - (*claim_adjudications.json only) the hand adjudication: category, step references and a one-line verdict note.
Anything else (free text, code, commands, patches, test output, model prose) fails the check.
No field was dropped from the release because none failed; the check exits 1 if that ever changes.
"""
import json, re, sys
from pathlib import Path

HEX = re.compile(r"[0-9a-f]{64}")
PATH = re.compile(r"(?:[A-Za-z]:\\|/)[\w\\/.\- ]+\.(?:json|log|jsonl)")
TASK = re.compile(r"(?:fastapi|rich|requests|httpx)_\d+")
NAME = re.compile(r"[A-Za-z0-9_]{1,40}")  # variant / run ids such as C3_evidence_calls40_31b, g2b_logs_run1
LABELS = {"passed", "ran", "returned", "launch_failed", "runner_no_tests", "unknown", "inline_probe", "named_test_script",
          "other", "test_runner", "unparsed", "file_tool", "shell_literal_write", "31B", "E4B", "regex-v1"}
# keys whose value is the author's own hand-adjudication text (category, step references such as "edit s17; probe s19 exit 0",
# a one-line verdict note, adjudicator); never model, task or tool text. Allowed only in *claim_adjudications.json.
ADJ_KEYS = {"category", "interpretation", "evidence_steps", "adjudicator"}


def bad_strings(obj, path, adjudication):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if not NAME.fullmatch(k):
                yield path + "{key}", k
            if adjudication and k in ADJ_KEYS:
                continue
            yield from bad_strings(v, f"{path}.{k}", adjudication)
    elif isinstance(obj, list):
        for v in obj:
            yield from bad_strings(v, path + "[]", adjudication)
    elif isinstance(obj, str):
        if not (HEX.fullmatch(obj) or PATH.fullmatch(obj) or TASK.fullmatch(obj) or obj in LABELS or NAME.fullmatch(obj)):
            yield path, obj


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "precomputed")
    n_files = n_rows = 0
    failures = []
    for f in sorted(root.glob("*/rows.jsonl")) + sorted(root.glob("*/claim_flags.json")) + sorted(root.glob("*claim_adjudications.json")):
        n_files += 1
        adjudication = f.name.endswith("claim_adjudications.json")
        items = [json.loads(s) for s in f.read_text(encoding="utf-8").splitlines() if s.strip()] if f.suffix == ".jsonl" else json.loads(f.read_text(encoding="utf-8"))
        for row in items:
            n_rows += 1
            failures += [(f, p, s[:80]) for p, s in bad_strings(row, "", adjudication)]
    for f, p, s in failures[:20]:
        print(f"UNSAFE {f}: {p} = {s!r}")
    print(f"row safety: {n_files} files, {n_rows} records, {len(failures)} unsafe strings")
    sys.exit(1 if failures or not n_files else 0)


if __name__ == "__main__":
    main()
