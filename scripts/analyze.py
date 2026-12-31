"""How losses are distributed: counts and rates by size, tail shape, and what moves the answer.

    python3 scripts/build.py && python3 scripts/analyze.py

Writes output/analysis.json and output/analysis.md. Standard library only.
"""
import json, math, statistics
from collections import Counter
from common import *
from build import BESIDE, P, losses
from tail import MIN_FIT, alpha_mle, bootstrap, poisson_ci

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


def counted(rows, first=FIRST, last=LAST, groups=HUMAN, units=("event",)):
    """Realised losses from single events. Scenarios and yearly totals are not incidents, and a harm that ran for years has no one date to count it by."""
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
        if r and r["n"] >= MIN_FIT:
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


def scope_tests():
    """data/scope_tests.csv: the totals recomputed with one disputed choice changed, then with all of them. name -> records."""
    inc, comp, tests = (read_csv(DATA / f) for f in ("incidents.csv", "components.csv", "scope_tests.csv"))
    out = {}
    for name in [*dict.fromkeys(t["test"] for t in tests), "All of these together"]:
        i2, c2 = [dict(r) for r in inc], [dict(c) for c in comp]
        for t in tests:
            if t["test"] != name and not name.startswith("All"): continue
            if t["start_year"]: next(r for r in i2 if r["id"] == t["incident_id"])["start_date"] = t["start_year"]
            else:
                c = next(c for c in c2 if (c["incident_id"], c["label"]) == (t["incident_id"], t["label"]))
                c["central"] = t["replace_with"]
        out[name] = counted(losses(i2, c2), groups=("accidents_attacks", "misconduct_products"))
    return out


def sensitivity(rows, programmes):
    """The first two groups under other choices: name -> (records, column)."""
    c = "economic_central"
    return {
        "Main result: loss to those harmed": (rows, c),
        "Loss to society": (rows, "society_central"),
        "Loss to society plus money taken": (rows, "welfare_central"),
        "Every component at its low value": (rows, "economic_low"),
        "Every component at its high value": (rows, "economic_high"),
        "Harms of one cause that ran for years added": (rows + programmes, c),
        "Scaled to the size of the world economy in 2025": (rows, "economic_central_scaled_to_2025_world_gdp"),
        "Without failures that weather or an earthquake set off or drove": ([r for r in rows if r["natural_trigger"] != "true"], c),
        **{k: (v, c) for k, v in scope_tests().items()},
        "With lives at $2.1M per average adult death": (rows, "total_lives_at_low_value"),
        "With lives at $5.0M": (rows, "total_central"),
        "With lives at $14.2M": (rows, "total_lives_at_high_value"),
    }


def published_by_incident():
    """Published total over ours, one ratio per incident (geometric mean). Independent: the two share no source, judged one by one."""
    by = {"No source in common": {}, "Source shared, or not checked": {}}
    names = list(by)
    for r in read_csv(OUT / "reconciliation.csv"):
        x = num(r["external_over_our_economic"])
        if r["kind"] == "total_economic" and x and r["includes_mortality_value"] != "true":
            by[names[r["independent"] != "true"]].setdefault(r["incident_id"], []).append(x)
    first = by[names[0]]
    return {k: {i: math.exp(sum(map(math.log, v)) / len(v)) for i, v in q.items() if q is first or i not in first} for k, q in by.items()}


def published_vs_ours():
    out = {}
    for name, by in published_by_incident().items():
        q = sorted(by.values())
        if q: out[name] = {"n": len(q), "median": statistics.median(q), "share_above_2": sum(x > 2 for x in q) / len(q), "above_10": sum(x > 10 for x in q), "share_below_half": sum(x < .5 for x in q) / len(q)}
    return out


def money(x):
    x = float(x)
    for d, s in ((1e12, "T"), (1e9, "B"), (1e6, "M")):
        if abs(x) >= d:
            v = x / d
            return f"${v:.0f}{s}" if v >= 100 else f"${v:.1f}{s}"
    return f"${x:,.0f}"


def society(r): return ("at least " if r["society_complete"] == "false" else "") + money(r["society_central"])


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
        "with_programmes": counted(rows, units=("event", "programme")),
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
    R["society"] = {k: {"counts": counts(v, "society_central"), "tail": tail(v, "society_central", (B, 10 * B))} for k, v in sets.items()}
    R["sensitivity"] = {n: {"counts": counts(q, k), "tail": tail(q, k, (B, 10 * B))} for n, (q, k) in sensitivity(sets["accidents_attacks_misconduct_products"], counted(rows, groups=("accidents_attacks", "misconduct_products"), units=("programme",))).items()}
    first_two = sets["accidents_attacks_misconduct_products"]
    unmeasured = lambda r: any(p and not p.startswith("society share") for p in r["missing_parts"].split("; "))
    # with a cost that nobody measured, a record just below a threshold may belong above it
    R["incomplete"] = [{"at_least": t, "below_with_missing_parts": sum(t * 2 / 3 <= fval(r, "economic_central") < t and unmeasured(r) for r in first_two),
                        "above_only_centrally": sum(fval(r, "economic_low") < t <= fval(r, "economic_central") for r in first_two),
                        "above_in_high_case": sum(fval(r, "economic_central") < t <= fval(r, "economic_high") for r in first_two)} for t in THR[:3]]
    R["published_vs_ours"] = published_vs_ours()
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
    macro = [r for r in sets["all_human_and_disease"] if r["largest_component"] == "output_loss" and fval(r, "economic_central") >= 1000 * B]
    s3 = sorted((fval(r, "economic_central") for r in sets["all_human_and_disease"] if r not in macro), reverse=True)
    R["concentration_without_macro"] = {"left_out": [r["name"] for r in macro], "total": sum(s3), "top1": s3[0] / sum(s3), "top5": sum(s3[:5]) / sum(s3), "top10": sum(s3[:10]) / sum(s3), "n": len(s3)}
    R["by_decade"] = {f"{a}-{b}": counts(counted(rows, a, b), years=b - a + 1) for a, b in ((2000, 2008), (2009, 2017), (2018, 2025))}
    R["confidence"] = Counter(r["confidence"] for r in sets["all_human_and_disease"] if fval(r, "economic_central") >= B)
    (OUT / "analysis.json").write_text(json.dumps(R, indent=1) + "\n")

    L = ["# Analysis", "", f"Generated by `scripts/analyze.py`. 2025 US dollars. Loss to those harmed, without a price on lives, unless stated (see docs/method.md). "
         f"Recorded single events starting {FIRST}-{LAST}; harms that ran for years, yearly totals and scenarios left out. Incidents nobody wrote about in money terms are missing, which makes the counts too low. Single estimates can be wrong in either direction.", ""]
    L += ["## Incidents by size", "", "| Population | ≥ $1B | ≥ $10B | ≥ $100B | ≥ $1T |", "|---|---|---|---|---|"]
    names = {"all_human_and_disease": "All except natural hazards", **{g: LABEL[g] for g in HUMAN},
             "accidents_attacks_misconduct_products": "First two groups together", "with_programmes": "All except natural hazards, harms that ran for years added"}
    for k, n in names.items():
        L.append(f"| {n} | " + " | ".join(f"{c['n']} ({c['per_year']:.2g}/yr)" for c in R["counts"][k]) + " |")
    L.append(f"| All except natural hazards, since {WIDE} | n/a | " + " | ".join(f"{c['n']} ({c['per_year']:.2g}/yr)" for c in R["counts_since_1970"][1:]) + " |")
    L += ["", "The same incidents by loss to society, which leaves out what somebody else gained:", "", "| Population | ≥ $1B | ≥ $10B | ≥ $100B | ≥ $1T |", "|---|---|---|---|---|"]
    for k, n in names.items(): L.append(f"| {n} | " + " | ".join(f"{c['n']} ({c['per_year']:.2g}/yr)" for c in R["society"][k]["counts"]) + " |")
    L += ["", "## What moves the answer", "", "First two groups together.", "", "| Choice | ≥ $1B | ≥ $10B | ≥ $100B | alpha above $1B | alpha above $10B |", "|---|---|---|---|---|---|"]
    for n, v in R["sensitivity"].items():
        L.append(f"| {n} | " + " | ".join(str(c["n"]) for c in v["counts"][:3]) + " | " + " | ".join(f"{t['alpha']:.2f}" for t in v["tail"]) + " |")
    L += ["", "How firm the counts are:", "", "| Threshold | In, but the low estimate is below | Out, but the high estimate is above | Out, within a third of the threshold, and with a cost nobody measured |", "|---|---|---|---|"]
    L += [f"| {money(q['at_least'])} | {q['above_only_centrally']} | {q['above_in_high_case']} | {q['below_with_missing_parts']} |" for q in R["incomplete"]]
    L += ["", "## Harms of one cause that ran for years", "", "Not in the counts and fits, because they have no one date and their dates mean different things: the start of the harm, a recall or the first lawsuits. $1B or more, all years.", "",
          "| Harm | Dated | Loss to those harmed (low to high) | Loss to society |", "|---|---|---|---|"]
    for r in sorted((r for r in rows if r["unit"] == "programme" and r["record_type"] == "loss" and fval(r, "economic_central") >= B), key=lambda r: -fval(r, "economic_central")):
        L.append(f"| {r['name']}{'*' if r['missing_parts'] else ''} | {r['year']} | {money(r['economic_central'])} ({money(r['economic_low'])} to {money(r['economic_high'])}) | {society(r)} |")
    L += ["", "## Tail shape", "", f"A rough description of the losses we found, not a forecast. alpha is the Pareto exponent: a loss at least ten times larger is 10^alpha times rarer. xi = 1/alpha. The interval covers chance alone, not incidents that were never found or errors in the estimates. No fit is shown for fewer than {MIN_FIT} losses.", "",
          "| Population | Above | n | alpha (90% bootstrap) | xi |", "|---|---|---|---|---|"]
    for k, n in names.items():
        for t in R["tail"][k]:
            lo, hi = t["boot_90"]
            L.append(f"| {n} | {money(t['above'])} | {t['n']} | {t['alpha']:.2f} ({lo:.2f} to {hi:.2f}) | {t['xi']:.2f} |")
    L += ["", "## Yearly totals", "", "Losses of all incidents that started in the same year, added up. Smaller incidents are missing.", "",
          "| Population | Median year | Mean year | Largest year | Years ≥ $10B | ≥ $50B | ≥ $100B | ≥ $1T |", "|---|---|---|---|---|---|---|---|"]
    for k, a in R["annual_totals"].items():
        q = a["share_of_years"]
        L.append(f"| {names[k]} | {money(a['median'])} | {money(a['mean'])} | {money(a['largest'])} | " + " | ".join(f"{q[x]:.0%}" for x in ("ge_10b", "ge_50b", "ge_100b", "ge_1000b")) + " |")
    L += ["", "## Effect of the value put on a life", "", "All except natural hazards.", "", "| Setting | ≥ $1B | ≥ $10B | ≥ $100B | ≥ $1T | alpha above $1B |", "|---|---|---|---|---|---|"]
    lab = {"economic_central": "Lives not priced", "total_lives_at_low_value": "$2.1M per average adult death", "total_central": "$5.0M", "total_lives_at_high_value": "$14.2M"}
    for k, n in lab.items():
        q = R["price_of_life"][k]
        L.append(f"| {n} | " + " | ".join(str(c["n"]) for c in q["counts"]) + f" | {q['tail'][0]['alpha']:.2f} |")
    L += ["", "## By category", "", "| Category | Records | ≥ $1B | ≥ $10B | ≥ $100B | Largest |", "|---|---|---|---|---|---|"]
    for c, v in R["by_category"].items():
        L.append(f"| {c} | {v['n']} | {v['ge_1b']} | {v['ge_10b']} | {v['ge_100b']} | {v['largest']} ({money(v['largest_usd'])}) |")
    L += ["", "## Published totals against ours", "", "One ratio per incident (published total over our loss to those harmed). Published totals that price lives are left out.", "", "| | Incidents | Median ratio | Published more than twice ours | More than ten times | Less than half |", "|---|---|---|---|---|---|"]
    L += [f"| {k[0].upper() + k[1:]} | {v['n']} | {v['median']:.2f} | {v['share_above_2']:.0%} | {v['above_10']} | {v['share_below_half']:.0%} |" for k, v in R["published_vs_ours"].items()]
    L += ["", "## Largest incidents in the set (all years)", "", "| Incident | Year | Loss to those harmed (low to high) | Loss to society | Deaths | Harmed, with lives at $5.0M | Confidence |", "|---|---|---|---|---|---|---|"]
    for r in sorted((r for r in rows if r["record_type"] != "modelled_scenario" and r["category"] != "natural"), key=lambda r: -fval(r, "economic_central"))[:60]:
        u = "" if r["unit"] == "event" else f" ({r['unit'].replace('_', ' ')})"
        dead = f"{int(float(r['deaths_central'])):,}" if r["deaths_central"] else "unknown"
        L.append(f"| {r['name']}{u}{'*' if r['missing_parts'] else ''} | {r['year']} | {money(r['economic_central'])} ({money(r['economic_low'])} to {money(r['economic_high'])}) | {society(r)} | {dead} | {money(r['total_central'])} | {r['confidence']} |")
    L += ["", "\\* Part of the cost is known to exist and has not been measured; see `missing_parts` in `incident_losses.csv`."]
    (OUT / "analysis.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
