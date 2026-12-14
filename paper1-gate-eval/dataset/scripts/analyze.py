"""Summarise gate_eval.py runs (schema 3 or 4; truncation diagnostics need 4) with task-level bootstrap CIs.

Every policy is scored on the code it would actually submit: first-attempt policies (G0, D, G1, G1+R) submit code0
and are labelled by hid0; repair policies (G2, G3, G3s) submit the repaired code and are labelled by hid. Primary
outcomes are per 100 proposals (one denominator for all policies):
  yield        = accepted and correct (hidden oracle);   false accepts = accepted and wrong
  precision    = yield / accepted (NA if nothing accepted);  recall is pool-specific and only shown for reference
The bootstrap resamples tasks (seeds kept together): intervals are conditional on these three seeds. Paired
differences between policies use the same resampled tasks.

  python analyze.py runs/gemma-4-e4b-it runs/gemma-4-e2b-it > results.md
"""
import glob, json, math, os, random, sys
from collections import defaultdict

NA = lambda v: v is not False  # lenient: a reviewer/doctest abstention (None) does not block
POLICIES = {  # name -> (accept, correct)
    "no gate (first attempt)":       lambda r: (True, r["hid0"]),
    "G0 self-claim PASS":            lambda r: (r["claim0"] == "PASS", r["hid0"]),
    "D prompt doctests":             lambda r: (NA(r["doctest0"]), r["hid0"]),
    "G1 author evidence":            lambda r: (r["ev0"], r["hid0"]),
    "G1+R evidence + reviewer":      lambda r: (r["ev0"] and NA(r["review0"]), r["hid0"]),
    "no gate (after repair)":        lambda r: (True, r["hid"]),
    "G2 evidence + repair":          lambda r: (r["ev"], r["hid"]),
    "G3 repair + reviewer":          lambda r: (r["ev"] and NA(r["review"]), r["hid"]),
    "G3s repair + reviewer (strict)": lambda r: (r["ev"] and r["review"] is True, r["hid"]),
    "G3+D repair + reviewer + doctests": lambda r: (r["ev"] and NA(r["review"]) and NA(r["doctest"]), r["hid"]),
}
PAIRS = [("G1 author evidence", "G0 self-claim PASS"), ("G3 repair + reviewer", "G0 self-claim PASS"),
         ("G3 repair + reviewer", "G2 evidence + repair"), ("D prompt doctests", "G1 author evidence")]
REQUIRED = ["task_id", "seed", "claim0", "conf0", "ev0", "hid0", "ev", "hid", "review", "review0", "review_canon",
            "doctest0", "doctest", "rounds", "ev_canon", "ev0_canon", "taut0", "vac0", "ev_edits", "ev_only_edits"]


def load(d):
    meta = json.load(open(os.path.join(d, "meta.json"), encoding="utf-8"))
    files = sorted(glob.glob(os.path.join(d, "seed*.jsonl")))
    expect = {f"seed{x['seed']}.jsonl" for x in meta["runs"]}
    assert {os.path.basename(f) for f in files} == expect, f"seed files {files} do not match meta {expect}"
    recs = [json.loads(l) for f in files for l in open(f, encoding="utf-8")]
    assert meta.get("schema") in (3, 4), "old schema"
    for r in recs:
        missing = [k for k in REQUIRED if k not in r]
        assert not missing, f"{r.get('task_id')}: missing {missing}"
        for k in ("ev0", "hid0", "ev", "hid"):
            assert isinstance(r[k], bool), f"{k} not boolean"
    keys = {(r["task_id"], r["seed"]) for r in recs}
    assert len(keys) == len(recs) == meta["n"] * len(meta["runs"]), "duplicate or missing task/seed rows"
    return meta, recs


def stats(recs, pol):
    acc = [pol(r) for r in recs]
    n = len(acc)
    a = sum(1 for x, _ in acc if x)
    tp = sum(1 for x, y in acc if x and y)
    pos = sum(1 for _, y in acc if y)
    return dict(n=n, acc=a, tp=tp, fa=a - tp, yld=100 * tp / n, far=100 * (a - tp) / n,
                prec=tp / a if a else math.nan, rec=tp / pos if pos else math.nan)


def resamples(recs, B=2000, seed=0):
    by = defaultdict(list)
    for r in recs:
        by[r["task_id"]].append(r)
    tasks = list(by)
    rng = random.Random(seed)
    for _ in range(B):
        yield [r for t in (rng.choice(tasks) for _ in tasks) for r in by[t]]


def ci(vals, p=1):
    vals = sorted(v for v in vals if v == v)
    if not vals:
        return "NA"
    return f"{vals[int(.025 * len(vals))]:.{p}f} to {vals[int(.975 * len(vals)) - 1]:.{p}f}"


def fmt(v, p=1):
    return "NA" if v != v else f"{v:.{p}f}"


def auroc(pts):
    P = [c for c, y in pts if y]
    N = [c for c, y in pts if not y]
    if not P or not N:
        return math.nan
    return sum((p > n) + 0.5 * (p == n) for p in P for n in N) / (len(P) * len(N))


def rate(recs, key, val):
    xs = [r[key] for r in recs if r.get(key) is not None]
    return f"{sum(x == val for x in xs)}/{len(xs)}" if xs else "n/a"


D_SUBSET_PAIRS = [("D prompt doctests", "G1 author evidence"), ("D prompt doctests", "G3 repair + reviewer"),
                  ("D prompt doctests", "G2 evidence + repair")]


def policy_table(recs, boots, seeds, policies=POLICIES, pairs=PAIRS):
    """Print the per-100 table for every policy and the paired differences, on the given records."""
    print("| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision (95% CI) | "
          "per-seed false accepts /100 |")
    print("|---|---|---|---|---|---|")
    for name, pol in policies.items():
        s = stats(recs, pol)
        bs = [stats(b, pol) for b in boots]
        per_seed = " / ".join(fmt(stats([r for r in recs if r["seed"] == k], pol)["far"]) for k in seeds)
        undefined = sum(1 for b in bs if b["prec"] != b["prec"])
        pnote = f" [{undefined} resamples undefined]" if undefined else ""
        print(f"| {name} | {100 * s['acc'] / s['n']:.1f} | {s['yld']:.1f} ({ci([b['yld'] for b in bs])}) | "
              f"{s['far']:.1f} ({ci([b['far'] for b in bs])}) | {fmt(s['prec'], 3)} ({ci([b['prec'] for b in bs], 3)}){pnote} | "
              f"{per_seed} |")
    print("\nPaired differences (same resampled tasks), per 100 proposals:\n")
    print("| A minus B | d yield (95% CI) | d false accepts (95% CI) |")
    print("|---|---|---|")
    for A, Bn in pairs:
        pa, pb = policies[A], policies[Bn]
        dy = stats(recs, pa)["yld"] - stats(recs, pb)["yld"]
        df = stats(recs, pa)["far"] - stats(recs, pb)["far"]
        by = [stats(b, pa)["yld"] - stats(b, pb)["yld"] for b in boots]
        bf = [stats(b, pa)["far"] - stats(b, pb)["far"] for b in boots]
        print(f"| {A} - {Bn} | {dy:+.1f} ({ci(by)}) | {df:+.1f} ({ci(bf)}) |")


def doctest_subset(recs):
    """Proposals whose prompt has >>> examples (doctest0 is not None). Policy D accepts by default on the others."""
    return [r for r in recs if r["doctest0"] is not None]


def main(dirs):
    for d in dirs:
        meta, recs = load(d)
        seeds = sorted({r["seed"] for r in recs})
        boots = list(resamples(recs))
        print(f"\n## {meta['model']}  ({meta['n']} problems x {len(seeds)} seeds = {len(recs)} proposals)\n")
        policy_table(recs, boots, seeds)
        sub = doctest_subset(recs)
        tasks_sub = len({r["task_id"] for r in sub})
        print(f"\n### {meta['model']}: D (tasks with examples) -- all policies on the {len(sub)}/{len(recs)} proposals "
              f"({tasks_sub}/{meta['n']} tasks) whose prompt has >>> examples\n")
        print("Policy D accepts by default when the prompt has no examples (doctest0 = None), so its overall row above "
              "is not a doctest gate on the other proposals. Here every policy is scored on the same subset; the bootstrap "
              f"resamples the {tasks_sub} subset tasks (seeds kept together).\n")
        policy_table(sub, list(resamples(sub)), seeds, pairs=D_SUBSET_PAIRS)
        rounds = defaultdict(int)
        for r in recs:
            rounds[r["rounds"]] += 1
        conf = [(r["conf0"], r["hid0"]) for r in recs if r["conf0"] is not None]
        claimed = [r for r in recs if r["claim0"] is not None]
        rep = [r for r in recs if r["rounds"] > 0]
        tests_only = [r for r in rep if r["ev_only_edits"] > 0 and r["ev"]]
        print("\nDiagnostics")
        print(f"- hidden pass rate: first attempt {sum(r['hid0'] for r in recs) / len(recs):.3f}, "
              f"after repair {sum(r['hid'] for r in recs) / len(recs):.3f}")
        print(f"- claims parsed {len(claimed)}/{len(recs)}, PASS {sum(r['claim0'] == 'PASS' for r in claimed)}; "
              f"confidence AUROC vs oracle {fmt(auroc(conf), 3)} (n={len(conf)})")
        print(f"- proposals whose prompt has doctest examples: {sum(r.get('n_examples', 0) > 0 for r in recs)}/{len(recs)}")
        print(f"- author evidence rejects the REFERENCE solution: first attempt {rate(recs, 'ev0_canon', False)}, "
              f"after repair {rate(recs, 'ev_canon', False)}")
        print(f"- reviewer rejects the REFERENCE solution (false alarm): {rate(recs, 'review_canon', False)}; "
              f"reviewer abstained {sum(r['review'] is None for r in recs)}/{len(recs)} "
              f"(of which redefined the function: {sum(bool(r.get('review_note')) for r in recs)})")
        print(f"- self-comparison evidence (f(x)==f(x) only): first {rate(recs, 'taut0', True)}, after repair {rate(recs, 'taut', True)}; "
              f"vacuous asserts: first {rate(recs, 'vac0', True)}, after repair {rate(recs, 'vac', True)}")
        print(f"- repair: rounds used {dict(sorted(rounds.items()))}; tests edited in {sum(r['ev_edits'] > 0 for r in rep)}/{len(rep)} "
              f"repaired proposals, tests-only edits in {sum(r['ev_only_edits'] > 0 for r in rep)}/{len(rep)}")
        print(f"- accepted by G2 after a tests-only edit: {len(tests_only)}, of which wrong on the oracle: "
              f"{sum(not r['hid'] for r in tests_only)}")
        sus = [r for r in recs if r.get("suspicious")]
        print(f"- generated code using exit/file/process/network/introspection APIs: {len(sus)}/{len(recs)} "
              f"{sorted({m for r in sus for m in r['suspicious']})}")
        if meta["schema"] >= 4:
            first = [r["attempts"][0] for r in recs]
            reps = [x for r in recs for x in r["attempts"][1:]]
            for stage, xs in (("first attempt", first), ("repair attempts", reps), ("reviewer", None)):
                if xs is None:
                    xs = [dict(truncated=r["review_truncated"], hit_max=r["review_hit_max"], unclosed=r["review_unclosed"]) for r in recs]
                n = len(xs)
                t = sum(x["truncated"] for x in xs)
                print(f"- truncation, {stage}: {t}/{n} ({100 * t / n if n else 0:.1f} %); token cap hit {sum(bool(x['hit_max']) for x in xs)}, "
                      f"fence left open {sum(x['unclosed'] for x in xs)}")
            noclaim = [r for r in recs if r["claim0"] is None]
            print(f"- first attempts with no parsed claim: {len(noclaim)}, of which truncated {sum(r['attempts'][0]['truncated'] for r in noclaim)}")
        secs = sum(x["total_s"] for x in meta["runs"])
        print(f"- generated tokens {meta['runs'][-1].get('tokens_out_cum')}; wall time {secs / 60:.1f} min "
              f"(author+repair {sum(x['author_s'] for x in meta['runs']) / 60:.1f}, reviewer {sum(x['review_s'] for x in meta['runs']) / 60:.1f}); "
              f"data sha256 {meta['data'].get('sha256', '')[:16]}; runtime {meta.get('runtime')}")


if __name__ == "__main__":
    main(sys.argv[1:])
