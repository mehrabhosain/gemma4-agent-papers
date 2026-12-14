"""Check every number printed in the write-up against values recomputed from the released rows.

  python check_paper_numbers.py --numbers paper_numbers.json --root <dir with recomputed run1/ run2/ run3/ dryrun/ pooled_run1_run2/> --pre <precomputed dir>

paper_numbers.json (written by make_paper_numbers.py from the analysis outputs) lists each number in the paper:
  {"id", "text_in_paper", "value", and one of
     "source": "<run>/numbers.json:<path>" with "round" and "scale"   -> value == round(get(source) * scale, round)
     "sources": [a, b], "op": "a-b" (or a sum), "round"                -> value == round(a - b, round)
     "check": "external", "note"                                       -> not in any numbers.json (leaderboard scores,
                                                                          configuration facts); listed, not checked}
round 0 means an integer. <path> is dot-separated; a segment "name[key=val]" picks the list element whose `key` equals
`val`, "name[key/i=val]" compares element[key][i], and "name[i]" indexes. Each <run>/numbers.json is read from --root,
which reproduce.py fills with numbers recomputed from the released rows (recompute_all.py), not the precomputed copies.

Two "external" entries are in fact derivable from released files and are checked here as well:
  s44_flags     raw claim flags per run (claim_flags.json) and traces per run (coverage.trace_rows),
  s44_verdicts  hand-adjudication categories (run1_claim_adjudications.json + run23_claim_adjudications.json).
Prints "<n> checked, <m> mismatches"; exit 1 if any mismatch.
"""
import argparse, json, re, sys
from pathlib import Path

_cache = {}


def get(root, ref):
    f, path = ref.split(":", 1)
    f = f.replace("\\", "/").removeprefix("analysis/")
    if f not in _cache:
        _cache[f] = json.loads((root / f).read_text(encoding="utf-8"))
    x = _cache[f]
    for seg in path.split("."):
        m = re.fullmatch(r"([^\[]+)(?:\[([^\]=]+)(?:=([^\]]+))?\])?", seg)
        if not m:
            raise ValueError(f"bad path segment {seg!r} in {ref}")
        name, k, v = m.groups()
        x = x[name]
        if k is not None:
            if v is None:
                x = x[int(k)]
            else:
                kk, _, ki = k.partition("/")
                hits = [e for e in x if str(e[kk][int(ki)] if ki else e.get(kk)) == v]
                if len(hits) != 1:
                    raise ValueError(f"{len(hits)} elements match [{k}={v}] in {ref}")
                x = hits[0]
    return x


def rounded(val, n):
    return round(val, n) if n else int(round(val))


def same(a, b):
    if isinstance(a, list) or isinstance(b, list):
        return isinstance(a, list) and isinstance(b, list) and len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= 1e-9
    return a == b


def released_external(pre, root, eid):
    """Values of the two 'external' entries that the released files can recompute; None for the rest."""
    if eid == "s44_flags":
        flags = [len(json.loads((pre / r / "claim_flags.json").read_text(encoding="utf-8"))) for r in ("run1", "run2", "run3", "run4")]
        traces = [get(root, f"{r}/numbers.json:coverage.trace_rows") for r in ("run1", "run2", "run3", "run4")]
        return flags + traces
    if eid == "s44_verdicts":
        adj = []
        for f in ("run23_claim_adjudications.json", "run4_claim_adjudications.json", "run1_claim_adjudications.json"):
            adj += json.loads((pre / f).read_text(encoding="utf-8"))
        cats = [a["category"] for a in adj]
        return [cats.count("supported_by_adhoc_probe"), cats.count("failed_execution_verification_claim"),
                cats.count("lexical_false_positive"), cats.count("execution_ambiguous_outcome"),
                sum(a.get("nonexistent_execution_confirmed") is True for a in adj)]
    return None


def check(numbers_file, root, pre, verbose=False):
    spec = json.loads(Path(numbers_file).read_text(encoding="utf-8"))
    entries = spec["numbers"] if isinstance(spec, dict) else spec
    ok = bad = 0
    external = []
    for e in entries:
        try:
            if e.get("check") == "external":
                got = released_external(pre, root, e["id"])
                if got is None:
                    external.append(e)
                    continue
            elif "sources" in e:
                a, b = (get(root, s) for s in e["sources"])
                got = rounded(a - b if e["op"] == "a-b" else a + b, e.get("round", 0))
            else:
                got = rounded(get(root, e["source"]) * e.get("scale", 1.0), e.get("round", 0))
        except Exception as exc:  # unresolvable path counts as a mismatch
            got = f"ERROR {type(exc).__name__}: {exc}"
        if same(got, e["value"]):
            ok += 1
            if verbose:
                print(f"  ok        {e['id']:24s} {str(e['value']):>14s}   {e['text_in_paper'][:60]}")
        else:
            bad += 1
            print(f"  MISMATCH  {e['id']:24s} paper {e['value']!r} recomputed {got!r}   ({e['text_in_paper'][:60]})")
    for e in external:
        print(f"  external  {e['id']:24s} {str(e['value'])[:40]:>14s}   not in the released analysis: {e.get('note', '')}")
    print(f"{ok + bad} numbers checked against the recomputed analysis ({len(external)} external, listed above, not checkable from released data)")
    print(f"paper numbers: {ok + bad} checked, {bad} mismatches")
    return ok, bad, len(external)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--numbers", type=Path, default=Path("paper_numbers.json"))
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--pre", type=Path, default=Path("precomputed"))
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args()
    _, bad, _ = check(a.numbers, a.root, a.pre, a.verbose)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
