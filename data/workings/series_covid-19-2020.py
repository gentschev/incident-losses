"""Shortfall of world output in 2020 to 2023 against the path the International Monetary Fund forecast in January 2020.

    python3 data/workings/series_covid-19-2020.py     writes series_covid-19-2020.csv beside this file and prints the sums

Steps. (1) The level of output on the old path in 2023 comes from the published gap: $3.6 trillion is 3.4 percent of it.
(2) The path of earlier years follows by dividing by the growth on the path. (3) Actual output as a share of the path is
chained from the growth rates. (4) Gap in a year = path x (1 - share). (5) US consumer prices turn 2023 dollars into 2022 dollars.
Two sets of growth rates are used: the tables of October 2023, which belong to the published gap, and those of April 2026.
With the first set the published gap is used for 2023. With the second every year is chained.
The growth rates weight countries by purchasing power, while the dollars are at market exchange rates."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRICES = HERE / "../reference/us_cpi_u.csv"
JAN20 = "IMF, World Economic Outlook Update, January 2020, https://www.imf.org/-/media/files/publications/weo/2020/update/january/english/text.pdf"
OCT23 = "IMF, World Economic Outlook, October 2023, table A1, https://www.imf.org/-/media/files/publications/weo/2023/october/english/tablea.pdf"
APR26 = "IMF, World Economic Outlook, April 2026, statistical appendix, https://www.elibrary.imf.org/display/book/9798229042758/CH004.xml"
GAP23 = "IMF, World Economic Outlook, October 2023, chapter 1, https://www.imf.org/-/media/files/publications/weo/2023/october/english/text.pdf"
OWN = "Our assumption: growth of 2021 goes on. The forecast of January 2020 ended in 2021"

YEARS = (2020, 2021, 2022, 2023)
PATH_GROWTH = {2020: (3.3, JAN20), 2021: (3.4, JAN20), 2022: (3.4, OWN), 2023: (3.4, OWN)}
ACTUAL = {"October 2023": (OCT23, {2020: -2.8, 2021: 6.3, 2022: 3.5, 2023: 3.0}),
          "April 2026": (APR26, {2020: -2.7, 2021: 6.7, 2022: 3.8, 2023: 3.3})}
GAP_2023, GAP_2023_SHARE = 3.6e12, 0.034

with open(PRICES, newline="", encoding="utf-8") as f:
    cpi = {int(r[0]): float(r[1]) for r in csv.reader(f) if r and r[0].isdigit()}
to_2022 = cpi[2022] / cpi[2023]

path = {2023: GAP_2023 / GAP_2023_SHARE}
for y in (2022, 2021, 2020):
    path[y] = path[y + 1] / (1 + PATH_GROWTH[y + 1][0] / 100)

rows = []
for tables, (source, growth) in ACTUAL.items():
    share, total = 1.0, 0.0
    for y in YEARS:
        share *= (1 + growth[y] / 100) / (1 + PATH_GROWTH[y][0] / 100)
        published = y == 2023 and tables == "October 2023"
        gap = GAP_2023 if published else path[y] * (1 - share)
        total += gap
        rows.append({"tables": tables, "year": y, "path_growth_percent": PATH_GROWTH[y][0], "actual_growth_percent": growth[y],
                     "actual_as_share_of_path": round(share, 5), "path_output_usd2023": round(path[y], -9), "gap_usd2023": round(gap, -9),
                     "gap_so_far_usd2023": round(total, -9), "gap_so_far_usd2022": round(total * to_2022, -9),
                     "step": "published gap, " + GAP23 if published else "path x (1 - share); share chained from growth rates",
                     "path_source": PATH_GROWTH[y][1], "actual_source": source})

with open(HERE / "series_covid-19-2020.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, rows[0].keys())
    w.writeheader()
    w.writerows(rows)

for r in rows:
    print(f"{r['tables']:13} {r['year']}  share of path {r['actual_as_share_of_path']:.4f}  gap {r['gap_usd2023'] / 1e12:6.3f}  so far {r['gap_so_far_usd2023'] / 1e12:7.3f} trillion of 2023, {r['gap_so_far_usd2022'] / 1e12:7.3f} of 2022")
