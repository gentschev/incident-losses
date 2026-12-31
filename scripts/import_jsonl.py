"""Add research records (JSON Lines) to the CSV tables. Existing incident ids are left alone
unless --replace is given, which swaps in the new version with all its estimates and components.

    python3 scripts/import_jsonl.py [--replace] new_records.jsonl [more.jsonl ...]

One JSON object per line: the fields of incidents.csv at the top level, `deaths` and
`serious_injuries` as {low, central, high, basis}, and `estimates`, `components`, `inputs` and
`judgements` as lists.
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
COM = "incident_id component label nature society_share origin low central high currency price_year calc_low calc_central calc_high basis".split()
INP = "incident_id name value unit kind source url quote read note".split()
JUD = "incident_id label decision reason alternative alternative_calc alternative_also alternative_counted disputed".split()


LISTS = {"estimates": ("external_estimates.csv", EST), "components": ("components.csv", COM), "inputs": ("inputs.csv", INP), "judgements": ("judgements.csv", JUD)}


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
    return row, {name: [{"incident_id": r["id"], **x} for x in r.get(key, [])] for key, (name, _) in LISTS.items()}      # validate.py checks what must be given


def load(name):
    p = DATA / name
    return read_csv(p) if p.exists() else []


def main(paths, replace=False):
    inc, lists = load("incidents.csv"), {name: load(name) for name, _ in LISTS.values()}
    have, added = {r["id"] for r in inc}, 0
    for p in paths:
        for line in open(p, encoding="utf8"):
            if not line.strip(): continue
            r = json.loads(line)
            if r["id"] in have and replace:
                inc = [x for x in inc if x["id"] != r["id"]]
                lists = {n: [x for x in t if x["incident_id"] != r["id"]] for n, t in lists.items()}
            elif r["id"] in have:
                print("already present, skipped:", r["id"]); continue
            row, new = flatten(r)
            inc.append(row); have.add(r["id"]); added += 1
            for n in lists: lists[n] += new[n]
    order = {c: i for i, c in enumerate(CATEGORIES)}
    inc.sort(key=lambda r: (order.get(r["category"], 99), str(r["start_date"]), r["id"]))
    pos = {r["id"]: i for i, r in enumerate(inc)}
    write_csv(DATA / "incidents.csv", [{k: clean(r.get(k)) for k in INC} for r in inc], INC)
    for name, fields in LISTS.values():
        rows = sorted(lists[name], key=lambda e: pos[e["incident_id"]])
        write_csv(DATA / name, [{k: clean(r.get(k)) for k in fields} for r in rows], fields)
    print(f"added or replaced {added}; now {len(inc)} incidents, " + ", ".join(f"{len(lists[n])} {k}" for k, (n, _) in LISTS.items()))


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if a != "--replace"], "--replace" in sys.argv)
