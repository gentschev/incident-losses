"""Compute every total from the source tables and the cost model.

    python3 scripts/build.py

Writes output/incident_losses.csv (one row per incident, 2025 USD), output/reconciliation.csv
(our totals against each external estimate) and output/incidents.sqlite (all tables, for queries).
"""
import sqlite3
from common import *
from workings import BESIDE

M = load_model()
P = Prices(M["price_year"])
Q = ("low", "central", "high")


def losses(inc, comp):
    by = {}
    for c in comp:
        by.setdefault(c["incident_id"], []).append(c)
    rows = []
    for r in inc:
        eco, soc = dict.fromkeys(Q, 0.0), dict.fromkeys(Q, 0.0)          # loss to those harmed; the part that is a loss to society
        beside = {b: dict.fromkeys(Q) for b in BESIDE}
        parts, missing, taken, measured, whole = {}, [], 0.0, False, True
        for c in by.get(r["id"], []):
            name = c["component"]
            v = {q: P.to_target(num(c[q]), c["currency"], c["price_year"]) for q in Q}
            if v["central"] is None:                                     # the cost exists and nobody has measured it
                if name not in BESIDE: missing.append(name)
                continue
            if name in BESIDE:
                beside[name] = {q: (beside[name][q] or 0.0) + v[q] for q in Q}
                continue
            measured = True
            share = num(c["society_share"])
            if share is None: missing.append(f"society share of {name}"); whole = False   # the society figure is then a minimum
            for q in Q:
                eco[q] += v[q]
                soc[q] += v[q] * (share or 0.0)
            if c["nature"] == "taken": taken += v["central"]
            parts[name] = parts.get(name, 0) + v["central"]
        ly = num(r["life_years_per_death"]) or M["life"]["healthy_life_years_per_death"]
        d, s = ({q: num(r[f"{f}_{q}"]) if num(r[f"{f}_{q}"]) is not None else num(r[f"{f}_central"]) for q in Q} for f in ("deaths", "serious_injuries"))
        lives = lambda count, price: (d[count] or 0) * ly * M["life"]["value_per_life_year"][price] + (s[count] or 0) * M["injury"]["value_per_serious_injury"][price]
        year = int(r["start_date"][:4])
        tot = {q: eco[q] + lives(q, q) for q in Q}
        priced = measured or d["high"] or s["high"]
        lo, hi = eco["central"] + lives("central", "low"), eco["central"] + lives("central", "high")   # central counts, so only the price of a life differs
        g = P.scale_to_world_gdp(eco["central"], year) if eco["central"] else None
        both = soc["central"] + lives("central", "central")
        welfare = soc["central"] + taken
        if not measured: eco = dict.fromkeys(Q); soc = dict.fromkeys(Q); welfare = None                 # blank means nobody has a figure, not zero
        if not priced: tot = dict.fromkeys(Q); lo = hi = both = None
        rows.append({
            "id": r["id"], "name": r["name"], "category": r["category"], "cause": r["cause"], "natural_trigger": r.get("natural_trigger", ""), "unit": r["unit"],
            "record_type": r["record_type"], "year": year, "confidence": r["confidence"],
            **{f"economic_{q}": eco[q] for q in Q}, **{f"society_{q}": soc[q] for q in Q}, "welfare_central": welfare,
            "society_complete": "" if not measured else "true" if whole else "false",
            "deaths_central": d["central"], "serious_injuries_central": s["central"], "life_years_per_death": ly,
            "lives_complete": "true" if d["central"] is not None and s["central"] is not None else "false",
            "life_and_injury_central": lives("central", "central"),
            **{f"total_{q}": tot[q] for q in Q}, "society_total_central": both,
            "total_lives_at_low_value": lo, "total_lives_at_high_value": hi,
            **{f"{b}_{q}": beside[b][q] for b in BESIDE for q in Q},
            "economic_central_scaled_to_2025_world_gdp": g,
            "largest_component": max(parts, key=parts.get) if parts and max(parts.values()) > 0 else "",
            "missing_parts": "; ".join(dict.fromkeys(missing)),
        })
    return rows


def reconcile(inc, est, tot):
    t = {r["id"]: r for r in tot}
    out = []
    for e in est:
        r = t[e["incident_id"]]
        amt = num(e["amount"])
        if amt is None:
            lo, hi = num(e["amount_low"]), num(e["amount_high"])
            amt = (lo * hi) ** 0.5 if lo and hi else lo
        real = P.to_target(amt, e["currency"], e["price_year"])
        ours = r["economic_central"]
        out.append({
            "incident_id": e["incident_id"], "source_name": e["source_name"], "kind": e["kind"],
            "external_2025usd": real, "our_economic_2025usd": ours, "our_total_2025usd": r["total_central"],
            "external_over_our_economic": real / ours if ours else None,
            "independent": e.get("independent", ""), "includes_mortality_value": e["includes_mortality_value"],
            "stated_value_per_death": e["mortality_value_per_death"],
        })
    return out


def rnd(rows):
    for r in rows:
        for k, v in r.items():
            if isinstance(v, float):
                r[k] = int(round(v)) if abs(v) >= 1000 or v == int(v) else round(v, 3)
    return rows


def main():
    inc, est, comp = (read_csv(DATA / f) for f in ("incidents.csv", "external_estimates.csv", "components.csv"))
    tot = losses(inc, comp)
    rec = reconcile(inc, est, tot)
    rnd(tot); rnd(rec)
    tot.sort(key=lambda r: -(r["total_central"] or 0))
    write_csv(OUT / "incident_losses.csv", tot)
    write_csv(OUT / "reconciliation.csv", rec)
    db = OUT / "incidents.sqlite"
    db.unlink(missing_ok=True)
    con = sqlite3.connect(db)
    tables = {"incidents": inc, "external_estimates": est, "components": comp, "losses": tot, "reconciliation": rec}
    for extra in ("mitigation_programs", "scope_tests", "inputs", "judgements"):
        if (DATA / f"{extra}.csv").exists(): tables[extra] = read_csv(DATA / f"{extra}.csv")
    for f in sorted((DATA / "ai").glob("*.csv")):
        tables[f.stem] = read_csv(f)
    for name, rows in tables.items():
        cols = list(rows[0])
        numeric = {c for c in cols if all(_isnum(r[c]) for r in rows) and any(r[c] not in ("", None) for r in rows)}
        spec = ", ".join(c + (" real" if c in numeric else " text") for c in cols)
        con.execute(f"create table {name} ({spec})")
        con.executemany(f"insert into {name} values ({','.join('?' * len(cols))})",
                        [[None if r[c] == "" else r[c] for c in cols] for r in rows])
    con.commit(); con.close()
    loss = [r for r in tot if r["record_type"] == "loss"]
    print(f"{len(tot)} records, {len(loss)} realised losses, {sum((r['economic_central'] or 0) >= 1e9 for r in loss)} at $1B or more")


def _isnum(v):
    if v in ("", None): return True
    try: float(v); return True
    except ValueError: return False


if __name__ == "__main__":
    main()
