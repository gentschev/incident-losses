"""How losses are distributed: counts and rates by size, tail shape, and what moves the answer.

    python3 scripts/build.py && python3 scripts/analyze.py

Writes output/analysis.json and output/analysis.md. Standard library only.
"""
import json
from collections import Counter
from common import *
from tail import alpha_mle, bootstrap, poisson_ci

GROUPS = {
    "accidents_attacks": "cyber software_it ai_automation power_infrastructure transport industrial energy_nuclear environmental terrorism_cbrn".split(),
    "misconduct_products": "fraud misconduct_legal product_health".split(),
    "financial": ["financial_market"],
    "biological": ["biological"],
    "natural": ["natural"],
}
LABEL = {"accidents_attacks": "Accidents, failures and attacks", "misconduct_products": "Fraud, misconduct and harmful products",
         "financial": "Financial crises and trading failures", "biological": "Epidemics", "natural": "Natural hazards"}
OF = {c: g for g, cs in GROUPS.items() for c in cs}
B = 1e9
HUMAN = ("accidents_attacks", "misconduct_products", "financial", "biological")    # everything but natural hazards
THR = [B, 10 * B, 100 * B, 1000 * B]
FIRST, LAST = 2000, 2025                 # window the collection aims to cover at $1B and up
WIDE = 1970                              # ... and at $10B and up


def fval(r, k): return num(r[k]) or 0.0


def counted(rows, first=FIRST, last=LAST, groups=HUMAN, units=("event", "programme")):
    """Realised losses from one root cause. Scenarios and yearly totals are not incidents."""
    return [r for r in rows if r["record_type"] != "modelled_scenario" and r["unit"] in units
            and first <= int(r["year"]) <= last and OF[r["category"]] in groups]


def counts(rows, key="economic_central", years=LAST - FIRST + 1):
    out = []
    for t in THR:
        k = sum(fval(r, key) >= t for r in rows)
        lo, hi = poisson_ci(k)
        out.append({"at_least": t, "n": k, "per_year": k / years, "per_year_90": [lo / years, hi / years]})
    return out


def tail(rows, key="economic_central", us=(B, 3 * B, 10 * B, 30 * B)):
    xs = [fval(r, key) for r in rows]
    out = []
    for u in us:
        r = alpha_mle(xs, u)
        if r:
            lo, hi = bootstrap(xs, u)
            out.append({"above": u, **r, "boot_90": [lo, hi]})
    return out


def annual_totals(rows):
    """Share of years whose incidents (by start year) add up to at least each threshold."""
    y = {t: 0.0 for t in range(FIRST, LAST + 1)}
    for r in rows: y[int(r["year"])] += fval(r, "economic_central")
    n = len(y); v = sorted(y.values())
    return {"median": (v[n // 2 - 1] + v[n // 2]) / 2, "mean": sum(v) / n, "largest": v[-1],
            "share_of_years": {f"ge_{int(t / B)}b": sum(x >= t for x in v) / n for t in (B, 10 * B, 25 * B, 50 * B, 100 * B, 200 * B, 500 * B, 1000 * B)},
            "by_year": {str(k): round(x) for k, x in y.items()}}


def money(x):
    x = float(x)
    for d, s in ((1e12, "T"), (1e9, "B"), (1e6, "M")):
        if abs(x) >= d:
            v = x / d
            return f"${v:.0f}{s}" if v >= 100 else f"${v:.1f}{s}"
    return f"${x:,.0f}"


def main():
    rows = read_csv(OUT / "incident_losses.csv")
    R = {"window": [FIRST, LAST]}
    sets = {
        "all_human_and_disease": counted(rows),
        "accidents_attacks": counted(rows, groups=("accidents_attacks",)),
        "misconduct_products": counted(rows, groups=("misconduct_products",)),
        "financial": counted(rows, groups=("financial",)),
        "biological": counted(rows, groups=("biological",)),
        "accidents_attacks_misconduct_products": counted(rows, groups=("accidents_attacks", "misconduct_products")),
        "single_events_only": counted(rows, units=("event",)),
    }
    R["counts"] = {k: counts(v) for k, v in sets.items()}
    R["tail"] = {k: tail(v) for k, v in sets.items()}
    R["annual_totals"] = {k: annual_totals(sets[k]) for k in ("accidents_attacks", "accidents_attacks_misconduct_products", "all_human_and_disease")}
    wide = counted(rows, WIDE)
    R["counts_since_1970"] = counts(wide, years=LAST - WIDE + 1)
    R["tail_since_1970"] = tail(wide, us=(10 * B, 30 * B))
    R["scaled_to_world_gdp"] = {"counts": counts(wide, "economic_central_scaled_to_2025_world_gdp", LAST - WIDE + 1),
                                "tail": tail(wide, "economic_central_scaled_to_2025_world_gdp", (10 * B, 30 * B, 100 * B))}
    R["price_of_life"] = {k: {"counts": counts(sets["all_human_and_disease"], k), "tail": tail(sets["all_human_and_disease"], k, (B, 10 * B))}
                          for k in ("economic_central", "total_lives_at_low_value", "total_central", "total_lives_at_high_value")}
    R["low_high"] = {k: {"counts": counts(sets["all_human_and_disease"], k), "tail": tail(sets["all_human_and_disease"], k, (B, 10 * B))}
                     for k in ("economic_low", "economic_high")}
    # money taken from victims is somebody else's gain: how much of the picture is that?
    R["resources_only"] = {k: {"counts": counts(sets[k], "resource_loss_central"), "tail": tail(sets[k], "resource_loss_central", (B, 10 * B))}
                           for k in ("all_human_and_disease", "accidents_attacks")}
    R["by_category"] = {}
    for c in CATEGORIES:
        q = [r for r in counted(rows, groups=tuple(GROUPS)) if r["category"] == c]
        if q:
            top = max(q, key=lambda r: fval(r, "economic_central"))
            R["by_category"][c] = {"n": len(q), **{f"ge_{int(t / B)}b": sum(fval(r, "economic_central") >= t for r in q) for t in THR},
                                   "largest": top["name"], "largest_usd": fval(top, "economic_central")}
    s = sorted((fval(r, "economic_central") for r in sets["all_human_and_disease"]), reverse=True)
    R["concentration"] = {"total": sum(s), "top1": s[0] / sum(s), "top5": sum(s[:5]) / sum(s), "top10": sum(s[:10]) / sum(s), "n": len(s)}
    s2 = sorted((fval(r, "economic_central") for r in sets["accidents_attacks"]), reverse=True)
    R["concentration_accidents_attacks"] = {"total": sum(s2), "top1": s2[0] / sum(s2), "top5": sum(s2[:5]) / sum(s2), "top10": sum(s2[:10]) / sum(s2), "n": len(s2)}
    R["by_decade"] = {f"{a}-{b}": counts(counted(rows, a, b), years=b - a + 1) for a, b in ((2000, 2008), (2009, 2017), (2018, 2025))}
    R["confidence"] = Counter(r["confidence"] for r in sets["all_human_and_disease"] if fval(r, "economic_central") >= B)
    (OUT / "analysis.json").write_text(json.dumps(R, indent=1) + "\n")

    L = ["# Analysis", "", f"Generated by `scripts/analyze.py`. 2025 US dollars. Economic loss without a price on lives unless stated. "
         f"Incidents starting {FIRST}-{LAST}; yearly totals and scenarios left out.", ""]
    L += ["## Incidents by size", "", "| Population | ≥ $1B | ≥ $10B | ≥ $100B | ≥ $1T |", "|---|---|---|---|---|"]
    names = {"all_human_and_disease": "All except natural hazards", **{g: LABEL[g] for g in HUMAN},
             "accidents_attacks_misconduct_products": "First two groups together", "single_events_only": "All except natural hazards, single events only"}
    for k, n in names.items():
        L.append(f"| {n} | " + " | ".join(f"{c['n']} ({c['per_year']:.2g}/yr)" for c in R["counts"][k]) + " |")
    L.append(f"| All except natural hazards, since {WIDE} | n/a | " + " | ".join(f"{c['n']} ({c['per_year']:.2g}/yr)" for c in R["counts_since_1970"][1:]) + " |")
    L += ["", "## Tail shape", "", "alpha is the Pareto exponent: a loss at least ten times larger is 10^alpha times rarer. xi = 1/alpha.", "",
          "| Population | Above | n | alpha (90% bootstrap) | xi |", "|---|---|---|---|---|"]
    for k, n in names.items():
        for t in R["tail"][k]:
            lo, hi = t["boot_90"]
            L.append(f"| {n} | {money(t['above'])} | {t['n']} | {t['alpha']:.2f} ({lo:.2f} to {hi:.2f}) | {t['xi']:.2f} |")
    L += ["", "## Yearly totals", "", "Losses of all incidents that started in the same year, added up. A floor, because smaller incidents are missing.", "",
          "| Population | Median year | Mean year | Largest year | Years ≥ $10B | ≥ $50B | ≥ $100B | ≥ $1T |", "|---|---|---|---|---|---|---|---|"]
    for k, a in R["annual_totals"].items():
        q = a["share_of_years"]
        L.append(f"| {names[k]} | {money(a['median'])} | {money(a['mean'])} | {money(a['largest'])} | " + " | ".join(f"{q[x]:.0%}" for x in ("ge_10b", "ge_50b", "ge_100b", "ge_1000b")) + " |")
    v = R["resources_only"]["all_human_and_disease"]
    L += ["", f"Counting only resources used up, and leaving out money taken from victims (theft, fraud, trading losses) because it is somebody else's gain: {v['counts'][0]['n']} incidents at $1B or more, {v['counts'][1]['n']} at $10B, {v['counts'][2]['n']} at $100B, {v['counts'][3]['n']} at $1T; alpha above $1B is {v['tail'][0]['alpha']:.2f}."]
    L += ["", "## Effect of the value put on a life", "", "| Setting | ≥ $1B | ≥ $10B | ≥ $100B | ≥ $1T | alpha above $1B |", "|---|---|---|---|---|---|"]
    lab = {"economic_central": "Lives not priced", "total_lives_at_low_value": "$2.1M per average adult death", "total_central": "$5.0M", "total_lives_at_high_value": "$14.2M"}
    for k, n in lab.items():
        q = R["price_of_life"][k]
        L.append(f"| {n} | " + " | ".join(str(c["n"]) for c in q["counts"]) + f" | {q['tail'][0]['alpha']:.2f} |")
    L += ["", "## By category", "", "| Category | Records | ≥ $1B | ≥ $10B | ≥ $100B | Largest |", "|---|---|---|---|---|---|"]
    for c, v in R["by_category"].items():
        L.append(f"| {c} | {v['n']} | {v['ge_1b']} | {v['ge_10b']} | {v['ge_100b']} | {v['largest']} ({money(v['largest_usd'])}) |")
    L += ["", "## Largest incidents in the set (all years)", "", "| Incident | Year | Economic loss (low to high) | Deaths | With lives at $5.0M | Confidence |", "|---|---|---|---|---|---|"]
    for r in sorted((r for r in rows if r["record_type"] != "modelled_scenario" and r["category"] != "natural"), key=lambda r: -fval(r, "economic_central"))[:50]:
        u = "" if r["unit"] == "event" else f" ({r['unit'].replace('_', ' ')})"
        L.append(f"| {r['name']}{u} | {r['year']} | {money(r['economic_central'])} ({money(r['economic_low'])} to {money(r['economic_high'])}) | {int(fval(r, 'deaths_central')):,} | {money(r['total_central'])} | {r['confidence']} |")
    (OUT / "analysis.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
