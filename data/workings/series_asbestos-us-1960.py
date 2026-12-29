"""python3 series_asbestos-us-1960.py [us_cpi_u.csv]

Recomputes series_asbestos-us-1960.csv: what US firms billed for removing asbestos from buildings, 1987 to 2002, in 2002 dollars.
Reads the published yearly amounts from the csv, multiplies each by US consumer prices of 2002 over those of its year,
writes the csv again and prints the two sums. Prices: data/reference/us_cpi_u.csv, yearly averages.
"""
import csv, sys
from pathlib import Path
here = Path(__file__).resolve()
prices = Path(sys.argv[1]) if len(sys.argv) > 1 else here.parents[1] / "reference" / "us_cpi_u.csv"
cpi = {int(r["year"]): float(r["cpi_u_annual_avg"]) for r in csv.DictReader(prices.open(encoding="utf8"))}
table = here.with_suffix(".csv")
rows = list(csv.DictReader(table.open(encoding="utf8")))
for r in rows:
    y = int(r["year"])
    r["cpi"] = cpi[y]
    r["usd_2002"] = round(float(r["billed_usd_million"]) * 1e6 * cpi[2002] / cpi[y])
with table.open("w", encoding="utf8", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
print("billed, dollars of each year:", f"{sum(float(r['billed_usd_million']) for r in rows) * 1e6:,.0f}")
print("in 2002 dollars:             ", f"{sum(r['usd_2002'] for r in rows):,.0f}")
