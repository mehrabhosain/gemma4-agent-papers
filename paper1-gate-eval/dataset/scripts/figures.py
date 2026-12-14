"""Paper figures from the saved gate_eval runs only (run JSONL + agreement JSON + analyze/posthoc functions).

  python figures.py --runs runs2 --out ../figures

Writes fig2_frontier (with a zoomed inset for the low-false-accept cluster), fig3_cascade, fig4_confidence, fig1_method
as PDF (vector) and PNG (1600 px, 200 dpi), plus numbers.json, README.md (every plotted number) and CAPTIONS.md
(captions and alt text with n and B filled in). Needs <runs>/agreement_<tag>.md (agreement_baseline.py); if
<runs>/agreement_first_<tag>.md (its --first-attempt mode) exists, that point is plotted too. G2L re-runs the author's
first-attempt tests on the repaired code (posthoc.drift), so set TEMP/TMP off C: on Windows.
"""
import argparse, glob, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from analyze import POLICIES, NA, resamples, stats, auroc
from posthoc import drift

OI = dict(black="#000000", orange="#E69F00", sky="#56B4E9", green="#009E73", yellow="#F0E442",
          blue="#0072B2", verm="#D55E00", purple="#CC79A7", grey="#999999")
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
                     "font.size": 12, "axes.labelsize": 12, "xtick.labelsize": 11, "ytick.labelsize": 11,
                     "legend.fontsize": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 200})
W = 8.0  # inches: 8 in x 200 dpi = 1600 px
MODELS = [("gemma-4-e4b-it", "E4B"), ("gemma-4-e2b-it", "E2B")]

# short label -> (acceptance rule, correctness label, group); first-attempt rules are scored on code0/hid0
FRONTIER = {
    "No gate": (POLICIES["no gate (first attempt)"], "first"),
    "G0": (POLICIES["G0 self-claim PASS"], "first"),
    "D": (POLICIES["D prompt doctests"], "first"),
    "G1": (POLICIES["G1 author evidence"], "first"),
    "G1+R": (POLICIES["G1+R evidence + reviewer"], "first"),
    "No gate (rep.)": (POLICIES["no gate (after repair)"], "repair"),
    "G2": (POLICIES["G2 evidence + repair"], "repair"),
    "G2L": (lambda r: (r["ev"] and r["ev_locked"], r["hid"]), "repair"),
    "G3": (POLICIES["G3 repair + reviewer"], "repair"),
    "G3+D": (POLICIES["G3+D repair + reviewer + doctests"], "repair"),
    "Majority": (lambda r: (r["maj"], r["hid"]), "agree"),
    "Majority (1st)": (lambda r: (bool(r["maj1"]), r["hid0"]), "agree1"),  # plotted only if agreement_first_* exists
}
GROUP = {"first": (OI["orange"], "o", "first attempt"), "repair": (OI["blue"], "s", "after repair"),
         "agree": (OI["purple"], "D", "three-sample majority (repaired)"),
         "agree1": (OI["purple"], "v", "three-sample majority (first attempt)")}
INSET_X = (0, 9)  # false accepts per 100 shown in the zoom row (E2B's G2 sits at 8.1, so 8 would clip it)
FAR = {"No gate", "G0", "D", "No gate (rep.)"}  # labelled in the main panel; the rest are labelled in the inset


def agreement(runs, tag, prefix="agreement"):
    p = os.path.join(runs, f"{prefix}_{tag}.md")
    if not os.path.exists(p) or os.path.getsize(p) == 0:
        if prefix != "agreement":
            print(f"note: {p} missing or empty; the first-attempt majority point is not plotted")
            return None
        raise FileNotFoundError(f"{p}: run agreement_baseline.py first")
    rep = next(iter(json.load(open(p, encoding="utf-8")).values()))
    return {(t["task_id"], s): m for t in rep["tasks"] for s, m in zip(t["seeds"], t["majority"])}


def load_model(runs, tag):
    meta, recs = drift(os.path.join(runs, tag))
    maj = agreement(runs, tag)
    maj1 = agreement(runs, tag, "agreement_first")  # optional: agreement_baseline.py --first-attempt
    for r in recs:
        r["maj"] = bool(maj[(r["task_id"], r["seed"])])
        r["maj1"] = None if maj1 is None else bool(maj1[(r["task_id"], r["seed"])])
    return meta, recs


def pct(v, lo=.025, hi=.975):
    v = sorted(v)
    return v[int(lo * len(v))], v[int(hi * len(v)) - 1]


def save(fig, out, name):
    fig.savefig(os.path.join(out, name + ".pdf"), bbox_inches="tight")
    fig.savefig(os.path.join(out, name + ".png"), dpi=200)
    plt.close(fig)


def point(ax, s, fx, fy, grp, clip=True):
    c, m, _ = GROUP[grp]
    open_ = grp.startswith("agree")
    ax.errorbar(s["far"], s["yld"], xerr=[[s["far"] - fx[0]], [fx[1] - s["far"]]],
                yerr=[[s["yld"] - fy[0]], [fy[1] - s["yld"]]], fmt=m, color=c, ms=8 if open_ else 7,
                mfc="white" if open_ else c, mew=1.6, elinewidth=0.9, capsize=2, zorder=3, clip_on=clip)


def fig1(data, out):
    """Trust frontier, two rows: the top row spans the full false-accept range and labels only the far points; the
    bottom row zooms into x in INSET_X, the crowded low-false-accept cluster, with its labels and G1 -> G2 -> G3 arrows."""
    fig, grid = plt.subplots(2, 2, figsize=(W, 7.4))
    axes, zooms = grid[0], grid[1]
    axes[1].sharex(axes[0]), axes[1].sharey(axes[0])  # the zoom row keeps its own y range per model
    nums = {}
    # label offsets in points, per panel; zoom labels get a leader line when the offset is large
    main_off = {"No gate": (7, -13), "No gate (rep.)": (8, 5), "D": (6, -13), "G0": (-6, 13)}
    ins_off = {"E4B": {"G1": (9, -10), "G1+R": (9, -9), "G2": (10, 0), "G2L": (10, -3), "G3": (-9, 8),
                       "G3+D": (-9, -9), "Majority": (-4, 14), "Majority (1st)": (9, -10)},
               "E2B": {"G1": (9, -10), "G1+R": (9, -9), "G2": (-9, 9), "G2L": (10, -10), "G3": (6, 12),
                       "G3+D": (-9, -9), "Majority": (-4, 14), "Majority (1st)": (10, 8)}}
    for ax, axins, (tag, short) in zip(axes, zooms, MODELS):
        recs, boots = data[tag]["recs"], data[tag]["boots"]
        have_first = recs[0]["maj1"] is not None
        pts, lo, hi = {}, [], []
        for lab, (pol, grp) in FRONTIER.items():
            if grp == "agree1" and not have_first:
                continue
            s = stats(recs, pol)
            bs = [stats(b, pol) for b in boots]
            fx, fy = pct([b["far"] for b in bs]), pct([b["yld"] for b in bs])
            pts[lab] = (s["far"], s["yld"])
            nums.setdefault(short, {})[lab] = dict(false_accepts=round(s["far"], 4), fa_ci=[round(x, 4) for x in fx],
                                                   yield_=round(s["yld"], 4), yield_ci=[round(x, 4) for x in fy],
                                                   accepted=s["acc"], n=s["n"], panel="main" if lab in FAR else "inset")
            point(ax, s, fx, fy, grp)
            if lab in FAR:
                ax.annotate(lab, pts[lab], xytext=main_off[lab], textcoords="offset points", fontsize=10, va="center")
            else:
                point(axins, s, fx, fy, grp)
                lo.append(fy[0]), hi.append(fy[1])
                o = ins_off[short][lab]
                axins.annotate(lab, pts[lab], xytext=o, textcoords="offset points", fontsize=9, va="center",
                               ha="right" if o[0] < 0 else "left", zorder=4,
                               arrowprops=dict(arrowstyle="-", color=OI["grey"], lw=0.6, shrinkA=0, shrinkB=4)
                               if abs(o[0]) > 11 else None)
        for a, b in [("G1", "G2"), ("G2", "G3")]:
            axins.annotate("", pts[b], pts[a], arrowprops=dict(arrowstyle="->", color=OI["grey"], lw=1.1,
                                                               shrinkA=6, shrinkB=6), zorder=2)
        ylo, yhi = min(lo) - 2, max(hi) + 2
        # the zoom region, drawn on the full-range panel; the zoom panel below shows it enlarged
        ax.indicate_inset((INSET_X[0] - 0.4, ylo, INSET_X[1] - INSET_X[0] + 0.4, yhi - ylo), edgecolor=OI["grey"],
                          lw=0.8, alpha=0.9)
        axins.set_xlim(INSET_X[0] - 0.4, INSET_X[1])
        axins.set_ylim(ylo, yhi)
        axins.grid(alpha=0.25, lw=0.6)
        ax.set_xlabel("False accepts per 100 proposals")
        axins.set_xlabel("False accepts per 100 proposals (zoom)")
        for a, lbl in ((ax, short), (axins, f"{short}, zoom")):
            a.text(0.03, 0.03, lbl, transform=a.transAxes, ha="left", va="bottom", fontsize=12, fontweight="bold")
        ax.grid(alpha=0.25, lw=0.6)
    for a in (axes[0], zooms[0]):
        a.set_ylabel("Yield per 100 proposals\n(accepted and correct)")
    axes[0].set_xlim(-1.5, 50)
    axes[0].set_ylim(20, 92)
    shown = [k for k in GROUP if k != "agree1" or any(data[t]["recs"][0]["maj1"] is not None for t, _ in MODELS)]
    handles = [plt.Line2D([], [], ls="", marker=GROUP[k][1], color=GROUP[k][0], mfc="white" if k.startswith("agree")
                          else GROUP[k][0], mew=1.6, ms=7, label=GROUP[k][2]) for k in shown]
    fig.legend(handles=handles, loc="upper center", ncol=2 if len(shown) == 4 else 3, frameon=False,
               bbox_to_anchor=(0.5, 1.0), fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.94 if len(shown) < 4 else 0.92))
    save(fig, out, "fig2_frontier")
    return nums


STAGES = [("First attempt", lambda r: (True, r["hid0"])), ("G0 claim", POLICIES["G0 self-claim PASS"]),
          ("G1 evidence", POLICIES["G1 author evidence"]), ("G2 after repair", POLICIES["G2 evidence + repair"]),
          ("G3 reviewer", POLICIES["G3 repair + reviewer"])]
CATS = [("accepted, correct", OI["green"], None), ("accepted, wrong", OI["verm"], None),
        ("rejected, correct", "white", OI["green"]), ("rejected, wrong", "white", OI["verm"])]


def fig2(data, out):
    fig, axes = plt.subplots(2, 1, figsize=(W, 5.6), sharex=True)
    nums = {}
    for ax, (tag, short) in zip(axes, MODELS):
        recs = data[tag]["recs"]
        for i, (name, pol) in enumerate(STAGES):
            acc = [pol(r) for r in recs]
            c = [sum(a and y for a, y in acc), sum(a and not y for a, y in acc),
                 sum(not a and y for a, y in acc), sum(not a and not y for a, y in acc)]
            nums.setdefault(short, {})[name] = dict(zip([k for k, _, _ in CATS], c))
            left = 0
            for v, (lab, fc, hatch_c) in zip(c, CATS):
                ax.barh(i, v, left=left, color=fc, edgecolor=hatch_c or fc, hatch="////" if hatch_c else None,
                        lw=0.8, height=0.7, label=lab if i == 0 else None)
                if v >= 18:
                    ax.text(left + v / 2, i, str(v), ha="center", va="center", fontsize=9.5,
                            color="white" if hatch_c is None else "black",
                            bbox=None if hatch_c is None else dict(fc="white", ec="none", pad=0.6))
                left += v
        ax.set_yticks(range(len(STAGES)), [s for s, _ in STAGES])
        ax.invert_yaxis()
        ax.set_xlim(0, len(recs))
        ax.text(1.0, 1.02, f"{short} (n = {len(recs)})", transform=ax.transAxes, ha="right", va="bottom",
                fontsize=12, fontweight="bold")
    axes[-1].set_xlabel("Proposals")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=4, frameon=False, bbox_to_anchor=(0.5, 0.995), fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save(fig, out, "fig3_cascade")
    return nums


def fig3(data, out):
    recs = data["gemma-4-e4b-it"]["recs"]
    pts = [(r["conf0"], r["hid0"]) for r in recs if r["claim0"] is not None and r["conf0"] is not None]
    # confidence is nearly constant, so the observed values are plotted as categories, not binned
    vals = sorted({c for c, _ in pts})
    ok = [sum(1 for c, y in pts if c == v and y) for v in vals]
    bad = [sum(1 for c, y in pts if c == v and not y) for v in vals]
    a = auroc(pts)
    fig, ax = plt.subplots(figsize=(W, 3.6))
    w = 0.38
    for dx, ys, col, lab in ((-w / 2, ok, OI["green"], f"correct (n = {sum(ok)})"),
                             (w / 2, bad, OI["verm"], f"wrong (n = {sum(bad)})")):
        bars = ax.bar([i + dx for i in range(len(vals))], ys, width=w, color=col, label=lab)
        for bar, v in zip(bars, ys):
            ax.text(bar.get_x() + w / 2, v + 3, str(v), ha="center", va="bottom", fontsize=10)
    ax.set_xticks(range(len(vals)), [f"{v:g}" for v in vals])
    ax.set_xlabel("Stated confidence (first attempt, claim parsed; values that occur)")
    ax.set_ylabel("Proposals")
    ax.set_ylim(0, max(ok + bad) * 1.15)
    ax.legend(frameon=False, loc="upper left")
    top = sum(1 for c, _ in pts if c == vals[-1])
    ax.text(0.02, 0.58, f"AUROC = {a:.3f}, n = {len(pts)}\n{top}/{len(pts)} state {vals[-1]:g}",
            transform=ax.transAxes, fontsize=12)
    fig.tight_layout()
    save(fig, out, "fig4_confidence")
    return dict(auroc=round(a, 4), n=len(pts), n_correct=sum(ok), n_wrong=sum(bad), values=vals, correct=ok, wrong=bad)


def fig4(out):
    fig, ax = plt.subplots(figsize=(W, 3.4))
    ax.set_xlim(0, 100), ax.set_ylim(0, 44), ax.axis("off")

    def box(x, y, w, h, txt, fc="white", ec=OI["black"], ls="-"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2", fc=fc, ec=ec, lw=1.2, ls=ls))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=10.5)
        return (x, y, w, h)

    def arrow(p, q, txt=None, rad=0.0, dy=1.6):
        ax.annotate("", q, p, arrowprops=dict(arrowstyle="-|>", lw=1.2, color=OI["black"], connectionstyle=f"arc3,rad={rad}"))
        if txt:
            ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + dy, txt, ha="center", fontsize=9.5, color="#333333")

    box(1, 24, 12, 9, "Author\n(spec only)")
    box(19, 24, 18, 9, "code\n+ test_evidence\n+ CLAIM", fc="#F2F2F2")
    box(43, 24, 16, 9, "Run author's\nevidence")
    box(43, 5, 16, 8, "Repair\n(≤ 3 rounds)", fc="#EAF3FA", ec=OI["blue"])
    box(65, 24, 16, 9, "Code-blind\nreviewer tests\n(spec only)", fc="#EAF3FA", ec=OI["blue"])
    box(87, 24, 12, 9, "Accept /\nreject", fc="#FFF7E0", ec=OI["orange"])
    box(77, 3, 22, 9, "Hidden oracle\n(scoring only)", ec=OI["grey"], ls="--")
    arrow((13.6, 28.5), (18.4, 28.5))
    arrow((37.6, 28.5), (42.4, 28.5))
    arrow((59.6, 28.5), (64.4, 28.5))
    ax.text(62, 30.0, "pass", ha="center", fontsize=9, color="#333333")
    arrow((81.6, 28.5), (86.4, 28.5))
    arrow((48, 23.4), (48, 13.6))
    ax.text(46.6, 18.5, "fail: error log\nto the author", ha="right", fontsize=9.5, color="#333333")
    arrow((54, 13.6), (54, 23.4))
    ax.text(55.4, 18.5, "repaired\ncode", ha="left", fontsize=9.5, color="#333333")
    ax.annotate("", (93, 12.6), (93, 23.4), arrowprops=dict(arrowstyle="-|>", lw=1.0, color=OI["grey"], ls="--"))
    ax.text(91.6, 18.0, "labels\nonly", fontsize=9.5, color=OI["grey"], ha="right")
    ax.text(28, 36.5, "G0: CLAIM = PASS", ha="center", fontsize=9.5, color=OI["orange"])
    ax.text(51, 36.5, "G1 / G2", ha="center", fontsize=9.5, color=OI["orange"])
    ax.text(73, 36.5, "G3", ha="center", fontsize=9.5, color=OI["orange"])
    save(fig, out, "fig1_method")


CAPTIONS = {  # {tasks}, {props}, {B}, {inset_lo}, {inset_hi}, {maj1} are filled from the data
    "fig2_frontier": ("The trust frontier. Each point is one acceptance policy, scored on the code it would submit: "
                      "false accepts (accepted and wrong) against yield (accepted and correct) per 100 proposals, "
                      "n = {tasks} tasks ({props} proposals per model); bars are 95 % task-level bootstrap intervals "
                      "(B = {B}, seeds kept together). Top: the full range. Bottom: the boxed low-false-accept region "
                      "({inset_lo}–{inset_hi} per 100) enlarged, where the evidence gates sit; its arrows follow "
                      "G1 → G2 → G3. The open diamond is the three-sample majority-agreement baseline on repaired code{maj1}.",
                      "Four scatter plots of yield against false accepts per 100 proposals (E4B left, E2B right), with "
                      "error bars. The top row spans the full range: the ungated and self-claim policies sit far right. "
                      "The bottom row enlarges the region near zero false accepts, where the evidence, repair, reviewer "
                      "and agreement policies cluster."),
    "fig3_cascade": ("Where proposals go. For each stage, the {props} proposals per model ({tasks} tasks × 3 seeds) split into "
                     "accepted-correct, accepted-wrong, rejected-correct and rejected-wrong. First-attempt stages are scored "
                     "on the first code, repair stages on the repaired code; repair raises both the accepted-correct and the "
                     "accepted-wrong counts, and the reviewer then removes wrong proposals along with many correct ones.",
                     "Two stacked horizontal bar charts, one row per stage from first attempt to the G3 reviewer, "
                     "showing the four outcome counts per stage."),
    "fig4_confidence": ("Stated confidence does not separate correct from wrong first attempts (E4B, proposals with a "
                        "parsed claim, n = {conf_n}). Nearly every claim states the maximum confidence, so the AUROC "
                        "({auroc}) is close to chance.",
                        "Grouped bar chart of how many correct and how many wrong proposals state each confidence value "
                        "that occurs; almost all of both groups sit at 100."),
    "fig1_method": ("The proposal and gate cascade. The author sees only the specification and returns code, its own "
                    "tests and a claim; failing evidence triggers up to three repair rounds; a reviewer that never sees "
                    "the code writes independent tests from the specification. The hidden oracle is used only for scoring.",
                    "A flow diagram: author, artifact, run evidence with a repair loop, code-blind reviewer, accept or "
                    "reject; a dashed hidden-oracle box at the side feeds labels only."),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", default=os.path.join("..", "figures"))
    ap.add_argument("--boot", type=int, default=2000)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    data = {}
    for tag, _ in MODELS:
        meta, recs = load_model(a.runs, tag)
        data[tag] = dict(meta=meta, recs=recs, boots=list(resamples(recs, B=a.boot)))
    nums = dict(source=os.path.abspath(a.runs), bootstrap=a.boot,
                fig2_frontier=fig1(data, a.out), fig3_cascade=fig2(data, a.out), fig4_confidence=fig3(data, a.out))
    fig4(a.out)
    json.dump(nums, open(os.path.join(a.out, "numbers.json"), "w", encoding="utf-8"), indent=1)
    e4b = data["gemma-4-e4b-it"]
    have_first = any(data[t]["recs"][0]["maj1"] is not None for t, _ in MODELS)
    fill = dict(tasks=e4b["meta"]["n"], props=len(e4b["recs"]), B=a.boot, inset_lo=INSET_X[0], inset_hi=INSET_X[1],
                maj1="; the open triangle is the same baseline on first-attempt code with inputs from the docstrings "
                     "and the first-attempt tests only" if have_first else "",
                conf_n=nums["fig4_confidence"]["n"], auroc=f"{nums['fig4_confidence']['auroc']:.2f}")
    caps = {k: (c.format(**fill), alt.format(**fill)) for k, (c, alt) in CAPTIONS.items()}
    head = (f"Generated by `experiment/figures.py --runs {a.runs}` from the saved run files only "
            f"(n = {fill['tasks']} tasks, {fill['props']} proposals per model; bootstrap B = {a.boot}, tasks resampled, "
            f"seeds kept together).")
    C = [f"# Figure captions\n\n{head} Numbers behind every figure: `README.md` and `numbers.json`.\n"]
    for i, (name, (cap, alt)) in enumerate(sorted(caps.items()), 1):
        C.append(f"## Figure {i} (`{name}`)\n\n**Figure {i}.** {cap}\n\n**Alt text.** {alt}\n")
    open(os.path.join(a.out, "CAPTIONS.md"), "w", encoding="utf-8").write("\n".join(C))
    L = [f"# Figures\n\n{head} Every number below is in `numbers.json`; captions are in `CAPTIONS.md`.\n"]
    for name, (cap, alt) in sorted(caps.items()):
        L.append(f"## {name}\n\n**Caption draft.** {cap}\n\n**Alt text.** {alt}\n")
        if name == "fig2_frontier":
            for m, rows in nums[name].items():
                L.append(f"{m}:\n\n| Policy | yield /100 (95% CI) | false accepts /100 (95% CI) | accepted | panel |\n|---|---|---|---|---|")
                for lab, v in rows.items():
                    L.append(f"| {lab} | {v['yield_']:.1f} ({v['yield_ci'][0]:.1f} to {v['yield_ci'][1]:.1f}) | "
                             f"{v['false_accepts']:.1f} ({v['fa_ci'][0]:.1f} to {v['fa_ci'][1]:.1f}) | {v['accepted']}/{v['n']} | {v['panel']} |")
                L.append("")
        elif name == "fig3_cascade":
            for m, rows in nums[name].items():
                L.append(f"{m}:\n\n| Stage | " + " | ".join(k for k, _, _ in CATS) + " |\n|---|---|---|---|---|")
                for st, v in rows.items():
                    L.append(f"| {st} | " + " | ".join(str(v[k]) for k, _, _ in CATS) + " |")
                L.append("")
        elif name == "fig4_confidence":
            v = nums[name]
            L.append(f"AUROC {v['auroc']:.3f}, n = {v['n']} ({v['n_correct']} correct, {v['n_wrong']} wrong).\n\n"
                     "| confidence | correct | wrong |\n|---|---|---|")
            L += [f"| {c:g} | {o} | {w} |" for c, o, w in zip(v["values"], v["correct"], v["wrong"])]
            L.append("")
        else:
            L.append("No data plotted.\n")
    open(os.path.join(a.out, "README.md"), "w", encoding="utf-8").write("\n".join(L))
    print("wrote", sorted(glob.glob(os.path.join(a.out, "fig*"))))


if __name__ == "__main__":
    main()
