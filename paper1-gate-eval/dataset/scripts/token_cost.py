"""Generated-token cost per accepted correct proposal (WRITEUP "Cost" paragraph), from the saved run JSONL only.

Counts generated OUTPUT tokens (`n_new` of every author attempt, plus `review_n_new` where the policy uses the
reviewer), summed over all proposals of a model, divided by that policy's accepted-correct count. Input/context
tokens, runtime and per-survivor costs are not included.

  python token_cost.py runs2/gemma-4-e4b-it runs2/gemma-4-e2b-it
"""
import json, sys
from analyze import load, POLICIES


def cost(recs):
    first = sum(r["attempts"][0]["n_new"] for r in recs)
    allg = sum(a["n_new"] for r in recs for a in r["attempts"])
    rev = sum(r.get("review_n_new") or 0 for r in recs)
    out = {}
    for name, tokens in (("G1 author evidence", first), ("G2 evidence + repair", allg), ("G3 repair + reviewer", allg + rev)):
        ok = sum(1 for r in recs if all(POLICIES[name](r)))
        out[name] = dict(tokens=tokens, accepted_correct=ok, per_accepted_correct=round(tokens / ok))
    return out


def main(dirs):
    res = {}
    for d in dirs:
        meta, recs = load(d)
        res[meta["model"]] = cost(recs)
        print(f"## {meta['model']}")
        for k, v in res[meta["model"]].items():
            print(f"- {k}: {v['tokens']} generated tokens / {v['accepted_correct']} accepted-correct = {v['per_accepted_correct']} per accepted correct proposal")
    return res


if __name__ == "__main__":
    main(sys.argv[1:])
