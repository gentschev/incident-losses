"""Compute every total from the source tables and the cost model.

    python3 scripts/build.py

Writes output/incident_losses.csv (one row per incident, 2025 USD), output/reconciliation.csv
(our totals against each external estimate) and output/incidents.sqlite (all tables, for queries).
"""
import sqlite3
from common import *

M = load_model()
P = Prices(M["price_year"])
Q = ("low", "central", "high")
BESIDE = ("induced_response", "death_injury_compensation")       # recorded with an incident but not part of its loss


def losses(inc, comp):
    by = {}
    for c in comp:
        by.setdefault(c["incident_id"], []).append(c)
    rows = []
    for r in inc:
        eco = dict.fromkeys(Q, 0.0)
        comp_paid = dict.fromkeys(Q, 0.0)      # payments for deaths and injuries: shown beside the loss, never in it
        induced = dict.fromkeys(Q, 0.0)        # groundings, shutdowns, retrofits: reported beside the loss
        parts = {}
        resource = 0.0
        for c in by.get(r["id"], []):
            for q in Q:
                v = P.to_target(num(c[q]), c["currency"], c["price_year"])
                if c["component"] in BESIDE:
                    (induced if c["component"] == "induced_response" else comp_paid)[q] += v
                    continue
                eco[q] += v
                if q == "central":
                    resource += v if c.get("nature", "resource") == "resource" else 0.0
                    parts[c["component"]] = parts.get(c["component"], 0) + v
        ly = num(r["life_years_per_death"]) or M["life"]["healthy_life_years_per_death"]
        d = {q: num(r[f"deaths_{q}"]) for q in Q}
        d = {q: d[q] if d[q] is not None else (d["central"] or 0) for q in Q}
        s = {q: num(r[f"serious_injuries_{q}"]) for q in Q}
        s = {q: s[q] if s[q] is not None else (s["central"] or 0) for q in Q}
        life = {q: d[q] * ly * M["life"]["value_per_life_year"][q] for q in Q}
        inj = {q: s[q] * M["injury"]["value_per_serious_injury"][q] for q in Q}
        year = int(r["start_date"][:4])
        tot = {q: eco[q] + life[q] + inj[q] for q in Q}
        measured = any(c["component"] not in BESIDE for c in by.get(r["id"], []))
        priced = measured or d["high"] or s["high"]
        g = P.scale_to_world_gdp(eco["central"], year) if eco["central"] else None
        # same cost in lives priced at each setting, central counts: isolates the effect of the price
        at = lambda q: eco["central"] + d["central"] * ly * M["life"]["value_per_life_year"][q] + \
            s["central"] * M["injury"]["value_per_serious_injury"][q]
        lo, hi = at("low"), at("high")
        if not measured: eco = dict.fromkeys(Q); resource = None          # blank means nobody has a figure, not zero
        if not priced: tot = dict.fromkeys(Q); lo = hi = None
        rows.append({
            "id": r["id"], "name": r["name"], "category": r["category"], "cause": r["cause"], "unit": r["unit"],
            "record_type": r["record_type"], "year": year, "confidence": r["confidence"],
            "economic_low": eco["low"], "economic_central": eco["central"], "economic_high": eco["high"],
            "deaths_central": d["central"], "serious_injuries_central": s["central"], "life_years_per_death": ly,
            "life_and_injury_central": life["central"] + inj["central"],
            "total_low": tot["low"], "total_central": tot["central"], "total_high": tot["high"],
            "total_lives_at_low_value": lo, "total_lives_at_high_value": hi,
            "induced_response_low": induced["low"], "induced_response_central": induced["central"], "induced_response_high": induced["high"],
            "death_injury_compensation_low": comp_paid["low"], "death_injury_compensation_central": comp_paid["central"], "death_injury_compensation_high": comp_paid["high"],
            "economic_central_scaled_to_2025_world_gdp": g,
            "resource_loss_central": resource,
            "largest_component": max(parts, key=parts.get) if parts and max(parts.values()) > 0 else "",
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
            "includes_mortality_value": e["includes_mortality_value"],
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
    if (DATA / "mitigation_programs.csv").exists():
        tables["mitigation_programs"] = read_csv(DATA / "mitigation_programs.csv")
    for f in sorted((DATA / "ai").glob("*.csv")):
        tables[f.stem] = read_csv(f)
    for name, rows in tables.items():
        cols = list(rows[0])
        numeric = {c for c in cols if all(_isnum(r[c]) for r in rows) and any(r[c] not in ("", None) for r in rows)}
        con.execute(f"create table {name} ({', '.join(f'{c} {'real' if c in numeric else 'text'}' for c in cols)})")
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
