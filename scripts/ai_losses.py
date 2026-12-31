"""Convert the AI loss table to 2025 US dollars and summarise it.

    python3 scripts/ai_losses.py

Reads data/ai/*.csv. A loss that is also in data/incidents.csv takes its amounts from there. Writes output/ai_losses_2025usd.csv, output/ai_analysis.md and output/ai_analysis.json.
Standard library only.
"""
import json, statistics, sys
from collections import Counter
from common import *
from build import losses
from tail import MIN_FIT, alpha_mle, bootstrap, poisson_ci
from workings import evaluate, functions

AI = DATA / "ai"
LOSS_TYPES = "fraud_theft cyber_intrusion physical_damage wrong_decision faulty_output agent_action service_failure ip_privacy other venture_closure".split()     # venture_closure: a cancelled investment, never counted
ROLES = "cause tool target claimed_only".split()
EVIDENCE = "established reported victim_or_press inferred".split()
MAJORITY = "yes unknown no".split()                  # did more than half of the loss depend on the AI?
TECHNOLOGY = "generative other_machine_learning fixed_rules unknown none".split()
LOSS_EVIDENCE = ["counted", "stand_in", "modelled"]      # counted from the event | a payment used in place of a missing figure | output of an economic model, or our own allowance
AI_UNITS = "event campaign many_cases annual_aggregate".split()
AMOUNT_KINDS = "loss_gross loss_net recovered extra_cost payment claimed attempted write_down market_value programme_total".split()
CLASSES = "loss_amount loss_no_amount payment_only attempt_only none".split()
READS = "aiid_text page pdf snippet".split()
STEPS = [1e5, 1e6, 1e7, 1e8, 1e9, 1e10]
FIRST, LAST = 2023, 2026          # generative AI in general use


def money(x):
    for d, s in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(x) >= d:
            v = x / d
            return f"${v:.0f}{s}" if v >= 99.5 else f"${v:.1f}{s}"
    return f"${x:,.0f}"


def check(L, A, S):
    errs, ids = [], [r["loss_id"] for r in L]
    prices = Prices(load_model()["price_year"])
    errs += [f"{i}: duplicate loss_id" for i, n in Counter(ids).items() if n > 1]
    for r in L:
        for k, al in (("loss_type", LOSS_TYPES), ("technology", TECHNOLOGY), ("ai_role", ROLES), ("ai_evidence", EVIDENCE), ("majority_from_ai", MAJORITY), ("unit", AI_UNITS), ("coverage", ("", "whole", "part")), ("confidence", ("high", "medium", "low"))):
            if r[k] not in al: errs.append(f"{r['loss_id']}: {k}={r[k]!r}")
        v = [num(r[f"loss_{q}"]) for q in ("low", "central", "high")]
        if r["incident_id"] and any(x is not None for x in v): errs.append(f"{r['loss_id']}: amounts belong in components.csv, because the row has an incident_id")
        if r["unit"] == "campaign" and (v[1] is not None or r["incident_id"]) and not r["coverage"]: errs.append(f"{r['loss_id']}: campaign with an amount and no coverage")
        if not r["majority_note"]: errs.append(f"{r['loss_id']}: majority_from_ai without a reason")
        if v[1] is not None:
            if None in v or v != sorted(v): errs.append(f"{r['loss_id']}: loss not low <= central <= high")
            if r["loss_evidence"] not in LOSS_EVIDENCE: errs.append(f"{r['loss_id']}: loss_evidence={r['loss_evidence']!r}")
            if not r["basis"]: errs.append(f"{r['loss_id']}: no basis")
            near = lambda x: abs(x - v[1]) <= 0.02 * v[1]
            if r["calc"]:
                got = evaluate(r["calc"], {}, functions(prices))[0]
                if not near(got): errs.append(f"{r['loss_id']}: formula gives {got:,.0f}, stored {v[1]:,.0f}")
            elif not any(near(num(a[k])) for a in A if a["loss_id"] == r["loss_id"] for k in ("amount_low", "amount", "amount_high") if a[k]):
                errs.append(f"{r['loss_id']}: central loss is neither a published amount nor calculated")
            try: prices.to_target(1.0, r["currency"], r["price_year"])
            except (KeyError, ValueError) as x: errs.append(f"{r['loss_id']}: {x}")
        if r["may_overlap"] and r["may_overlap"] not in ids: errs.append(f"{r['loss_id']}: may_overlap names an unknown loss")
    for a in A:
        if a["loss_id"] not in set(ids): errs.append(f"amount for unknown {a['loss_id']}")
        if a["kind"] not in AMOUNT_KINDS or a["read"] not in READS: errs.append(f"{a['loss_id']}: amount kind or read")
        if not a["quote"] or not a["source"].startswith("http"): errs.append(f"{a['loss_id']}: amount without quote or source")
    linked = {int(x) for r in L for x in r["aiid_ids"].split(";") if x}
    for s in S:
        if s["loss_class"] not in CLASSES: errs.append(f"AIID {s['aiid_id']}: loss_class")
        if s["loss_class"] == "loss_amount" and int(s["aiid_id"]) not in linked: errs.append(f"AIID {s['aiid_id']}: has a loss amount but no row in ai_losses.csv")
    return errs


def ai(r):
    return r["technology"] in ("generative", "other_machine_learning") and r["ai_role"] != "claimed_only"


def single(r):
    """One root cause, with an amount that was counted. A loss of zero is an amount."""
    return r["loss_central_2025usd"] is not None and r["unit"] in ("event", "campaign") and r["loss_evidence"] != "modelled" and r["loss_type"] != "venture_closure"


def counted(r):
    """A single loss in which machine learning or generative AI took part, according to a court, police, the company, a regulator or a technical analysis."""
    return single(r) and ai(r) and r["ai_evidence"] in ("established", "reported")


def summary(R):
    """Counts and tail for a list of converted rows."""
    x = [r["loss_central_2025usd"] for r in R]
    out = {"n": len(x), "total": sum(x), "at_least": {str(int(t)): sum(v >= t for v in x) for t in STEPS}}
    s = sorted(x, reverse=True)
    if s: out["share_of_largest"], out["share_of_top_10"] = s[0] / sum(s), sum(s[:10]) / sum(s)
    if x: out["median"], out["society_total"] = statistics.median(x), sum(r["society_central_2025usd"] or 0 for r in R)
    out["tail"] = []
    for u in (1e6, 3e6, 1e7, 3e7):
        t = alpha_mle(x, u)
        if t and t["n"] >= MIN_FIT: out["tail"].append({"above": u, "n": t["n"], "alpha": t["alpha"], "boot_90": bootstrap(x, u)})
    return out


def main():
    L, A, S = (read_csv(AI / f) for f in ("ai_losses.csv", "ai_loss_amounts.csv", "aiid_screen.csv"))
    errs = check(L, A, S)
    if errs: print("\n".join(errs[:60])); sys.exit(1)
    P = Prices(load_model()["price_year"]); rows = []; Q = ("low", "central", "high")
    main_table = {r["id"]: r for r in losses(read_csv(DATA / "incidents.csv"), read_csv(DATA / "components.csv"))}
    for r in L:
        m = main_table[r["incident_id"]] if r["incident_id"] else None
        if m: v, soc = {q: m[f"economic_{q}"] for q in Q}, m["society_central"]
        else:
            v = {q: P.to_target(num(r[f"loss_{q}"]), r["currency"], r["price_year"]) if r["loss_central"] else None for q in Q}
            soc = v["central"] * num(r["society_share"]) if v["central"] is not None and r["society_share"] else None
        rows.append({**{k: r[k] for k in ("loss_id", "aiid_ids", "incident_id", "name", "date", "country", "loss_type", "technology", "ai_role", "ai_evidence", "majority_from_ai", "unit", "coverage", "loss_evidence", "confidence", "may_overlap", "deaths", "serious_injuries")},
                     "year": int(r["date"][:4]), **{f"loss_{q}_2025usd": v[q] for q in Q}, "society_central_2025usd": soc})
    rows.sort(key=lambda r: -(r["loss_central_2025usd"] or 0))
    write_csv(OUT / "ai_losses_2025usd.csv", [{k: round(v) if isinstance(v, float) else v for k, v in r.items()} for r in rows])

    M = [r for r in rows if single(r)]
    real = [r for r in M if counted(r)]
    left_out = {k: summary(v) for k, v in {
        "AI use only suspected": [r for r in M if ai(r) and r["ai_evidence"] == "inferred"],
        "only a victim or the press says that AI was used": [r for r in M if ai(r) and r["ai_evidence"] == "victim_or_press"],
        "fixed rules, or type of system not known": [r for r in M if r["ai_role"] != "claimed_only" and r["technology"] in ("fixed_rules", "unknown")],
        "AI only claimed, or irrelevant": [r for r in M if r["ai_role"] == "claimed_only" or r["technology"] == "none"],
        "cancelled AI investments": [r for r in rows if r["loss_central_2025usd"] and r["loss_type"] == "venture_closure"],
        "sums of unrelated cases and yearly totals": [r for r in rows if r["loss_central_2025usd"] and r["unit"] in ("many_cases", "annual_aggregate") and r["loss_evidence"] != "modelled"],
        "modelled, not counted": [r for r in rows if r["loss_central_2025usd"] and r["loss_evidence"] == "modelled"]}.items()}
    win = [r for r in real if FIRST <= r["year"] <= LAST]
    R = {"screened": len(S), "classes": Counter(s["loss_class"] for s in S), "rows": len(rows), "measured": len(M), "left_out": left_out, "all_real_ai": summary(real), "generative": summary([r for r in real if r["technology"] == "generative"]),
         "window": [FIRST, LAST], "window_all": summary(win),
         "by_role": {k: summary([r for r in real if r["ai_role"] == k]) for k in ROLES[:3]},
         "by_type": {k: summary([r for r in real if r["loss_type"] == k]) for k in LOSS_TYPES if any(r["loss_type"] == k for r in real)},
         "by_evidence": {k: summary([r for r in real if r["ai_evidence"] == k]) for k in EVIDENCE[:2]},
         "by_majority": {k: summary([r for r in real if r["majority_from_ai"] == k]) for k in MAJORITY},
         "without_overlap": summary([r for r in real if not r["may_overlap"]]), "fraud_without_overlap": summary([r for r in real if r["loss_type"] == "fraud_theft" and not r["may_overlap"]]),
         "whole": summary([r for r in real if r["coverage"] != "part"]),
         "generative_majority": summary([r for r in real if r["technology"] == "generative" and r["majority_from_ai"] == "yes"]),
         "by_year": {y: summary([r for r in real if r["year"] == y]) for y in range(2015, LAST + 1)}}
    (OUT / "ai_analysis.json").write_text(json.dumps(R, indent=1) + "\n")

    T = ["# AI losses: analysis", "", "Generated by `scripts/ai_losses.py` from `data/ai/`. 2025 US dollars, central estimate, loss to those harmed, no price on lives. Counts cover single incidents and campaigns by one operator, where a court, the police, a regulator, the company or a technical analysis says that machine learning or generative AI was involved.", "",
         "## AI Incident Database entries, by what is known about money", "", "| Class | Incidents | Share |", "|---|---|---|"]
    names = {"loss_amount": "Somebody lost money and the amount is known", "loss_no_amount": "Somebody lost money or property, no amount reported", "payment_only": "Only a fine, settlement, verdict, refund or claim",
             "attempt_only": "An attempt that failed", "none": "No money loss reported"}
    for k in CLASSES: T.append(f"| {names[k]} | {R['classes'][k]:,} | {R['classes'][k] / len(S):.0%} |")
    head = "| | Losses with an amount | Total | $100K or more | $1M | $10M | $100M | $1B |"; bar = "|---|---|---|---|---|---|---|---|"
    line = lambda n, s: f"| {n} | {s['n']} | {money(s['total'])} | " + " | ".join(str(s["at_least"][str(int(t))]) for t in STEPS[:5]) + " |"
    T += ["", "## Losses by size", "", head, bar, line("All", R["all_real_ai"]), line("Of these, generative AI", R["generative"]), line(f"Of these, started {FIRST}-{LAST}", R["window_all"]),
          line("Of these, generative AI, and more than half of the loss depended on it", R["generative_majority"]), line("Without campaigns of which only some victims are known", R["whole"]), line("Without a loss that may repeat part of another", R["without_overlap"]),
          "", "Left out of every count in this file:", "", head, bar] + [line(k[0].upper() + k[1:], v) for k, v in R["left_out"].items()]
    for title, key, nm in (("What the AI did", "by_role", {"cause": "AI's own error or action", "tool": "People used AI", "target": "The AI system was attacked"}),
                           ("Kind of loss", "by_type", {}), ("Evidence that AI was involved", "by_evidence", {}),
                           ("Did more than half of the loss depend on the AI?", "by_majority", {})):
        T += ["", f"## {title}", "", head, bar] + [line(nm.get(k, k.replace("_", " ")), v) for k, v in R[key].items()]
    pair = [(r["name"], next(q["name"] for q in rows if q["loss_id"] == r["may_overlap"]), r["loss_central_2025usd"]) for r in real if r["may_overlap"]]
    T += ["", "## Possible double counting", ""] + [f"\"{a}\" ({money(x)}) may share claims with \"{b}\". The sources do not say. Without it, fraud and theft add up to {money(R['fraud_without_overlap']['total'])} and not {money(R['by_type']['fraud_theft']['total'])}." for a, b, x in pair]
    T += ["", "## By start year", "", head, bar] + [line(y, v) for y, v in R["by_year"].items() if v["n"]]
    T += ["", "## Tail shape", "", "alpha is the Pareto exponent: a loss at least ten times larger is 10^alpha times rarer.", "", "| Population | Above | n | alpha (90% bootstrap) |", "|---|---|---|---|"]
    for n, s in (("All", R["all_real_ai"]), (f"Started {FIRST}-{LAST}", R["window_all"]), ("People used AI", R["by_role"]["tool"]), ("AI's own error or action", R["by_role"]["cause"])):
        for t in s["tail"]: T.append(f"| {n} | {money(t['above'])} | {t['n']} | {t['alpha']:.2f} ({t['boot_90'][0]:.2f} to {t['boot_90'][1]:.2f}) |")
    T += ["", "## Largest losses", "", "Everything with an amount, including what is left out of the counts.", "", "| Loss | Start | AIID | Loss to those harmed (low to high) | System | AI role | Evidence of AI | More than half from AI? |", "|---|---|---|---|---|---|---|---|"]
    link = lambda r: ", ".join(f"[{i}](https://incidentdatabase.ai/cite/{i})" for i in r["aiid_ids"].split(";")[:3] if i) or "not listed"
    for r in [r for r in rows if r["loss_central_2025usd"]][:40]:
        u = "" if r["unit"] in ("event", "campaign") else f" ({r['unit'].replace('_', ' ')})"
        if r["loss_evidence"] == "modelled": u += " (modelled)"
        T.append(f"| {r['name']}{u} | {r['date']} | {link(r)} | {money(r['loss_central_2025usd'])} ({money(r['loss_low_2025usd'])} to {money(r['loss_high_2025usd'])}) | {r['technology'].replace('_', ' ')} | {r['ai_role'].replace('_', ' ')} | {r['ai_evidence']} | {r['majority_from_ai']} |")
    (OUT / "ai_analysis.md").write_text("\n".join(T) + "\n")
    print(f"{len(rows)} rows, {len(M)} single losses with an amount, {len(A)} published amounts, {len(S)} AIID incidents screened, 0 problems")


if __name__ == "__main__":
    main()
