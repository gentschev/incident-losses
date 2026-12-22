# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl"]
# ///
"""Tail shape of outside data sets that are closer to complete than ours, as a check.

    uv run scripts/external_tails.py [--fetch]

--fetch downloads the sources into data/external/downloads/ (about 15 MB, not committed: most have no
licence that allows republishing). Without it, sources that are not on disk are skipped. Writes output/external_tails.csv.
"""
import csv, datetime, io, json, sys, urllib.request
from common import *
from tail import alpha_mle

DL = EXT / "downloads"
SOURCES = {
    "defillama_hacks.json": "https://api.llama.fi/hacks",
    "nuclear.csv": "https://perso.telecom-paristech.fr/mozharovskyi/resources/NuclearPowerAccidents2016.csv",
    "fra_rail.csv": "https://data.transportation.gov/resource/85tf-25kj.csv?$select=date,stateabbr,totaldamagecost&$where=date%20%3E%20%271999-12-31%27&$limit=300000",
    "emdat.xlsx": "https://dataverse.uclouvain.be/api/access/datafile/38893",
}
P = Prices(2025)


def fetch():
    DL.mkdir(parents=True, exist_ok=True)
    for name, url in SOURCES.items():
        print("downloading", name)
        with urllib.request.urlopen(url, timeout=300) as r:
            (DL / name).write_bytes(r.read())


def noaa(p):
    rows = list(csv.DictReader(io.StringIO("\n".join(p.read_text().splitlines()[2:]))))
    return {"US weather and climate events (NOAA), 1980-2024": ([float(r["CPI-Adjusted Cost"]) * 1e6 * P.deflator(2024) for r in rows], (2e9, 1e10))}


def llama(p):
    xs = []
    for r in json.loads(p.read_text()):
        if r.get("amount"):
            y = datetime.datetime.fromtimestamp(r["date"], datetime.UTC).year
            xs.append(float(r["amount"]) * P.deflator(y))
    return {"Crypto thefts (DefiLlama), 2011-2026": (xs, (3e7, 1e8, 3e8))}


def nuclear(p):
    """The published cost adds $6M for each death (2013 dollars). Take it off."""
    xs = []
    for r in csv.DictReader(io.StringIO(p.read_text(encoding="latin1"))):
        c = next(v for k, v in r.items() if k and "Cost" in k)
        try: xs.append((float(c.replace(",", "")) - 6 * float(r.get("Fatalities") or 0)) * 1e6 * P.deflator(2013))
        except ValueError: pass
    return {"Nuclear power accidents (Wheatley et al.), lives removed, 1946-2014": (xs, (1e8, 1e9))}


def rail(p):
    xs, seen = [], set()
    for r in csv.DictReader(io.StringIO(p.read_text())):
        y = int((r["date"] or "0")[:4])
        key = (r["date"], r["stateabbr"], r["totaldamagecost"])
        if y < 2000 or not r["totaldamagecost"] or key in seen: continue
        seen.add(key); xs.append(float(r["totaldamagecost"]) * P.deflator(min(y, 2025)))
    return {"US rail accidents, track and equipment damage (FRA), 2000-2026": (xs, (1e6, 5e6, 1e7))}


def emdat(p):
    import openpyxl
    it = openpyxl.load_workbook(p, read_only=True).active.iter_rows(values_only=True)
    h = list(next(it)); i = {k: h.index(k) for k in ("DisNo.", "Disaster Group", "Start Year", "Total Damage, Adjusted ('000 US$)")}
    ev = {}
    for r in it:
        if r[i["Start Year"]] < 2000: continue
        k = (r[i["DisNo."]][:9], r[i["Disaster Group"]])
        ev[k] = ev.get(k, 0) + (r[i["Total Damage, Adjusted ('000 US$)"]] or 0) * 1e3 * P.deflator(2024)
    g = lambda n: [v for (_, grp), v in ev.items() if grp == n and v > 0]
    return {"Natural disasters worldwide (EM-DAT), 2000-2024": (g("Natural"), (3e9, 1e10, 3e10)),
            "Technological disasters worldwide (EM-DAT), 2000-2024": (g("Technological"), (1e9,))}


def main():
    if "--fetch" in sys.argv: fetch()
    out = []
    for name, f in (("noaa_billion.csv", noaa), ("defillama_hacks.json", llama), ("nuclear.csv", nuclear), ("fra_rail.csv", rail), ("emdat.xlsx", emdat)):
        p = EXT / "noaa_billion_dollar_disasters_1980_2024.csv" if f is noaa else DL / name
        if not p.exists():
            print("not on disk, skipped:", name); continue
        for label, (xs, us) in f(p).items():
            for u in us:
                r = alpha_mle(xs, u)
                if r: out.append({"population": label, "threshold_2025usd": int(u), "n": r["n"], "alpha": round(r["alpha"], 2), "alpha_90_low": round(r["alpha_lo"], 2),
                                  "alpha_90_high": round(r["alpha_hi"], 2), "xi": round(r["xi"], 2), "largest_2025usd": int(r["max"])})
    if out: write_csv(OUT / "external_tails.csv", out)
    for r in out: print(r)


if __name__ == "__main__":
    main()
