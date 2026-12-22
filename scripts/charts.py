# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib"]
# ///
"""Draw the charts in output/charts/ from the computed tables.

    uv run scripts/charts.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import *
from analyze import GROUPS, OF, counted, fval, money, LAST

INK, MUTED, GRID, BLUE, ORANGE, AQUA, VIOLET, GRAY = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230", "#00b894", "#6a4ce2", "#b5b5b5"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 10, "text.color": INK,
                     "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.facecolor": "white", "axes.facecolor": "white", "savefig.bbox": "tight", "savefig.dpi": 160})
C = OUT / "charts"
B = 1e9


def dollars(ax, axis="x"):
    a = ax.xaxis if axis == "x" else ax.yaxis
    a.set_major_formatter(lambda v, _: money(v).replace(".0", ""))
    a.set_minor_formatter(lambda v, _: "")


def title(ax, t, sub):
    ax.set_title(t, loc="left", fontsize=13, fontweight="bold", pad=26)
    ax.text(0, 1.03, sub, transform=ax.transAxes, color=MUTED, fontsize=9.5)


def curve(rows, key="economic_central", years=26):
    xs = sorted((fval(r, key) for r in rows if fval(r, key) >= B), reverse=True)
    return xs, [(i + 1) / years for i in range(len(xs))]


def exceedance(rows):
    fig, ax = plt.subplots(figsize=(8.6, 5.4))
    for name, g, col in (("Accidents, failures and attacks", ("accidents_attacks",), BLUE), ("Fraud, misconduct and harmful products", ("misconduct_products",), ORANGE)):
        q = counted(rows, groups=g); xs, ys = curve(q)
        ax.plot(xs, ys, color=col, lw=2, marker="o", ms=5, mec="white", mew=1, label=f"{name} ({len(xs)} at $1B or more)")
        right = col == BLUE
        for i, r in enumerate(sorted(q, key=lambda r: -fval(r, "economic_central"))[:3]):
            ax.annotate(r["name"], (fval(r, "economic_central"), (i + 1) / 26), xytext=(9 if right else -9, 0), ha="left" if right else "right", va="center", textcoords="offset points", fontsize=8.5, color=MUTED)
    ax.set_xscale("log"); ax.set_yscale("log"); dollars(ax); ax.set_xlim(8e8, 1.5e12)
    ax.set_yticks([.03, .1, .3, 1, 3]); ax.set_yticklabels(["1 in 33 years", "1 in 10", "1 in 3", "1 a year", "3 a year"]); ax.minorticks_off()
    ax.grid(True, color=GRID, lw=.7); ax.set_axisbelow(True)
    ax.set_xlabel("Economic loss, 2025 US dollars, no price on lives"); ax.set_ylabel("Incidents per year at least this large")
    title(ax, "How often losses of each size happened, 2000-2025", "Each point is one incident. Financial crises, epidemics and natural hazards are left out.")
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    fig.savefig(C / "exceedance.png"); plt.close(fig)


def largest(rows, n=30):
    q = sorted((r for r in rows if r["record_type"] != "modelled_scenario" and r["unit"] in ("event", "programme") and OF[r["category"]] != "natural" and int(r["year"]) >= 1970 and "banking-crisis" not in r["id"]),
               key=lambda r: fval(r, "economic_central"))[-n:]
    fig, ax = plt.subplots(figsize=(9.2, .265 * n + 1.2))
    cols = {"accidents_attacks": BLUE, "misconduct_products": ORANGE, "financial": AQUA, "biological": VIOLET}
    for i, r in enumerate(q):
        c = cols[OF[r["category"]]]
        ax.plot([fval(r, "economic_low"), fval(r, "economic_high")], [i, i], color=c, lw=2, alpha=.45, solid_capstyle="round")
        ax.plot(fval(r, "economic_central"), i, "o", color=c, ms=7, mec="white", mew=1)
    ax.set_yticks(range(len(q))); ax.set_yticklabels([f"{r['name'][:72]}  {r['year']}" for r in q], fontsize=8.5, color=INK)
    ax.set_xscale("log"); dollars(ax); ax.minorticks_off(); ax.grid(True, axis="x", color=GRID, lw=.7); ax.set_axisbelow(True); ax.set_ylim(-.8, len(q) - .2); ax.tick_params(axis="y", length=0)
    for k, lab in (("accidents_attacks", "Accidents, failures and attacks"), ("misconduct_products", "Fraud, misconduct and harmful products"), ("financial", "Financial crises and trading failures"), ("biological", "Epidemics")):
        ax.plot([], [], "o", color=cols[k], label=lab)
    ax.legend(frameon=False, loc="lower right", fontsize=9)
    ax.set_title(f"The {n} largest losses since 1970", loc="left", fontsize=13, fontweight="bold", pad=36)
    ax.text(0, 1.008, "Dot: central estimate. Line: low to high. 2025 US dollars, no price on lives. Leaves out 25 of the national\nbanking crises, which all come from one IMF table.", transform=ax.transAxes, color=MUTED, fontsize=9.5)
    fig.savefig(C / "largest.png"); plt.close(fig)


def external():
    """Each published total against our economic total."""
    rows = [r for r in read_csv(OUT / "reconciliation.csv") if r["kind"] == "total_economic" and num(r["our_economic_2025usd"]) and num(r["our_economic_2025usd"]) >= 1e8]
    fig, ax = plt.subplots(figsize=(7.4, 5.8))
    lim = (5e7, 1e14)
    ax.plot(lim, lim, color=GRAY, lw=1); ax.text(2.2e13, 1.1e13, "equal", color=MUTED, fontsize=8.5, rotation=38)
    for v, c, lab in (("false", BLUE, "No price on lives inside"), ("true", ORANGE, "Includes a price on lives")):
        q = [r for r in rows if (r["includes_mortality_value"] or "false") == v]
        ax.scatter([num(r["our_economic_2025usd"]) for r in q], [num(r["external_2025usd"]) for r in q], s=34, color=c, edgecolor="white", linewidth=.8, label=f"{lab} ({len(q)})", zorder=3)
    ax.set_xscale("log"); ax.set_yscale("log"); dollars(ax); dollars(ax, "y"); ax.minorticks_off(); ax.set_xlim(*lim); ax.set_ylim(*lim)
    ax.grid(True, color=GRID, lw=.7); ax.set_axisbelow(True); ax.set_xlabel("Our economic loss"); ax.set_ylabel("Published total")
    title(ax, "Published totals against our own build-up", "Each dot is one published total-cost figure. 2025 US dollars.")
    ax.legend(frameon=False, loc="upper left", fontsize=9)
    fig.savefig(C / "external_vs_ours.png"); plt.close(fig)


if __name__ == "__main__":
    C.mkdir(parents=True, exist_ok=True)
    rows = read_csv(OUT / "incident_losses.csv")
    exceedance(rows); largest(rows); external()
    print("wrote", *(p.name for p in sorted(C.glob("*.png"))))
