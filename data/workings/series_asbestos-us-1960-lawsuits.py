"""python3 series_asbestos-us-1960-lawsuits.py [us_cpi_u.csv]

Recomputes series_asbestos-us-1960-lawsuits.csv: what the asbestos lawsuits cost in the US to the end of 2002, in 2002 dollars.
Reads the yearly amounts of RAND 2005, table 5.1a, from the csv, multiplies each by US consumer prices of 2002 over those of its year,
writes the csv again and prints the sums. Prices: data/reference/us_cpi_u.csv, yearly averages.
"""
import csv, sys
from pathlib import Path
here = Path(__file__).resolve()
prices = Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / "../reference/us_cpi_u.csv"
cpi = {int(r["year"]): float(r["cpi_u_annual_avg"]) for r in csv.DictReader(prices.open(encoding="utf8"))}
table = here.with_suffix(".csv")
rows = list(csv.DictReader(table.open(encoding="utf8")))
parts = ("defence", "claimants_costs", "net_to_claimants")
for r in rows:
    y = int(r["priced_as_year"])
    r["cpi"] = cpi[y]
    for p in parts: r[p + "_usd_2002"] = round(float(r[p + "_usd_million"]) * 1e6 * cpi[2002] / cpi[y])
with table.open("w", encoding="utf8", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
for p in parts:
    print(f"{p:17} dollars of each year {sum(float(r[p + '_usd_million']) for r in rows) * 1e6:>16,.0f}   in 2002 dollars {sum(r[p + '_usd_2002'] for r in rows):>16,.0f}")
