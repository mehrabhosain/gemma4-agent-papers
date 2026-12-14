"""Rebuild the v0.9 write-up's Table 2 (Runs 1, 2 and 4) and Table 3 (pilot vs Runs 2 and 4) from recomputed numbers.json files.

  python paper_tables_v09.py --root . > tables_v09.md

Reads <root>/run1|run2|run4/numbers.json, <root>/pooled_run1_run2_run4/numbers.json and <root>/matched_shard/numbers.json
(all written by recompute_all.py and matched_shard.py in this folder). Section 4.3 (C5) and the claim-audit counts are unchanged
from v0.8 apart from Run 4's flags; paper_tables.py still prints them.
"""
import argparse, json
from pathlib import Path

ORDER = [("C0_idris_v24_31b", "C0 (28 calls, 80 turns)"), ("C2_calls40_31b", "C2 (40 calls, 120 turns)"),
         ("C3_evidence_calls40_31b", "C3 (C2 + reproduction rule)"), ("C4_small_results_31b", "C4 (C2 + compact results)")]
C0, C2, C3, C4 = (v for v, _ in ORDER)


def by(items, key="variant"):
    out = {}
    for it in items:
        v = it[key]; out[v[1] if isinstance(v, list) else v] = it
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--root", type=Path, default=Path(".")); a = ap.parse_args()
    J = lambda p: json.loads((a.root / p).read_text(encoding="utf-8"))
    runs = {r: J(f"{r}/numbers.json") for r in ("run1", "run2", "run4")}
    po, ms = J("pooled_run1_run2_run4/numbers.json"), J("matched_shard/numbers.json")
    res = {r: by(d["per_variant"]) for r, d in runs.items()}
    cap = {r: by(d["budget"]["per_variant"]) for r, d in runs.items()}
    mcn = {r: by(d["paired_mcnemar"]) for r, d in runs.items()}
    tc, proj = by(po["task_cluster_vs_c0"]), by(po["scorer_projection"]["variants"])
    L = ["## Table 2 (v0.9). Runs 1, 2 and 4, paired by task", "",
         "| Variant | Resolved /50, R1 / R2 / R4 | McNemar p vs C0, R1 / R2 / R4 | Tasks up / down, 3 runs (sign p) | At call cap, R1 / R2 / R4 | Projected scorer h, 3 runs (90 % interval) | Resamples > 10.5 h |",
         "|---|---:|---:|---:|---:|---:|---:|"]
    j = lambda f: " / ".join(f(r) for r in ("run1", "run2", "run4"))
    for v, name in ORDER:
        p = proj[v]
        if v == C0:
            m, t, h, pr = "n/a", "n/a", f"{p['projected_hours']:.2f} (anchor)", "n/a"
        else:
            m = j(lambda r: f"{mcn[r][v]['exact_two_sided_p']:.3f}")
            t = f"{tc[v]['tasks_up']} / {tc[v]['tasks_down']} ({tc[v]['exact_sign_p']:.2f})"
            h = f"{p['projected_hours']:.2f} ({p['ci90_hours'][0]:.2f}–{p['ci90_hours'][1]:.2f})"; pr = f"{100 * p['probability_over_10_5']:.0f} %"
        L.append(f"| {name} | {j(lambda r: str(res[r][v]['resolved']))} | {m} | {t} | {j(lambda r: str(cap[r][v]['at_call_cap']['count']))} | {h} | {pr} |")
    c23 = {r: [c for c in d["budget"]["paired_comparisons"] if c["left"] == C2 and c["right"] == C3][0] for r, d in runs.items()}
    mp = po["matched_pre_edit"]
    f3 = lambda c, n=True: f"{c['delta_right_minus_left']['mean']:+.2f} (" + (f"{c['n_pairs']}, " if n else "") + f"{c['exact_sign_p']:.2f})"
    k = lambda r: f"{mcn[r][C2]['variant_only']} / {mcn[r][C2]['baseline_only']}"
    e = lambda r: " / ".join(str(cap[r][v]["empty_patch"]["count"]) for v in (C2, C3, C4))
    ep = lambda r: f"{c23[r]['empty_patch']['right_only']} / {c23[r]['empty_patch']['left_only']} ({c23[r]['empty_patch']['exact_two_sided_p']:.2f})"
    pj = lambda r: f"{by(runs[r]['scorer_projection']['variants'])[C4]['projected_hours']:.2f}"
    com = mp["runs_124_on_common_ids"]
    L += ["", "## Table 3 (v0.9). What Run 1 suggested and what Runs 2 and 4 showed", "",
          "| Pilot effect | Run 1 (pilot) | Run 2 | Run 4 |", "|---|---:|---:|---:|",
          f"| C2 gain over C0 (only C2 / only C0) | {k('run1')} | {k('run2')} | {k('run4')} |",
          f"| Empty patches, C2 / C3 / C4 | {e('run1')} | {e('run2')} | {e('run4')} |",
          f"| C3 vs C2 empty patches (only C3 / only C2, p) | {ep('run1')} | {ep('run2')} | {ep('run4')} |",
          f"| C3 minus C2, calls before first edit, same {ms['n_matched_tasks']} tasks (pairs, sign p) | {f3(ms['runs']['run1']['calls_before_first_edit'])} | "
          f"{f3(ms['runs']['run2']['calls_before_first_edit'])} | {f3(mp['run4_calls_before_first_edit_same20'])} |",
          f"| Same, {len(mp['common_edit_ids_runs124'])} tasks edited by both arms in all three runs (sign p) | {f3(com['run1'], False)} | {f3(com['run2'], False)} | {f3(com['run4'], False)} |",
          f"| Same, all 50 tasks (pairs, sign p) | n/a | {f3(c23['run2']['calls_before_first_edit'])} | {f3(c23['run4']['calls_before_first_edit'])} |",
          f"| C4 projected scorer hours | {pj('run1')} | {pj('run2')} | {pj('run4')} |"]
    print("\n".join(L))


if __name__ == "__main__":
    main()
