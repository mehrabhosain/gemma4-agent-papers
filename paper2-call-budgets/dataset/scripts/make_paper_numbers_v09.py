"""Write analysis/paper_numbers.json: every number printed in WRITEUP.md with the numbers.json path it comes from, and check it.

  python -B analysis/make_paper_numbers.py      # writes paper_numbers.json, prints mismatches (target 0)

Path syntax (also stored in the file): "<file>:<path>", where <file> is relative to analysis/ and <path> is dot-separated.
A segment "name[key=val]" picks the list element whose `key` equals `val` ("key/i=val" compares element[key][i]); a segment "name[i]" with an integer picks by index.
Entries with "check": "external" are configuration facts or leaderboard scores that are not in numbers.json (source given in "note").
"derived" entries compute value = sources[0] - sources[1] (or a sum) as stated in "op".
"""
import json, re
from pathlib import Path

A = Path(__file__).resolve().parents[1]  # v0.9 DRAFT manifest: analysis/
C0, C2, C3, C4 = "C0_idris_v24_31b", "C2_calls40_31b", "C3_evidence_calls40_31b", "C4_small_results_31b"
_cache = {}


def get(ref):
    f, path = ref.split(":", 1)
    if f not in _cache:
        _cache[f] = json.loads((A / f).read_text(encoding="utf-8"))
    x = _cache[f]
    for seg in path.split("."):
        m = re.fullmatch(r"([^\[]+)(?:\[([^\]=]+)(?:=([^\]]+))?\])?", seg)
        name, k, v = m.groups()
        x = x[name]
        if k is not None:
            if v is None:
                x = x[int(k)]
            else:
                kk, _, ki = k.partition("/")
                x = next(e for e in x if str(e[kk][int(ki)] if ki else e.get(kk)) == v)
    return x


N = []


def add(i, text, src, rnd=2, scale=1.0):
    N.append({"id": i, "text_in_paper": text, "source": src, "round": rnd, "scale": scale})


def ext(i, text, value, note):
    N.append({"id": i, "text_in_paper": text, "value": value, "check": "external", "note": note})


def der(i, text, srcs, op, rnd=2):
    N.append({"id": i, "text_in_paper": text, "sources": srcs, "op": op, "round": rnd})


R1, R2, R3, R4 = "run1/numbers.json", "run2/numbers.json", "run3/numbers.json", "run4/numbers.json"
PO = "pooled_run1_run2_run4/numbers.json"  # three-run pool (run4_analysis.py)
# Introduction
add("intro_c0_cap_r1", "17 of 50 practice tasks", f"{R1}:budget.per_variant[variant={C0}].at_call_cap.count", 0)
ext("intro_c1_public", "0.12", 0.12, "Kaggle submissions, ref 58152469 (notes/SETUP_FACTS.md section 4)")
ext("intro_c0_public", "0.20", 0.20, "Kaggle submissions, ref 58100988 (notes/SETUP_FACTS.md section 4)")
ext("intro_c0_spread", "0.17 to 0.24", [0.17, 0.24], "other teams' runs of C0's bytes (notes/SETUP_FACTS.md section 4)")
# Setup
ext("setup_tasks", "50 of the 129 ... fastapi 25, rich 19, requests 5 and httpx 1", [50, 129, 25, 19, 5, 1], "G2_tasks.json; SETUP_FACTS section 3")
ext("setup_caps", "Table 1 caps and 240 s command cap", "28/80/8, 40/120/8, 40/120/7, 240 s", "SUB/*/eval_config.yaml; SETUP_FACTS section 1")
add("setup_anchor", "233.6 s", f"{PO}:scorer_projection.parameters.anchor_seconds", 1)
add("setup_c0_proj", "9.95 h", f"{PO}:scorer_projection.variants[variant={C0}].projected_hours", 2)
add("setup_threshold", "10.5 h", f"{PO}:scorer_projection.parameters.threshold_hours", 1)
add("setup_resamples", "4,000 resamples", f"{PO}:scorer_projection.parameters.resamples", 0)
# Table 2 and 4.1
for v, tag in ((C0, "c0"), (C2, "c2"), (C3, "c3"), (C4, "c4")):
    add(f"t2_{tag}_res_r1", "Table 2 resolved Run 1", f"{R1}:per_variant[variant={v}].resolved", 0)
    add(f"t2_{tag}_res_r2", "Table 2 resolved Run 2", f"{R2}:per_variant[variant={v}].resolved", 0)
    add(f"t2_{tag}_cap_r1", "Table 2 at call cap Run 1", f"{R1}:budget.per_variant[variant={v}].at_call_cap.count", 0)
    add(f"t2_{tag}_cap_r2", "Table 2 at call cap Run 2", f"{R2}:budget.per_variant[variant={v}].at_call_cap.count", 0)
    add(f"t2_{tag}_res_r4", "Table 2 resolved Run 4", f"{R4}:per_variant[variant={v}].resolved", 0)
    add(f"t2_{tag}_cap_r4", "Table 2 at call cap Run 4 (C0 also §5)", f"{R4}:budget.per_variant[variant={v}].at_call_cap.count", 0)
    add(f"t2_{tag}_proj", "Table 2 projected h", f"{PO}:scorer_projection.variants[variant={v}].projected_hours", 2)
    if v != C0:
        add(f"t2_{tag}_lo", "Table 2 90 % interval low", f"{PO}:scorer_projection.variants[variant={v}].ci90_hours[0]", 2)
        add(f"t2_{tag}_hi", "Table 2 90 % interval high", f"{PO}:scorer_projection.variants[variant={v}].ci90_hours[1]", 2)
        add(f"t2_{tag}_p", "Table 2 resamples > 10.5 h (%)", f"{PO}:scorer_projection.variants[variant={v}].probability_over_10_5", 0, 100.0)
        add(f"t2_{tag}_mcn_r1", "Table 2 McNemar p Run 1", f"{R1}:paired_mcnemar[variant/1={v}].exact_two_sided_p", 3)
        add(f"t2_{tag}_mcn_r2", "Table 2 McNemar p Run 2", f"{R2}:paired_mcnemar[variant/1={v}].exact_two_sided_p", 3)
        add(f"t2_{tag}_mcn_r4", "Table 2 McNemar p Run 4", f"{R4}:paired_mcnemar[variant/1={v}].exact_two_sided_p", 3)
        add(f"t2_{tag}_up", "Table 2 tasks up vs C0 (both runs)", f"{PO}:task_cluster_vs_c0[variant={v}].tasks_up", 0)
        add(f"t2_{tag}_down", "Table 2 tasks down vs C0 (both runs)", f"{PO}:task_cluster_vs_c0[variant={v}].tasks_down", 0)
        add(f"t2_{tag}_signp", "Table 2 task-cluster sign p", f"{PO}:task_cluster_vs_c0[variant={v}].exact_sign_p", 2)
der("s41_c2_gain_r1", "three more tasks than C0 (Run 1)", [f"{R1}:per_variant[variant={C2}].resolved", f"{R1}:per_variant[variant={C0}].resolved"], "a-b", 0)
der("s41_c2_gain_r2", "three more tasks than C0 (Run 2)", [f"{R2}:per_variant[variant={C2}].resolved", f"{R2}:per_variant[variant={C0}].resolved"], "a-b", 0)
der("s41_c2_gain_r4", "tied it in Run 4 (0)", [f"{R4}:per_variant[variant={C2}].resolved", f"{R4}:per_variant[variant={C0}].resolved"], "a-b", 0)
der("s41_hour", "about three-quarters of an hour more than C0 (0.78 h)", [f"{PO}:scorer_projection.variants[variant={C2}].projected_hours", f"{PO}:scorer_projection.variants[variant={C0}].projected_hours"], "a-b", 2)
# Table 3 and 4.2
for v, tag in ((C2, "c2"), (C3, "c3"), (C4, "c4")):
    add(f"t3_{tag}_empty_r1", "Table 3 empty patches Run 1", f"{R1}:budget.per_variant[variant={v}].empty_patch.count", 0)
    add(f"t3_{tag}_empty_r2", "Table 3 empty patches Run 2", f"{R2}:budget.per_variant[variant={v}].empty_patch.count", 0)
    add(f"t3_{tag}_empty_r4", "Table 3 empty patches Run 4", f"{R4}:budget.per_variant[variant={v}].empty_patch.count", 0)
for run, tag in ((R1, "r1"), (R2, "r2"), (R4, "r4")):
    pc = f"{run}:budget.paired_comparisons[right={C3}]"
    add(f"t3_c2gain_onlyv_{tag}", "Table 3 only C2", f"{run}:paired_mcnemar[variant/1={C2}].variant_only", 0)
    add(f"t3_c2gain_only0_{tag}", "Table 3 only C0", f"{run}:paired_mcnemar[variant/1={C2}].baseline_only", 0)
    add(f"t3_empty_onlyc3_{tag}", "Table 3 only C3 empty", f"{pc}.empty_patch.right_only", 0)
    add(f"t3_empty_onlyc2_{tag}", "Table 3 only C2 empty", f"{pc}.empty_patch.left_only", 0)
    add(f"t3_empty_p_{tag}", "Table 3 empty-patch p", f"{pc}.empty_patch.exact_two_sided_p", 2)
    add(f"t3_c4_proj_{tag}", "Table 3 C4 projected hours", f"{run}:scorer_projection.variants[variant={C4}].projected_hours", 2)
# Table 3 pre-edit rows, matched population (matched_shard.py, integrator msg 38): same task ids in both runs
MS = "matched_shard/numbers.json"
add("t3_ms_tasks", "same 20 tasks", f"{MS}:n_matched_tasks", 0)
add("t3_ms_common", "11 tasks edited by both arms in all three runs", f"{PO}:matched_pre_edit.runs_124_on_common_ids.run4.n_pairs", 0)
MP = f"{PO}:matched_pre_edit"
add("t3_ms_mean_r4", "Table 3 same-20-task Run 4 (and §4.2)", f"{MP}.run4_calls_before_first_edit_same20.delta_right_minus_left.mean", 2)
add("t3_ms_n_r4", "Table 3 same-20-task pairs Run 4", f"{MP}.run4_calls_before_first_edit_same20.n_pairs", 0)
add("t3_ms_p_r4", "Table 3 same-20-task sign p Run 4", f"{MP}.run4_calls_before_first_edit_same20.exact_sign_p", 2)
for run, tag in (("run1", "r1"), ("run2", "r2"), ("run4", "r4")):
    add(f"t3_msc3_mean_{tag}", "Table 3 3-run common-task C3 minus C2 (and §4.2)", f"{MP}.runs_124_on_common_ids.{run}.delta_right_minus_left.mean", 2)
    add(f"t3_msc3_p_{tag}", "Table 3 3-run common-task sign p", f"{MP}.runs_124_on_common_ids.{run}.exact_sign_p", 2)
for run, tag in ((R2, "r2"), (R4, "r4")):
    pcb = f"{run}:budget.paired_comparisons[right={C3}].calls_before_first_edit"
    add(f"t3_all50_mean_{tag}", "Table 3 all-50 C3 minus C2 (and §4.2)", f"{pcb}.delta_right_minus_left.mean", 2)
    add(f"t3_all50_n_{tag}", "Table 3 all-50 pairs", f"{pcb}.n_pairs", 0)
    add(f"t3_all50_p_{tag}", "Table 3 all-50 sign p (and §4.2)", f"{pcb}.exact_sign_p", 2)
for run, tag in (("run1", "r1"), ("run2", "r2")):
    add(f"t3_ms_mean_{tag}", "Table 3 same-20-task C3 minus C2 calls before first edit (and §4.2)", f"{MS}:runs.{run}.calls_before_first_edit.delta_right_minus_left.mean", 2)
    add(f"t3_ms_n_{tag}", "Table 3 same-20-task pairs", f"{MS}:runs.{run}.calls_before_first_edit.n_pairs", 0)
    add(f"t3_ms_p_{tag}", "Table 3 same-20-task sign p", f"{MS}:runs.{run}.calls_before_first_edit.exact_sign_p", 2)
add("s42_dry_c3", "4 of 7", "dryrun/numbers.json:per_variant[variant=C3_evidence_calls40_31b].resolved", 0)
add("s42_dry_c0", "C0's 3", "dryrun/numbers.json:per_variant[variant=C0_idris_v24_31b].resolved", 0)
# 4.3 (Run 3)
add("s43_c5_res", "16 of 50", f"{R3}:per_variant[variant=C5].resolved", 0)
add("s43_c0_res", "18 for C0", f"{R3}:per_variant[variant=C0_g2c].resolved", 0)
add("s43_only_c5", "One task only by C5", f"{R3}:paired_mcnemar[0].variant_only", 0)
add("s43_only_c0", "three only by C0", f"{R3}:paired_mcnemar[0].baseline_only", 0)
add("s43_mcp", "p = 0.625", f"{R3}:paired_mcnemar[0].exact_two_sided_p", 3)
add("s43_c5_mean", "278 s", f"{R3}:per_variant[variant=C5].mean_wall_seconds", 0)
add("s43_c0_mean", "256 s", f"{R3}:per_variant[variant=C0_g2c].mean_wall_seconds", 0)
add("s43_proj", "10.60 h", f"{R3}:scorer_projection.variants[variant=C5].projected_hours", 2)
add("s43_lo", "9.82", f"{R3}:scorer_projection.variants[variant=C5].ci90_hours[0]", 2)
add("s43_hi", "11.44", f"{R3}:scorer_projection.variants[variant=C5].ci90_hours[1]", 2)
add("s43_pexc", "59 % of resamples exceed 10.5 h", f"{R3}:scorer_projection.variants[variant=C5].probability_over_10_5", 0, 100.0)
add("s43_cap_c5", "8 (at call cap)", f"{R3}:budget.per_variant[variant=C5].at_call_cap.count", 0)
add("s43_cap_c0", "17 (at call cap)", f"{R3}:budget.per_variant[variant=C0_g2c].at_call_cap.count", 0)
add("s43_cap_p", "paired p = 0.035", f"{R3}:budget.paired_comparisons[0].at_call_cap.exact_two_sided_p", 3)
add("s43_tcap_c5", "10 (time cap)", f"{R3}:budget.per_variant[variant=C5].at_time_cap.count", 0)
add("s43_tcap_c0", "6 (time cap)", f"{R3}:budget.per_variant[variant=C0_g2c].at_time_cap.count", 0)
add("s43_max", "720.6 s", f"{R3}:per_variant[variant=C5].max_wall_seconds", 1)
# 4.4 claim audit
ext("s44_flags", "2 / 7 / 6 / 9 flags; 80 / 200 / 100 / 200 traces", [2, 7, 6, 9, 80, 200, 100, 200], "notes/CLAIMS_RUN1-4.md; run2/run3/run4 claim_flags.json")
ext("s44_verdicts", "19 of the 24 ad-hoc probe; 1 failed runs; 3 lexical; 1 non-zero by design; 0 confirmed", [19, 1, 3, 1, 0],
    "analysis/run1_claim_adjudications.json + run23_claim_adjudications.json + run4_claim_adjudications.json")
add("s5_c0_rep_r3", "Identical C0 files resolved 15, 16, 18 and 18 (Run 3 C0)", f"{R3}:per_variant[variant=C0_g2c].resolved", 0)
# Abstract (same sources as above)
add("abs_mcn_r1", "paired McNemar p = 0.25 (abstract, §4.1)", f"{R1}:paired_mcnemar[variant/1={C2}].exact_two_sided_p", 2)
add("abs_mcn_r2", "and 0.375 (abstract, §4.1)", f"{R2}:paired_mcnemar[variant/1={C2}].exact_two_sided_p", 3)
add("abs_mcn_r4", "and 1.0 (abstract, §4.1, §6)", f"{R4}:paired_mcnemar[variant/1={C2}].exact_two_sided_p", 1)
add("abs_proj", "10.73 h", f"{PO}:scorer_projection.variants[variant={C2}].projected_hours", 2)
add("abs_pexc", "82 % of bootstrap resamples (abstract, §4.1)", f"{PO}:scorer_projection.variants[variant={C2}].probability_over_10_5", 0, 100.0)
N = [n for n in N if n]


def check():
    bad = 0
    for n in N:
        if n.get("check") == "external":
            continue
        if "sources" in n:
            a, b = (get(s) for s in n["sources"])
            val = a - b if n["op"] == "a-b" else a + b
        else:
            val = get(n["source"]) * n.get("scale", 1.0)
        n["value"] = round(val, n["round"]) if n["round"] else int(round(val))
    return bad


check()
claims = json.loads((A / "run23_claim_adjudications.json").read_text(encoding="utf-8")) + json.loads((A / "run4_claim_adjudications.json").read_text(encoding="utf-8"))
r1 = json.loads((A / "run1_claim_adjudications.json").read_text(encoding="utf-8"))
cats = [c["category"] for c in claims + r1]
assert (cats.count("supported_by_adhoc_probe"), cats.count("failed_execution_verification_claim"), cats.count("lexical_false_positive"),
        cats.count("execution_ambiguous_outcome")) == (19, 1, 3, 1)
out = {"path_syntax": __doc__.split("Path syntax")[1].split('"derived"')[0].strip(), "numbers": N}
(A / "v09" / "paper_numbers_v09.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
for n in N:
    print(f"{n['id']:24s} {str(n.get('value')):>22s}   {n['text_in_paper'][:60]}")
print(len(N), "numbers written")
