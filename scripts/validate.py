"""Check the source tables. Exit status 1 if anything is wrong.

    python3 scripts/validate.py
"""
import re, sys
from common import *
from ai_losses import check as check_ai
from workings import Workings


def main():
    errs = []
    prices = Prices(load_model()["price_year"])
    inc = read_csv(DATA / "incidents.csv")
    est = read_csv(DATA / "external_estimates.csv")
    comp = read_csv(DATA / "components.csv")
    ids = [r["id"] for r in inc]
    for d in {i for i in ids if ids.count(i) > 1}:
        errs.append(f"{d}: duplicate id")
    idset = set(ids)

    def allowed(r, k, al):
        if r[k] not in al:
            errs.append(f"{r.get('id') or r.get('incident_id')}: {k}={r[k]!r} not allowed")

    for r in inc:
        if not re.fullmatch(r"[a-z0-9-]+-(1[89]|20)\d\d", r["id"]):
            errs.append(f"{r['id']}: id must be kebab-case ending in a year")
        if not re.fullmatch(r"\d{4}(-\d\d(-\d\d)?)?", r["start_date"]):
            errs.append(f"{r['id']}: start_date")
        allowed(r, "category", CATEGORIES); allowed(r, "cause", CAUSES)
        allowed(r, "record_type", RECORD_TYPES); allowed(r, "unit", UNITS)
        allowed(r, "natural_trigger", ("true", "false"))
        for k in ("deaths", "serious_injuries"):
            v = [num(r[f"{k}_{q}"]) for q in ("low", "central", "high")]
            got = [x for x in v if x is not None]
            if got != sorted(got):
                errs.append(f"{r['id']}: {k} not low <= central <= high")
    has_comp = {c["incident_id"] for c in comp}
    for r in inc:
        if r["record_type"] == "loss" and r["id"] not in has_comp and not num(r["deaths_central"]):
            errs.append(f"{r['id']}: loss record with neither components nor deaths")
    seen = set()
    for e in est:
        i = e["incident_id"]
        if i not in idset: errs.append(f"estimate for unknown incident {i}")
        allowed(e, "kind", KINDS); allowed(e, "source_type", SOURCE_TYPES)
        if not e["url"].startswith("http"): errs.append(f"{i}: estimate without url ({e['source_name']})")
        if not e["amount"] and not e["amount_low"]: errs.append(f"{i}: estimate without amount ({e['source_name']})")
        key = (i, e["source_name"], e["kind"], e["amount"], e["amount_low"], e["price_year"])
        if key in seen: errs.append(f"{i}: repeated estimate {key[1:4]}")
        seen.add(key)
        try: prices.to_target(1.0, e["currency"], e["price_year"])
        except (KeyError, ValueError) as x: errs.append(f"{i}: estimate {e['source_name']}: {x}")
    for c in comp:
        i = c["incident_id"]
        if i not in idset: errs.append(f"component for unknown incident {i}")
        allowed(c, "component", COMPONENTS); allowed(c, "nature", NATURES)
        v = [num(c[q]) for q in ("low", "central", "high")]
        if any(x is not None for x in v):                               # all three blank: the cost exists and is not measured
            if None in v or v != sorted(v): errs.append(f"{i}: {c['component']} not low <= central <= high")
            allowed(c, "origin", ORIGINS)
        s = num(c["society_share"])
        if s is not None and not 0 <= s <= 1: errs.append(f"{i}: {c['component']} society_share outside 0 to 1")
        if c["nature"] != "resource" and s: errs.append(f"{i}: {c['component']} is a transfer with a society_share above 0; make the resource part its own row")
        if not c["basis"]: errs.append(f"{i}: {c['component']} without basis")
        try: prices.to_target(1.0, c["currency"], c["price_year"])
        except (KeyError, ValueError) as x: errs.append(f"{i}: component {c['component']}: {x}")
    for t in read_csv(DATA / "scope_tests.csv"):
        hit = sum((c["incident_id"], c["label"]) == (t["incident_id"], t["label"]) and bool(c["central"]) for c in comp)
        if t["incident_id"] not in idset or (hit != 1 and not t["start_year"]): errs.append(f"scope test for {t['incident_id']} matches {hit} components")
    inputs, judged = read_csv(DATA / "inputs.csv"), read_csv(DATA / "judgements.csv")
    errs += [f"{r['incident_id']}: input or judgement for unknown incident" for r in inputs + judged if r["incident_id"] not in idset]
    errs += Workings(comp, inputs, judged).check()                       # every amount must follow from its formula and inputs
    ai = [read_csv(DATA / "ai" / f) for f in ("ai_losses.csv", "ai_loss_amounts.csv", "aiid_screen.csv")]
    errs += check_ai(*ai)
    errs += [f"{r['loss_id']}: unknown incident_id {r['incident_id']}" for r in ai[0] if r["incident_id"] and r["incident_id"] not in {i["id"] for i in inc}]
    print(f"{len(ai[0])} AI losses, {len(ai[1])} published AI amounts, {len(ai[2])} AIID entries screened")
    kinds = {k: sum(r["kind"] == k for r in inputs) for k in ("sourced", "judgement", "calculated", "unexplained")}
    print(f"{len(inputs)} inputs ({kinds['sourced']} sourced, {sum(r['kind'] == 'sourced' and not r['url'] for r in inputs)} of them without a link; {kinds['judgement']} our judgement; {kinds['calculated']} steps; {kinds['unexplained']} with no derivation on record), {len(judged)} judgement calls")
    print(f"{len(inc)} incidents, {len(est)} external estimates, {len(comp)} components, {len(errs)} problems")
    print("\n".join(errs[:200]))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
