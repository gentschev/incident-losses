"""Recompute every component amount from its inputs, and write one sheet per incident.

    python3 scripts/workings.py                     write output/incidents/<id>.md for every incident, and the index
    python3 scripts/workings.py fukushima-daiichi-2011   print one sheet

The formulas are in data/components.csv (calc_low, calc_central, calc_high). The numbers they use are in
data/inputs.csv, each with its source or the reason for it, and in the [standard] tables of data/cost_model.toml.
Choices that are not a number in a formula are in data/judgements.csv. validate.py runs check() from here.
"""
import ast, operator, sys
from collections import defaultdict
from common import *

Q = ("low", "central", "high")
BESIDE = ("induced_response", "death_injury_compensation", "time_loss")   # recorded with an incident but not part of its loss
KINDS_OF_INPUT = ("sourced", "judgement", "calculated", "unexplained")     # calculated: value is a formula from other inputs. unexplained: how the amount was reached is not on record
TOLERANCE = 0.02                         # stored amounts are rounded, so a formula may differ from them by this much
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow}


def functions(prices):
    return {
        "cpi": lambda a, b: prices.cpi[int(b)] / prices.cpi[int(a)],     # US consumer prices of year b over those of year a
        "fx": lambda cur, year: 1 / prices.usd_nominal(1.0, cur, year),  # units of the currency for one US dollar
        "waiting": lambda rate, years: 1 - (1 + rate) ** -years,         # share of value lost when a sale comes this many years later
        "spread": lambda rate, years: (1 - (1 + rate) ** -years) / (rate * years),   # present value of 1 paid in equal parts over the years
        "mean": lambda *x: sum(x) / len(x), "geomean": lambda a, b: (a * b) ** 0.5, "min": min, "max": max, "sum": lambda *x: sum(x),
    }


def standards(model):
    """[standard.margin] mining = 0.6 in cost_model.toml is margin_mining in a formula; a {low, central, high} entry gives margin_x_low and so on."""
    out = {}
    for group, table in model["standard"].items():
        for k, v in table.items():
            if k == "about": continue
            if isinstance(v, dict): out.update({f"{group}_{k}_{q}": x for q, x in v.items()})
            else: out[f"{group}_{k}"] = v
    return out


def evaluate(text, names, funcs):
    """Arithmetic on numbers, named inputs and the functions above. Nothing else is allowed."""
    used = set()

    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float, str)): return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in _OPS: return _OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub): return -ev(n.operand)
        if isinstance(n, ast.Name):
            if n.id not in names: raise ValueError(f"no input called {n.id}")
            used.add(n.id); return names[n.id]
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in funcs and not n.keywords:
            return funcs[n.func.id](*map(ev, n.args))
        raise ValueError(f"not allowed in a formula: {ast.dump(n)[:60]}")
    return float(ev(ast.parse(text, mode="eval"))), used


class Workings:
    def __init__(self, comp, inputs, judgements, model=None):
        self.model = model or load_model()
        self.prices = Prices(self.model["price_year"])
        self.funcs, self.std = functions(self.prices), standards(self.model)
        self.comp, self.inp, self.judg = defaultdict(list), defaultdict(list), defaultdict(list)
        for c in comp: self.comp[c["incident_id"]].append(c)
        for r in inputs: self.inp[r["incident_id"]].append(r)
        for r in judgements: self.judg[r["incident_id"]].append(r)

    def names(self, i):
        out = {**self.std, **{r["name"]: float(r["value"]) for r in self.inp[i] if r["kind"] != "calculated"}}
        for r in self.inp[i]:                                                # in the order of the table, so one may use those above it
            if r["kind"] == "calculated": out[r["name"]] = evaluate(r["value"], out, self.funcs)[0]
        return out

    def calc(self, i, text): return evaluate(text, self.names(i), self.funcs)

    def alternative(self, i, j):
        """The components that change under the alternative of a judgement: label -> formula for the new central amount."""
        out = {j["label"]: j["alternative_calc"]}
        for part in filter(None, map(str.strip, j["alternative_also"].split(" ; "))):
            label, _, text = part.partition(" = ")
            out[label] = text
        return out

    def effect(self, i, j):
        """Change in the central loss to those harmed under the alternative, in target-year dollars. Every component that moves with the choice is
        recomputed, and compared with its own formula and not with the rounded amount. One that is only shown beside the loss changes nothing, unless the alternative is to count it."""
        by, d = {c["label"]: c for c in self.comp[i]}, 0.0
        for label, text in self.alternative(i, j).items():
            c = by[label]; now = c["component"] not in BESIDE; then = now or (label == j["label"] and j["alternative_counted"] == "yes")
            d += self.prices.to_target((self.calc(i, text)[0] if then else 0.0) - (self.calc(i, c["calc_central"])[0] if now and c["calc_central"] else 0.0), c["currency"], c["price_year"])
        return d

    def loss(self, i):
        return sum(self.prices.to_target(num(c["central"]) or 0.0, c["currency"], c["price_year"]) for c in self.comp[i] if c["component"] not in BESIDE)

    def check(self, ids=None):
        errs = []
        for i in ids or self.comp.keys() | self.inp.keys() | self.judg.keys():
            used, labels = set(), [c["label"] for c in self.comp[i]]
            try: names = self.names(i)
            except Exception as x: errs.append(f"{i}: inputs: {x}"); continue
            for r in self.inp[i]:
                if r["kind"] == "calculated": used |= evaluate(r["value"], names, self.funcs)[1]
                if not r["name"].isidentifier() or r["name"] in self.std or r["name"] in self.funcs: errs.append(f"{i}: input name {r['name']} not allowed")
                if r["kind"] not in KINDS_OF_INPUT: errs.append(f"{i}: input {r['name']}: kind={r['kind']!r}")
                if r["kind"] == "sourced" and not r["source"]: errs.append(f"{i}: input {r['name']} has no source")
                if r["kind"] in ("judgement", "unexplained") and not r["note"]: errs.append(f"{i}: input {r['name']} is a judgement without a reason")
                if r["url"] and not r["url"].startswith("http"): errs.append(f"{i}: input {r['name']}: url")
            n = [r["name"] for r in self.inp[i]]
            errs += [f"{i}: input {x} given twice" for x in {x for x in n if n.count(x) > 1}]
            errs += [f"{i}: label {x!r} missing or used twice" for x in {x for x in labels if not x or labels.count(x) > 1}]
            for c in self.comp[i]:
                for q in Q:
                    v, text = num(c[q]), c[f"calc_{q}"]
                    if v is None:
                        if text: errs.append(f"{i}: {c['label']}: formula for an amount that is blank")
                        continue
                    if not text: errs.append(f"{i}: {c['label']}: no formula for {q}"); continue
                    try: got, u = self.calc(i, text)
                    except Exception as x: errs.append(f"{i}: {c['label']} {q}: {x}"); continue
                    used |= u
                    if abs(got - v) > TOLERANCE * abs(v) + 0.5: errs.append(f"{i}: {c['label']} {q}: formula gives {got:,.0f}, stored {v:,.0f}")
            for j in self.judg[i]:
                if j["label"] and j["label"] not in labels: errs.append(f"{i}: judgement on unknown component {j['label']!r}")
                if not j["decision"] or not j["reason"]: errs.append(f"{i}: judgement without decision or reason")
                if j["alternative_calc"]:
                    if not j["label"]: errs.append(f"{i}: alternative_calc needs a component label"); continue
                    try:
                        for text in self.alternative(i, j).values(): used |= self.calc(i, text)[1]
                        if self.effect(i, j) < -self.loss(i) * (1 + TOLERANCE) - 1: errs.append(f"{i}: alternative for {j['label']} takes off more than the whole loss")
                    except Exception as x: errs.append(f"{i}: alternative for {j['label']}: {x!r}")
                elif j["alternative_also"] or j["alternative_counted"]: errs.append(f"{i}: alternative for {j['label']} without alternative_calc")
                if j["alternative_counted"] not in ("", "yes"): errs.append(f"{i}: alternative_counted={j['alternative_counted']!r}")
            errs += [f"{i}: input {x} is never used" for x in set(n) - used]
        return errs

    # ------------------------------------------------------------------ the sheet
    def sheet(self, inc, total, est, tests):
        i = inc["id"]
        P, rows, out = self.prices, self.comp[i], []
        w = out.append
        w(f"# {inc['name']}\n")
        w(f"`{i}` · {inc['category']} · started {inc['start_date']} · confidence {inc['confidence']}\n\n{inc['summary']}\n")
        w("*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*\n")
        w("## Result\n\n| 2025 US dollars | Low | Central | High |\n|---|---|---|---|")
        for lab, k in (("Loss to those harmed", "economic"), ("Loss to society", "society"), ("Loss to those harmed, lives and injuries priced", "total")):
            w(f"| {lab} | " + " | ".join(("at least " if k == "society" and total["society_complete"] == "false" else "") + money(num(str(total[f'{k}_{q}'] if total[f'{k}_{q}'] is not None else ''))) for q in Q) + " |")
        if total["society_complete"] == "false": w("\nThe loss to society is a minimum. For a part of the loss nobody knows how much of it others gained, and that part is left out of it.")
        w("")
        if any(r["central"] for r in rows):
            w("## Components\n\nMillions of 2025 US dollars. The rows are added.\n\n| | Component | Low | Central | High | Share lost to society | Origin |\n|---|---|---|---|---|---|---|")
            for n, c in enumerate(rows, 1):
                v = [P.to_target(num(c[q]), c["currency"], c["price_year"]) for q in Q]
                beside = " (beside the loss, not added)" if c["component"] in BESIDE else ""
                w(f"| {n} | {c['label']}: {c['component']}{beside} | " + " | ".join("not measured" if x is None else f"{x / 1e6:,.1f}" for x in v) + f" | {c['society_share'] or 'not known'} | {c['origin']} |")
            w("")
        for n, c in enumerate(rows, 1):
            w(f"### {n}. {c['label']}\n\n{c['basis']}\n")
            if not c["central"]: continue
            cur, year = c["currency"], c["price_year"]
            w(f"| | Formula | Gives | Stored, {cur} of {year} |\n|---|---|---|---|")
            for q in Q:
                got = self.calc(i, c[f"calc_{q}"])[0]
                w(f"| {q} | `{c[f'calc_{q}']}` | {got:,.0f} | {num(c[q]):,.0f} |")
            conv = "" if cur == "USD" else f"divide by {1 / P.usd_nominal(1.0, cur, year):,.4g} {cur} for a dollar, then "
            w(f"\nTo 2025 US dollars: {conv}multiply by {P.deflator(year):.4f} (US consumer prices).\n")
        if self.inp[i]:
            w("## Inputs\n\n| Name | Value | Unit | Where it comes from |\n|---|---|---|---|")
            names = self.names(i)
            for r in self.inp[i]:
                if r["kind"] == "calculated": w(f"| `{r['name']}` | {plain(names[r['name']])} | {r['unit']} | `{r['value']}` {cell(r['note'])} |"); continue
                src = {"judgement": "**Our judgement.** ", "unexplained": "**No derivation on record.** "}[r["kind"]] + r["note"] if r["kind"] != "sourced" else " ".join(filter(None, (f"[{r['source']}]({r['url']})" if r["url"] else f"{r['source']} (no link kept)", f"“{r['quote']}”" if r["quote"] else "", r["note"])))
                w(f"| `{r['name']}` | {plain(float(r['value']))} | {r['unit']} | {cell(src)} |")
            w("")
        std = sorted({n for c in rows for q in Q if c[f"calc_{q}"] and c[q] for n in self.calc(i, c[f"calc_{q}"])[1]} & self.std.keys())
        if std: w("Standard values from `data/cost_model.toml`: " + ", ".join(f"`{n}` = {self.std[n]:g}" for n in std) + ".\n")
        w("## Judgement calls\n")
        if self.judg[i]:
            w("| About | What we decided | Why | What else would be reasonable | Effect on the central loss |\n|---|---|---|---|---|")
            for j in self.judg[i]:
                eff = "not worked out"
                if j["alternative_calc"]:
                    x = self.effect(i, j); eff = "none" if abs(x) < 1 else ("+" if x > 0 else "−") + money(abs(x))
                w(f"| {cell(j['label'] or 'the whole record')} | {cell(j['decision'])} | {cell(j['reason'])} | {cell(' '.join(filter(None, (j['alternative'], '*Disputed:* ' + j['disputed'] if j['disputed'] else ''))))} | {eff if j['alternative'] or j['disputed'] else ''} |")
            w("")
        else: w("None recorded beyond the general rules.\n")
        for t in tests: w(f"This record is also in `data/scope_tests.csv`: {t['test']}. {t.get('reason', '')}\n")
        w("## Lives and injuries\n")
        ly = num(inc["life_years_per_death"]) or self.model["life"]["healthy_life_years_per_death"]
        for f, lab in (("deaths", "Deaths"), ("serious_injuries", "Serious injuries")):
            v = [inc[f"{f}_{q}"] for q in Q]
            w(f"{lab}: {' / '.join(x or 'not known' for x in v) if any(v) else 'not known'} (low / central / high). {inc[f'{f}_basis']}\n")
        w(f"Priced at {ly:g} healthy life-years for a death, ${self.model['life']['value_per_life_year']['central']:,} for each, and ${self.model['injury']['value_per_serious_injury']['central']:,} for a serious injury (central values).\n")
        if inc["notes"]: w(f"## Notes\n\n{inc['notes']}\n")
        if est:
            w("## Published figures\n\nAs published, whether or not we use them.\n\n| Source | What | Amount | What it covers |\n|---|---|---|---|")
            for e in est:
                a = e["amount"] or " to ".join(filter(None, (e["amount_low"], e["amount_high"])))
                a = " to ".join(f"{float(x):,.0f}" for x in a.split(" to "))
                w(f"| [{cell(e['source_name'])}]({e['url']}) | {e['kind']} | {e['currency']} {a} ({e['price_year']}) | {cell(e['scope_note'])} |")
            w("")
        return "\n".join(out)


def cell(s): return " ".join(str(s).split()).replace("|", "\\|")


def plain(x): return f"{x:,.0f}" if abs(x) >= 1000 else f"{x:.6g}"


def money(x):
    if x is None: return "no figure"
    for lim, div, s in ((1e12, 1e12, "T"), (1e9, 1e9, "B"), (1e6, 1e6, "M")):
        if abs(x) >= lim: return f"${x / div:,.3g}{s}" if x / div < 1000 else f"${x / div:,.0f}{s}"
    return f"${x:,.0f}"


def load():
    t = {f: read_csv(DATA / f"{f}.csv") for f in ("incidents", "components", "inputs", "judgements", "external_estimates", "scope_tests")}
    return t, Workings(t["components"], t["inputs"], t["judgements"])


def main(argv):
    from build import losses
    t, W = load()
    total = {r["id"]: r for r in losses(t["incidents"], t["components"])}
    pick = lambda name, i: [r for r in t[name] if r["incident_id"] == i]
    make = lambda r: W.sheet(r, total[r["id"]], pick("external_estimates", r["id"]), pick("scope_tests", r["id"]))
    if argv:
        for r in t["incidents"]:
            if r["id"] in argv: print(make(r))
        return
    d = OUT / "incidents"; d.mkdir(parents=True, exist_ok=True)
    for r in t["incidents"]: (d / f"{r['id']}.md").write_text(make(r), encoding="utf8")
    order = sorted(t["incidents"], key=lambda r: -(total[r["id"]]["economic_central"] or 0))
    (d / "README.md").write_text("# One sheet per incident\n\nHow each estimate was made: formulas, inputs with sources, judgement calls, and published figures. Largest first, by loss to those harmed.\n\n| Incident | Started | Those harmed | Society |\n|---|---|---|---|\n"
        + "\n".join(f"| [{cell(r['name'])}]({r['id']}.md) | {r['start_date'][:4]} | {money(total[r['id']]['economic_central'])} | {'at least ' if total[r['id']]['society_complete'] == 'false' else ''}{money(total[r['id']]['society_central'])} |" for r in order) + "\n", encoding="utf8")
    print(f"{len(order)} sheets written")


if __name__ == "__main__":
    main(sys.argv[1:])
