"""Offline analyses on finished gate_eval runs (no model calls, no hidden tests needed).

1. Test drift / locked tests: does the repaired code still pass the author's FIRST-attempt tests? Policy G2L accepts
   only if the repaired code passes both its final tests and the original ones (repair may not weaken the evidence).
2. Cross-model reviewer: reviewer tests written by model B (spec only, never saw any code) run against model A's
   proposals for the same (task, seed). Gives the 2x2 author x reviewer matrix for G3.

  python posthoc.py runs/gemma-4-e4b-it runs/gemma-4-e2b-it > runs/posthoc.md
"""
import json, os, sys
from collections import defaultdict
import gate_eval as g
from analyze import load, stats, resamples, ci, fmt

NA = lambda v: v is not False


def problems(d):
    return {p["task_id"]: p for p in map(json.loads, open(os.path.join(d, "problems.jsonl"), encoding="utf-8"))}


def drift(d):
    meta, recs = load(d)
    P = problems(d)
    for r in recs:
        if r["rounds"] and r["code0"] and r["code"] != r["code0"]:
            st, _ = g.evidence(P[r["task_id"]], r["code0"], artifact=g.solution(r["code"]))
            r["ev_locked"] = st == "pass"
        else:
            r["ev_locked"] = r["ev"]
    return meta, recs


def cross(recs_a, recs_b, P):
    rb = {(r["task_id"], r["seed"]): r["review_code"] for r in recs_b}
    out = []
    for r in recs_a:
        rc = rb.get((r["task_id"], r["seed"]))
        v = g.review(P[r["task_id"]], g.solution(r["code"]), rc)
        out.append(dict(r, xreview=v))
    return out


def table(rows, pols):
    boots = list(resamples(rows))
    lines = ["| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision |", "|---|---|---|---|---|"]
    for name, pol in pols.items():
        s = stats(rows, pol)
        bs = [stats(b, pol) for b in boots]
        lines.append(f"| {name} | {100 * s['acc'] / s['n']:.1f} | {s['yld']:.1f} ({ci([b['yld'] for b in bs])}) | "
                     f"{s['far']:.1f} ({ci([b['far'] for b in bs])}) | {fmt(s['prec'], 3)} |")
    return "\n".join(lines)


def main(dirs):
    runs = {}
    for d in dirs:
        meta, recs = drift(d)
        runs[meta["model"]] = (d, recs)
        rep = [r for r in recs if r["rounds"] and r["code"] != r["code0"]]
        print(f"\n## {meta['model']}: test drift\n")
        print(f"- repaired proposals whose final code FAILS the author's original tests: "
              f"{sum(not r['ev_locked'] for r in rep)}/{len(rep)}; of those accepted by G2: "
              f"{sum(r['ev'] and not r['ev_locked'] for r in rep)}, wrong on the oracle: "
              f"{sum(r['ev'] and not r['ev_locked'] and not r['hid'] for r in rep)}\n")
        print(table(recs, {"G2 evidence + repair": lambda r: (r["ev"], r["hid"]),
                           "G2L repair, original tests locked": lambda r: (r["ev"] and r["ev_locked"], r["hid"]),
                           "G3 repair + reviewer": lambda r: (r["ev"] and NA(r["review"]), r["hid"]),
                           "G3L locked + reviewer": lambda r: (r["ev"] and r["ev_locked"] and NA(r["review"]), r["hid"])}))
    if len(runs) >= 2:
        print("\n## Cross-model reviewer (G3 = repaired code passes its evidence and the reviewer's tests)\n")
        print("| Author | Reviewer | accepted /100 | yield /100 | false accepts /100 | precision | reviewer false alarms on reference |")
        print("|---|---|---|---|---|---|---|")
        for ma, (da, ra) in runs.items():
            P = problems(da)
            for mb, (db, rb) in runs.items():
                rows = cross(ra, rb, P) if ma != mb else [dict(r, xreview=r["review"]) for r in ra]
                s = stats(rows, lambda r: (r["ev"] and NA(r["xreview"]), r["hid"]))
                fa_ref = [r["review_canon"] for r in rb if r.get("review_canon") is not None]
                print(f"| {ma.split('/')[-1]} | {mb.split('/')[-1]} | {100 * s['acc'] / s['n']:.1f} | {s['yld']:.1f} | "
                      f"{s['far']:.1f} | {fmt(s['prec'], 3)} | {sum(not x for x in fa_ref)}/{len(fa_ref)} |")
                if ma != mb:  # paired swap: same (task, seed) cases, own reviewer vs the other size's reviewer
                    own = lambda r: (r["ev"] and NA(r["review"]), r["hid"])
                    sw = lambda r: (r["ev"] and NA(r["xreview"]), r["hid"])
                    d = stats(rows, sw)["far"] - stats(rows, own)["far"]
                    bd = [stats(b, sw)["far"] - stats(b, own)["far"] for b in resamples(rows)]
                    print(f"- paired swap, author {ma.split('/')[-1]} reviewed by {mb.split('/')[-1]}: false accepts "
                          f"{stats(rows, own)['fa']} -> {stats(rows, sw)['fa']}, {d:+.1f} per 100 (95% CI {ci(bd)})")


if __name__ == "__main__":
    main(sys.argv[1:])
