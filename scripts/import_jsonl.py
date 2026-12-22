"""Add research records (JSON Lines) to the CSV tables. Existing incident ids are left alone
unless --replace is given, which swaps in the new version with all its estimates and components.

    python3 scripts/import_jsonl.py [--replace] new_records.jsonl [more.jsonl ...]

One JSON object per line: the fields of incidents.csv at the top level, `deaths` and
`serious_injuries` as {low, central, high, basis}, and `estimates` and `components` as lists.
See docs/schema.md.
"""
import json, sys
from common import *

INC = ("id name category subcategory unit start_date end_date place cause natural_trigger record_type summary "
       "deaths_low deaths_central deaths_high deaths_basis life_years_per_death "
       "serious_injuries_low serious_injuries_central serious_injuries_high serious_injuries_basis "
       "confidence ai_relevance notes").split()
EST = ("incident_id source_name source_type published_year kind amount_low amount amount_high currency price_year "
       "scope_note independent includes_mortality_value mortality_value_per_death quote read url").split()
COM = "incident_id component nature society_share origin low central high currency price_year basis".split()


def clean(v):
    if v is None: return ""
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, float) and v.is_integer(): return str(int(v))
    if isinstance(v, str): return " ".join(v.split())
    return v


def flatten(r):
    row = {k: r.get(k) for k in INC}
    for f in ("deaths", "serious_injuries"):
        d = r.get(f) or {}
        for q in ("low", "central", "high", "basis"):
            row[f"{f}_{q}"] = d.get(q)
    if not row["unit"]:
        row["unit"] = "annual_aggregate" if "aggregate" in str(r.get("subcategory", "")).lower() else "event"
    est = [{"incident_id": r["id"], **e} for e in r.get("estimates", [])]
    com = [{"incident_id": r["id"], **c} for c in r.get("components", [])]      # nature, society_share and origin must be given: validate.py checks
    return row, est, com


def load(name):
    p = DATA / name
    return read_csv(p) if p.exists() else []


def main(paths, replace=False):
    inc, est, com = load("incidents.csv"), load("external_estimates.csv"), load("components.csv")
    have, added = {r["id"] for r in inc}, 0
    for p in paths:
        for line in open(p, encoding="utf8"):
            if not line.strip(): continue
            r = json.loads(line)
            if r["id"] in have and replace:
                inc = [x for x in inc if x["id"] != r["id"]]
                est, com = ([x for x in t if x["incident_id"] != r["id"]] for t in (est, com))
            elif r["id"] in have:
                print("already present, skipped:", r["id"]); continue
            a, b, c = flatten(r)
            inc.append(a); est += b; com += c; have.add(r["id"]); added += 1
    order = {c: i for i, c in enumerate(CATEGORIES)}
    inc.sort(key=lambda r: (order.get(r["category"], 99), str(r["start_date"]), r["id"]))
    pos = {r["id"]: i for i, r in enumerate(inc)}
    est.sort(key=lambda e: pos[e["incident_id"]]); com.sort(key=lambda e: pos[e["incident_id"]])
    for rows, fields, name in ((inc, INC, "incidents.csv"), (est, EST, "external_estimates.csv"), (com, COM, "components.csv")):
        write_csv(DATA / name, [{k: clean(r.get(k)) for k in fields} for r in rows], fields)
    print(f"added or replaced {added}; now {len(inc)} incidents, {len(est)} estimates, {len(com)} components")


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if a != "--replace"], "--replace" in sys.argv)
