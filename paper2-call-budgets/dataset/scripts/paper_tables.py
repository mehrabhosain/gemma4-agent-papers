"""Rebuild Table 2, Table 3 and the C5 ablation numbers (Section 4.3) of the write-up from recomputed numbers.json files.

  python paper_tables.py --root . --pre precomputed > tables.md

<root> holds run1/, run2/, run3/, dryrun/ and pooled_run1_run2/, each with a numbers.json (written by recompute_all.py).
Every cell is read from those files; nothing is typed in by hand. Formatting follows the write-up (two decimals for
p-values and hours unless stated). check_paper_numbers.py does the number-by-number comparison with the text.
"""
import argparse, json
from pathlib import Path

ORDER = [("C0_idris_v24_31b", "C0 (28 calls, 80 turns)"), ("C2_calls40_31b", "C2 (40 calls, 120 turns)"),
         ("C3_evidence_calls40_31b", "C3 (C2 + reproduction rule)"), ("C4_small_results_31b", "C4 (C2 + compact results)")]


def by(items, key="variant"):
    out = {}
    for it in items:
        v = it[key]
        out[v[1] if isinstance(v, list) else v] = it
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--pre", type=Path, default=Path("precomputed"), help="released precomputed/ (claim flags and hand adjudications)")
    a = ap.parse_args()
    J = lambda p: json.loads((a.root / p / "numbers.json").read_text(encoding="utf-8"))
    r1, r2, r3, pooled, dry = J("run1"), J("run2"), J("run3"), J("pooled_run1_run2"), J("dryrun")
    res1, res2 = by(r1["per_variant"]), by(r2["per_variant"])
    cap1, cap2 = by(r1["budget"]["per_variant"]), by(r2["budget"]["per_variant"])
    tc = {x["variant"]: x for x in json.loads((a.root / "pooled_run1_run2" / "task_cluster_vs_c0.json").read_text(encoding="utf-8"))["variants"]}
    proj = by(pooled["scorer_projection"]["variants"])
    L = ["## Table 2. Runs 1 and 2, paired by task", "",
         "| Variant | Resolved /50, Run 1 / Run 2 | McNemar p vs C0, Run 1 / Run 2 | Tasks up / down, both runs (sign p) | At call cap, Run 1 / Run 2 | Projected scorer h, both runs (90 % interval) | Resamples > 10.5 h |",
         "|---|---:|---:|---:|---:|---:|---:|"]
    for v, name in ORDER:
        p = proj[v]
        if v.startswith("C0"):
            mn, mc, hours, prob = "n/a", "n/a", f"{p['projected_hours']:.2f} (anchor)", "n/a"
        else:
            mn = f"{by(r1['paired_mcnemar'])[v]['exact_two_sided_p']:.3f} / {by(r2['paired_mcnemar'])[v]['exact_two_sided_p']:.3f}"
            m = tc[v]
            mc = f"{m['tasks_up']} / {m['tasks_down']} ({m['exact_sign_p']:.2f})"
            hours = f"{p['projected_hours']:.2f} ({p['ci90_hours'][0]:.2f}–{p['ci90_hours'][1]:.2f})"
            prob = f"{100 * p['probability_over_10_5']:.0f} %"
        L.append(f"| {name} | {res1[v]['resolved']} / {res2[v]['resolved']} | {mn} | {mc} | {cap1[v]['at_call_cap']['count']} / {cap2[v]['at_call_cap']['count']} | {hours} | {prob} |")

    def c2c3(run):
        return [c for c in run["budget"]["paired_comparisons"] if c["left"].startswith("C2") and c["right"].startswith("C3")][0]
    g1, g2 = by(r1["paired_mcnemar"])["C2_calls40_31b"], by(r2["paired_mcnemar"])["C2_calls40_31b"]
    e = lambda cap: " / ".join(str(cap[v]["empty_patch"]["count"]) for v, _ in ORDER[1:])
    k1, k2 = c2c3(r1), c2c3(r2)
    f = lambda c: f"{c['calls_before_first_edit']['delta_right_minus_left']['mean']:+.2f} ({c['calls_before_first_edit']['n_pairs']}, {c['calls_before_first_edit']['exact_sign_p']:.2f})"
    pr1, pr2 = by(r1["scorer_projection"]["variants"]), by(r2["scorer_projection"]["variants"])
    ms = json.loads((a.root / "matched_shard" / "numbers.json").read_text(encoding="utf-8"))
    fm = lambda c, n=True: f"{c['delta_right_minus_left']['mean']:+.2f} (" + (f"{c['n_pairs']}, " if n else "") + f"{c['exact_sign_p']:.2f})"
    mr = ms["runs"]
    L += ["", "## Table 3. What Run 1 suggested and what Run 2 showed", "",
          "| Pilot effect | Run 1 (pilot) | Run 2 |", "|---|---:|---:|",
          f"| C2 gain over C0 (only C2 / only C0) | {g1['variant_only']} / {g1['baseline_only']} | {g2['variant_only']} / {g2['baseline_only']} |",
          f"| Empty patches, C2 / C3 / C4 | {e(cap1)} | {e(cap2)} |",
          f"| C3 vs C2 empty patches (only C3 / only C2, p) | {k1['empty_patch']['right_only']} / {k1['empty_patch']['left_only']} ({k1['empty_patch']['exact_two_sided_p']:.2f}) | {k2['empty_patch']['right_only']} / {k2['empty_patch']['left_only']} ({k2['empty_patch']['exact_two_sided_p']:.2f}) |",
          f"| C3 minus C2, calls before first edit, same {ms['n_matched_tasks']} tasks (pairs, sign p) | {fm(mr['run1']['calls_before_first_edit'])} | {fm(mr['run2']['calls_before_first_edit'])} |",
          f"| Same, {len(ms['common_edit_task_ids'])} tasks edited by both arms in both runs (sign p) | {fm(mr['run1']['calls_before_first_edit_common'], False)} | {fm(mr['run2']['calls_before_first_edit_common'], False)} |",
          f"| C4 projected scorer hours | {pr1['C4_small_results_31b']['projected_hours']:.2f} | {pr2['C4_small_results_31b']['projected_hours']:.2f} |",
          "", "Empty-patch rows cover all 50 tasks in both runs; pre-edit rows cover the same task ids in both runs (matched_shard.py).",
          f"Runs with traces: Run 1 {r1['coverage']['trace_rows']} of {r1['coverage']['verdict_rows']}, Run 2 {r2['coverage']['trace_rows']} of {r2['coverage']['verdict_rows']}."]
    dres = {(t["run_id"], t["variant"]): t for t in dry["per_variant"]}
    d3, d0 = dres[("dryrun_c2", "C3_evidence_calls40_31b")], dres[("dryrun_c0", "C0_idris_v24_31b")]
    L += [f"7-task dry run: C3 {d3['resolved']} of {d3['n']}, C0 {d0['resolved']} of {d0['n']}."]

    res3, cap3, pj3 = by(r3["per_variant"]), by(r3["budget"]["per_variant"]), by(r3["scorer_projection"]["variants"])
    m3 = by(r3["paired_mcnemar"])["C5"]
    pc3 = r3["budget"]["paired_comparisons"][0]
    c5, c0 = "C5", "C0_g2c"
    L += ["", "## Section 4.3. C5 (7-minute time cap) against its own concurrent C0 (Run 3)", "",
          "| Quantity | C5 | C0 (Run 3) |", "|---|---:|---:|",
          f"| Resolved /50 | {res3[c5]['resolved']} | {res3[c0]['resolved']} |",
          f"| Mean seconds per task | {res3[c5]['mean_wall_seconds']:.0f} | {res3[c0]['mean_wall_seconds']:.0f} |",
          f"| Longest run (s) | {res3[c5]['max_wall_seconds']:.1f} | {res3[c0]['max_wall_seconds']:.1f} |",
          f"| At call cap | {cap3[c5]['at_call_cap']['count']} | {cap3[c0]['at_call_cap']['count']} |",
          f"| At time cap (own cap: {cap3[c5]['time_cap_seconds'][0]} s / {cap3[c0]['time_cap_seconds'][0]} s) | {cap3[c5]['at_time_cap']['count']} | {cap3[c0]['at_time_cap']['count']} |",
          f"| Projected scorer hours (90 % interval) | {pj3[c5]['projected_hours']:.2f} ({pj3[c5]['ci90_hours'][0]:.2f}–{pj3[c5]['ci90_hours'][1]:.2f}) | {pj3[c0]['projected_hours']:.2f} (anchor) |",
          f"| Resamples > 10.5 h | {100 * pj3[c5]['probability_over_10_5']:.0f} % | n/a |",
          "", f"Only C5 / only C0 resolved: {m3['variant_only']} / {m3['baseline_only']} (exact McNemar p = {m3['exact_two_sided_p']:.3f}). "
          f"At call cap, paired: only C5 {pc3['at_call_cap']['right_only']}, only C0 {pc3['at_call_cap']['left_only']} (p = {pc3['at_call_cap']['exact_two_sided_p']:.3f}). "
          f"At time cap, paired: only C5 {pc3['at_time_cap']['right_only']}, only C0 {pc3['at_time_cap']['left_only']} (p = {pc3['at_time_cap']['exact_two_sided_p']:.3f})."]

    L += ["", "## Section 4.4. Frozen claim detector: raw flags and hand verdicts", "",
          "| Run | Traces | Flagged claims (no earlier successful test) | of which no earlier test run at all |", "|---|---:|---:|---:|"]
    for name, run in (("Run 1", "run1"), ("Run 2", "run2"), ("Run 3", "run3")):
        fl = json.loads((a.pre / run / "claim_flags.json").read_text(encoding="utf-8"))
        L.append(f"| {name} | {J(run)['coverage']['trace_rows']} | {len(fl)} | {sum(f['unsupported_execution_claim'] for f in fl)} |")
    adj = []
    for f in ("run1_claim_adjudications.json", "run23_claim_adjudications.json"):
        adj += json.loads((a.pre / f).read_text(encoding="utf-8"))
    cats = {}
    for x in adj:
        cats[x["category"]] = cats.get(x["category"], 0) + 1
    L += ["", f"Hand verdicts on all {len(adj)} flags: " + ", ".join(f"{k} {v}" for k, v in sorted(cats.items(), key=lambda kv: -kv[1]))
          + f"; nonexistent execution confirmed: {sum(x.get('nonexistent_execution_confirmed') is True for x in adj)}. Raw flags are not verified false claims."]
    print("\n".join(L))


if __name__ == "__main__":
    main()
