"""SELF_CRITIQUE D2: the three-sample majority vote against the gates, at matched false-accept rates, and combined.

  python d2_majority.py runs > runs/d2_majority.md        (re-point with runs2)

Majority / unanimous come from agreement_<tag>.md (agreement_baseline.py: behaviour vectors of the three repaired
samples on doctest inputs); every policy here is scored on the repaired code and its hidden label (hid). If
agreement_first_<tag>.md exists (agreement_baseline.py --first-attempt), a second section compares the first-attempt
vote with G1 on code0 / hid0.
"""
import json, os, sys
from analyze import NA, load, resamples, stats, ci, fmt

POL = {
    "G2 evidence + repair": lambda r: (r["ev"], r["hid"]),
    "G3 repair + reviewer": lambda r: (r["ev"] and NA(r["review"]), r["hid"]),
    "Majority (2 of 3 agree)": lambda r: (r["maj"], r["hid"]),
    "Unanimous (3 of 3)": lambda r: (r["una"], r["hid"]),
    "G2 AND majority": lambda r: (r["ev"] and r["maj"], r["hid"]),
    "G3 AND majority": lambda r: (r["ev"] and NA(r["review"]) and r["maj"], r["hid"]),
    "G3 AND unanimous": lambda r: (r["ev"] and NA(r["review"]) and r["una"], r["hid"]),
    "G3 OR majority": lambda r: ((r["ev"] and NA(r["review"])) or r["maj"], r["hid"]),
}
POL1 = {  # first-attempt family: scored on code0 / hid0 (agreement_baseline.py --first-attempt)
    "G1 author evidence": lambda r: (r["ev0"], r["hid0"]),
    "G1+R evidence + reviewer": lambda r: (r["ev0"] and NA(r["review0"]), r["hid0"]),
    "Majority, first attempt (2 of 3)": lambda r: (r["maj1"], r["hid0"]),
    "Unanimous, first attempt (3 of 3)": lambda r: (r["una1"], r["hid0"]),
    "G1 AND majority (first attempt)": lambda r: (r["ev0"] and r["maj1"], r["hid0"]),
}
PAIRS1 = [("Majority, first attempt (2 of 3)", "G1 author evidence"),
          ("Unanimous, first attempt (3 of 3)", "G1 author evidence"),
          ("G1 AND majority (first attempt)", "G1 author evidence")]
PAIRS = [("Majority (2 of 3 agree)", "G2 evidence + repair"), ("Majority (2 of 3 agree)", "G3 repair + reviewer"),
         ("G3 AND majority", "G3 repair + reviewer"), ("G3 AND majority", "Majority (2 of 3 agree)"),
         ("G2 AND majority", "Majority (2 of 3 agree)"), ("Unanimous (3 of 3)", "G3 repair + reviewer")]


def attach(runs, tag, recs, prefix="agreement", keys=("maj", "una")):
    p = os.path.join(runs, f"{prefix}_{tag}.md")
    if not os.path.exists(p) or os.path.getsize(p) == 0:
        return False
    rep = next(iter(json.load(open(p, encoding="utf-8")).values()))
    by = {(t["task_id"], s): (m, u) for t in rep["tasks"] for s, m, u in zip(t["seeds"], t["majority"], t["unanimous"])}
    for r in recs:
        r[keys[0]], r[keys[1]] = map(bool, by[(r["task_id"], r["seed"])])
    return True


def section(title, recs, boots, pols, pairs):
    print(f"\n## {title}\n")
    print("| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision |\n|---|---|---|---|---|")
    S = {}
    for name, pol in pols.items():
        s = S[name] = stats(recs, pol)
        bs = [stats(b, pol) for b in boots]
        print(f"| {name} | {100 * s['acc'] / s['n']:.1f} | {s['yld']:.1f} ({ci([b['yld'] for b in bs])}) | "
              f"{s['far']:.1f} ({ci([b['far'] for b in bs])}) | {fmt(s['prec'], 3)} |")
    print("\nPaired differences (same resampled tasks), per 100 proposals:\n")
    print("| A minus B | d yield (95% CI) | d false accepts (95% CI) |\n|---|---|---|")
    for A, B in pairs:
        dy = S[A]["yld"] - S[B]["yld"]
        df = S[A]["far"] - S[B]["far"]
        by = [stats(b, pols[A])["yld"] - stats(b, pols[B])["yld"] for b in boots]
        bf = [stats(b, pols[A])["far"] - stats(b, pols[B])["far"] for b in boots]
        print(f"| {A} - {B} | {dy:+.1f} ({ci(by)}) | {df:+.1f} ({ci(bf)}) |")
    return S


def main(runs):
    for tag in ("gemma-4-e4b-it", "gemma-4-e2b-it"):
        meta, recs = load(os.path.join(runs, tag))
        attach(runs, tag, recs)
        boots = list(resamples(recs))
        print(f"\n## {meta['model']}: majority vote vs gates ({len(recs)} proposals, repaired code)\n")
        print("| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision |\n|---|---|---|---|---|")
        S = {}
        for name, pol in POL.items():
            s = S[name] = stats(recs, pol)
            bs = [stats(b, pol) for b in boots]
            print(f"| {name} | {100 * s['acc'] / s['n']:.1f} | {s['yld']:.1f} ({ci([b['yld'] for b in bs])}) | "
                  f"{s['far']:.1f} ({ci([b['far'] for b in bs])}) | {fmt(s['prec'], 3)} |")
        print("\nPaired differences (same resampled tasks), per 100 proposals:\n")
        print("| A minus B | d yield (95% CI) | d false accepts (95% CI) |\n|---|---|---|")
        for A, B in PAIRS:
            dy = S[A]["yld"] - S[B]["yld"]
            df = S[A]["far"] - S[B]["far"]
            by = [stats(b, POL[A])["yld"] - stats(b, POL[B])["yld"] for b in boots]
            bf = [stats(b, POL[A])["far"] - stats(b, POL[B])["far"] for b in boots]
            print(f"| {A} - {B} | {dy:+.1f} ({ci(by)}) | {df:+.1f} ({ci(bf)}) |")
        print("\nMatched false-accept rate: for each policy, the highest-yield policy of the other family "
              "whose false-accept rate is at most as high:\n")
        gates = ["G2 evidence + repair", "G3 repair + reviewer"]
        votes = ["Majority (2 of 3 agree)", "Unanimous (3 of 3)"]
        for fam, other in ((gates, votes), (votes, gates)):
            for p in fam:
                ok = [q for q in other if S[q]["far"] <= S[p]["far"] + 1e-9]
                best = max(ok, key=lambda q: S[q]["yld"]) if ok else None
                print(f"- {p} (false accepts {S[p]['far']:.1f}, yield {S[p]['yld']:.1f}): " +
                      (f"{best} has false accepts {S[best]['far']:.1f}, yield {S[best]['yld']:.1f}" if best else
                       "no policy of the other family reaches this false-accept rate"))
        if attach(runs, tag, recs, "agreement_first", ("maj1", "una1")):
            section(f"{meta['model']}: first-attempt majority vote vs G1 ({len(recs)} proposals, first-attempt code; "
                    "agreement inputs from docstrings and first-attempt tests only)", recs, boots, POL1, PAIRS1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "runs")
