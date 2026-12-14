"""Paper 2 figures, drawn only from analysis/*/numbers.json (no hand-entered numbers).

  python -B analysis/paper_figures.py          # writes analysis/fig_budget_time.png and analysis/fig_replication.png

Figure 1 (fig_budget_time.png): resolution rate vs projected scorer hours per variant. Runs 1+2 are pooled (attempted pool);
Run 3 (C5 and its own concurrent C0) is drawn with a different marker and never pooled. 90 % intervals come from the paired
task bootstrap in scorer_projection. Vertical lines: 10.5 h safe ceiling, 12 h scorer limit.
Figure 2 (fig_replication.png): pilot (Run 1) vs replication (Run 2): resolved, empty patches, and the paired C3 - C2 calls before the first source edit on the SAME task ids in both runs (matched_shard/numbers.json).
the first source edit (mean, 95 % paired-bootstrap interval; pooled = task-cluster summary).
Colours: reference categorical slots 1 (blue) and 2 (orange), validated pair; identity also carried by marker shape and labels.
"""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

A = Path(__file__).resolve().parent
BLUE, ORANGE, INK, MUTED, GRID, SURF = "#2a78d6", "#eb6834", "#1f1f1e", "#6b6a66", "#e4e3df", "#fcfcfb"
SHORT = {"C0_idris_v24_31b": "C0", "C2_calls40_31b": "C2", "C3_evidence_calls40_31b": "C3",
         "C4_small_results_31b": "C4", "C0_g2c": "C0 (Run 3)", "C5": "C5"}
ORDER = ["C0_idris_v24_31b", "C2_calls40_31b", "C3_evidence_calls40_31b", "C4_small_results_31b"]


def load(p):
    return json.loads((A / p).read_text(encoding="utf-8"))


def style(ax):
    ax.set_facecolor(SURF)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def fig_budget_time():
    pooled, run3 = load("pooled_run1_run2/numbers.json"), load("run3/numbers.json")
    proj = {v["variant"]: v for v in pooled["scorer_projection"]["variants"]}
    res = {v["variant"]: v for v in pooled["attempted"]["per_variant"]}
    proj3 = {v["variant"]: v for v in run3["scorer_projection"]["variants"]}
    res3 = {v["variant"]: v for v in run3["per_variant"]}
    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=200, facecolor=SURF)
    style(ax)
    for v in ORDER:
        p, r = proj[v], res[v]
        x, y = p["projected_hours"], 100 * r["resolved"] / r["n"]
        lo, hi = p["ci90_hours"]
        ax.errorbar(x, y, xerr=[[x - lo], [hi - x]], fmt="o", ms=8, color=BLUE, ecolor=BLUE, elinewidth=2, capsize=0,
                    mec=SURF, mew=2, label="Runs 1+2 pooled (90 % interval)" if v == ORDER[0] else None)
        ax.annotate(SHORT[v], (x, y), xytext=(6, 6), textcoords="offset points", fontsize=9, color=INK)
    for v in ("C0_g2c", "C5"):
        p, r = proj3[v], res3[v]
        x, y = p["projected_hours"], 100 * r["resolved"] / r["n"]
        lo, hi = p["ci90_hours"]
        ax.errorbar(x, y, xerr=[[x - lo], [hi - x]], fmt="s", ms=8, color=ORANGE, ecolor=ORANGE, elinewidth=2, capsize=0,
                    mec=SURF, mew=2, label="Run 3, own control (90 % interval)" if v == "C0_g2c" else None)
        ax.annotate(SHORT[v], (x, y), xytext=(6, -12), textcoords="offset points", fontsize=9, color=INK)
    for xv, lab in ((10.5, "10.5 h safe ceiling"), (12.0, "12 h scorer limit")):
        ax.axvline(xv, color=MUTED, linewidth=1.2, linestyle="--")
        ax.text(xv - 0.03, 41.6, lab, va="top", ha="right", fontsize=8, color=MUTED)
    ax.set_xlim(9.6, 12.2)
    ax.set_ylim(25, 42)
    ax.set_xlabel("Projected scorer time for ~120 hidden tasks (hours)", fontsize=9, color=INK)
    ax.set_ylabel("Resolved (% of task-runs)", fontsize=9, color=INK)
    ax.legend(loc="lower right", fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(A / "fig_budget_time.png", facecolor=SURF)
    plt.close(fig)


def fig_replication():
    r1, r2, pooled = load("run1/numbers.json"), load("run2/numbers.json"), load("pooled_run1_run2/numbers.json")
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.4), dpi=200, facecolor=SURF, gridspec_kw={"width_ratios": [1, 1, 1.15]})
    labels = [SHORT[v] for v in ORDER]
    for ax, key, title in ((axes[0], "resolved", "Tasks resolved (of 50)"), (axes[1], "empty_patch", "Empty final patches (of 50)")):
        style(ax)
        for run, col, mk, off, name in ((r1, BLUE, "o", -0.12, "Run 1 (pilot)"), (r2, ORANGE, "s", 0.12, "Run 2")):
            if key == "resolved":
                d = {v["variant"]: v["resolved"] for v in run["per_variant"]}
            else:
                d = {v["variant"]: v["empty_patch"]["count"] for v in run["budget"]["per_variant"]}
            ys = [d[v] for v in ORDER]
            ax.scatter([i + off for i in range(4)], ys, s=64, marker=mk, color=col, edgecolor=SURF, linewidth=2, label=name, zorder=3)
            for i, y in enumerate(ys):
                ax.annotate(str(y), (i + off, y), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8, color=INK)
        ax.set_xticks(range(4), labels)
        ax.set_xlim(-0.5, 3.5)
        ax.set_title(title, fontsize=9, color=INK, loc="left")
    axes[0].set_ylim(10, 23)
    axes[1].set_ylim(0, 16)
    axes[0].legend(loc="lower right", fontsize=8, frameon=False)
    ax = axes[2]
    style(ax)
    # Matched population (matched_shard.py, integrator msg 38): the same task ids in both runs.
    ms = load("matched_shard/numbers.json")
    groups = (("calls_before_first_edit", f"Same {ms['n_matched_tasks']} tasks"),
              ("calls_before_first_edit_common", f"{len(ms['common_edit_task_ids'])} tasks edited\nin both runs"))
    for gi, (key, glabel) in enumerate(groups):
        for run, col, mk, off in (("run1", BLUE, "o", -0.14), ("run2", ORANGE, "s", 0.14)):
            c = ms["runs"][run][key]
            m, (lo, hi) = c["delta_right_minus_left"]["mean"], c["paired_bootstrap_mean_95pct_ci"]
            ax.errorbar(gi + off, m, yerr=[[m - lo], [hi - m]], fmt=mk, ms=8, color=col, ecolor=col, elinewidth=2, capsize=0, mec=SURF, mew=2)
            ax.annotate(f"{m:+.2f}\n({c['n_pairs']})", (gi + off, m), xytext=(6, 0), textcoords="offset points", va="center", fontsize=7, color=INK)
    ax.axhline(0, color=MUTED, linewidth=1.2)
    ax.set_xticks(range(2), [g[1] for g in groups], fontsize=8)
    ax.set_xlim(-0.5, 1.7)
    ax.set_title("C3 minus C2: calls before first edit (pairs)", fontsize=9, color=INK, loc="left")
    fig.tight_layout()
    fig.savefig(A / "fig_replication.png", facecolor=SURF)
    plt.close(fig)


if __name__ == "__main__":
    fig_budget_time()
    fig_replication()
    print("wrote", A / "fig_budget_time.png", A / "fig_replication.png")
