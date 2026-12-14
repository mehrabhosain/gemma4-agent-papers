"""DRAFT v0.9 figures (Runs 1, 2 and 4): drawn only from analysis/*/numbers.json. Does not touch the v0.8 figures or release/.

  python -B analysis/v09/paper_figures_v09.py     # writes analysis/v09/fig_budget_time_v09.png and fig_replication_v09.png

Figure 1: resolution over Runs 1+2+4 (resolved / 150 task-runs, from each run's per_variant) against the 3-run pooled projection
(pooled_run1_run2_run4/numbers.json); Run 3 (C5 + its own C0) unchanged. Figure 2: Run 1 / Run 2 / Run 4 resolved and empty patches,
and the C3 - C2 calls-before-first-edit gap on the same task ids (matched_shard for Runs 1-2, pooled_run1_run2_run4.matched_pre_edit for Run 4).
"""
import json, sys
from pathlib import Path
A = Path(__file__).resolve().parent  # release: recomputed run dirs sit next to this script
sys.path.insert(0, str(A))
import paper_figures as pf  # reuse colours, style and labels
import matplotlib.pyplot as plt

OUT = A
GREEN = "#1baf7a"  # reference categorical slot 3 for Run 4
L = lambda p: json.loads((A / p).read_text(encoding="utf-8"))


def fig1():
    runs = [L(f"{r}/numbers.json") for r in ("run1", "run2", "run4")]
    pooled, run3 = L("pooled_run1_run2_run4/numbers.json"), L("run3/numbers.json")
    proj = {v["variant"]: v for v in pooled["scorer_projection"]["variants"]}
    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=200, facecolor=pf.SURF); pf.style(ax)
    for v in pf.ORDER:
        res = sum(next(x for x in r["per_variant"] if x["variant"] == v)["resolved"] for r in runs)
        n = sum(next(x for x in r["per_variant"] if x["variant"] == v)["n"] for r in runs)
        p = proj[v]; x, y = p["projected_hours"], 100 * res / n; lo, hi = p["ci90_hours"]
        ax.errorbar(x, y, xerr=[[x - lo], [hi - x]], fmt="o", ms=8, color=pf.BLUE, ecolor=pf.BLUE, elinewidth=2, capsize=0, mec=pf.SURF, mew=2,
                    label="Runs 1+2+4 pooled (90 % interval)" if v == pf.ORDER[0] else None)
        ax.annotate(pf.SHORT[v], (x, y), xytext=(6, 6), textcoords="offset points", fontsize=9, color=pf.INK)
    p3 = {v["variant"]: v for v in run3["scorer_projection"]["variants"]}; r3 = {v["variant"]: v for v in run3["per_variant"]}
    for v in ("C0_g2c", "C5"):
        p, r = p3[v], r3[v]; x, y = p["projected_hours"], 100 * r["resolved"] / r["n"]; lo, hi = p["ci90_hours"]
        ax.errorbar(x, y, xerr=[[x - lo], [hi - x]], fmt="s", ms=8, color=pf.ORANGE, ecolor=pf.ORANGE, elinewidth=2, capsize=0, mec=pf.SURF, mew=2,
                    label="Run 3, own control (90 % interval)" if v == "C0_g2c" else None)
        ax.annotate(pf.SHORT[v], (x, y), xytext=(6, -12), textcoords="offset points", fontsize=9, color=pf.INK)
    for xv, lab in ((10.5, "10.5 h safe ceiling"), (12.0, "12 h scorer limit")):
        ax.axvline(xv, color=pf.MUTED, linewidth=1.2, linestyle="--"); ax.text(xv - 0.03, 41.6, lab, va="top", ha="right", fontsize=8, color=pf.MUTED)
    ax.set_xlim(9.6, 12.2); ax.set_ylim(25, 42)
    ax.set_xlabel("Projected scorer time for ~120 hidden tasks (hours)", fontsize=9, color=pf.INK)
    ax.set_ylabel("Resolved (% of task-runs)", fontsize=9, color=pf.INK)
    ax.legend(loc="lower right", fontsize=8, frameon=False); fig.tight_layout()
    fig.savefig(OUT / "fig_budget_time_v09.png", facecolor=pf.SURF); plt.close(fig)


def fig2():
    runs = [(L("run1/numbers.json"), pf.BLUE, "o", -0.2, "Run 1 (pilot)"), (L("run2/numbers.json"), pf.ORANGE, "s", 0.0, "Run 2"),
            (L("run4/numbers.json"), GREEN, "D", 0.2, "Run 4")]
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.4), dpi=200, facecolor=pf.SURF, gridspec_kw={"width_ratios": [1, 1, 1.15]})
    for ax, key, title in ((axes[0], "resolved", "Tasks resolved (of 50)"), (axes[1], "empty_patch", "Empty final patches (of 50)")):
        pf.style(ax)
        for run, col, mk, off, name in runs:
            d = ({v["variant"]: v["resolved"] for v in run["per_variant"]} if key == "resolved"
                 else {v["variant"]: v["empty_patch"]["count"] for v in run["budget"]["per_variant"]})
            ys = [d[v] for v in pf.ORDER]
            ax.scatter([i + off for i in range(4)], ys, s=48, marker=mk, color=col, edgecolor=pf.SURF, linewidth=1.5, label=name, zorder=3)
            for i, y in enumerate(ys):
                ax.annotate(str(y), (i + off, y), xytext=(0, 6), textcoords="offset points", ha="center", fontsize=7, color=pf.INK)
        ax.set_xticks(range(4), [pf.SHORT[v] for v in pf.ORDER]); ax.set_xlim(-0.5, 3.5); ax.set_title(title, fontsize=9, color=pf.INK, loc="left")
    axes[0].set_ylim(10, 23); axes[1].set_ylim(0, 16); axes[0].legend(loc="lower right", fontsize=7, frameon=False)
    ax = axes[2]; pf.style(ax)
    ms, mp = L("matched_shard/numbers.json"), L("pooled_run1_run2_run4/numbers.json")["matched_pre_edit"]
    groups = [("Same 20 tasks", ms["runs"]["run1"]["calls_before_first_edit"], ms["runs"]["run2"]["calls_before_first_edit"], mp["run4_calls_before_first_edit_same20"]),
              (f"{len(mp['common_edit_ids_runs124'])} tasks edited\nin all three runs", mp["runs_124_on_common_ids"]["run1"], mp["runs_124_on_common_ids"]["run2"],
               mp["runs_124_on_common_ids"]["run4"])]
    for gi, (glabel, *cs) in enumerate(groups):
        for c, (run, col, mk, off, name) in zip(cs, runs):
            m = c["delta_right_minus_left"]["mean"]; ci = c.get("paired_bootstrap_mean_95pct_ci")
            if ci:
                ax.errorbar(gi + off, m, yerr=[[m - ci[0]], [ci[1] - m]], fmt=mk, ms=7, color=col, ecolor=col, elinewidth=2, capsize=0, mec=pf.SURF, mew=1.5)
            else:
                ax.plot(gi + off, m, mk, ms=7, color=col, mec=pf.SURF, mew=1.5)
            ax.annotate(f"{m:+.2f}", (gi + off, m), xytext=(5, 0), textcoords="offset points", va="center", fontsize=6.5, color=pf.INK)
    ax.axhline(0, color=pf.MUTED, linewidth=1.2); ax.set_xticks(range(2), [g[0] for g in groups], fontsize=8); ax.set_xlim(-0.5, 1.7)
    ax.set_title("C3 minus C2: calls before first edit", fontsize=9, color=pf.INK, loc="left")
    fig.tight_layout(); fig.savefig(OUT / "fig_replication_v09.png", facecolor=pf.SURF); plt.close(fig)


if __name__ == "__main__":
    fig1(); fig2(); print("wrote", OUT / "fig_budget_time_v09.png", OUT / "fig_replication_v09.png")
