"""Yearly cost of the US opioid epidemic without deaths, 1999 to 2023. Writes the table beside this file and prints the sums.

    python3 series_opioid-epidemic-us-1999.py [path to us_cpi_u.csv]      default: ../reference/us_cpi_u.csv from this file

Amounts are billions of dollars. Published figures are in the dollars of the year the study used and are moved to 2017
with US consumer prices. Three columns: health care and treatment, lost work of living users and prisoners, justice and crime.
Lost earnings of people who died are taken out of every study, because deaths are counted separately.
"""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
CPI_FILE = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "reference" / "us_cpi_u.csv"
CPI = {int(r["year"]): float(r["cpi_u_annual_avg"]) for r in csv.DictReader(open(CPI_FILE, encoding="utf8"))}
to2017 = lambda v, y: v * CPI[2017] / CPI[y]

B06, B11 = "https://pubmed.ncbi.nlm.nih.gov/16988561/", "https://onlinelibrary.wiley.com/doi/full/10.1111/j.1526-4637.2011.01075.x"
F16, CDC = "https://pmc.ncbi.nlm.nih.gov/articles/PMC5975355/", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/"
SOA = "https://www.soa.org/globalassets/assets/files/resources/research-report/2019/econ-impact-non-medical-opioid-use.pdf"
# year: (health, lost work, justice), dollars of, source, link, step
STUDIES = {
    2001: ((2.6, 2.6, 1.4), 2001, "Birnbaum and co-authors 2006", B06, "Lost work 4.6 less 44 percent for early death. The study does not split it, so the share of 2007 (11.2 of 25.6) is used."),
    2007: ((25.0, 25.6 - 11.2, 5.1), 2009, "Birnbaum and co-authors 2011", B11, "Lost work 25.6 less 11.2 of lost earnings from early death."),
    2013: ((28.9, 20.44, 7.65), 2013, "Florence and co-authors 2016", F16, "Lost work of living users and prisoners only. Lost earnings of the dead (21.5) are left out."),
    2015: ((36.7, 20.7, 8.9), 2015, "Society of Actuaries 2019", SOA, "Early death is a separate line and is left out."),
    2016: ((51.7, 23.5, 9.2), 2016, "Society of Actuaries 2019", SOA, "Early death is a separate line and is left out."),
    2017: (((35.1 + 55.8) / 2, (31.3 + 25.0) / 2, (14.8 + 9.8) / 2), 2017, "CDC (Florence and co-authors 2021) and Society of Actuaries 2019", CDC + " " + SOA, "Mean of the two: CDC 35.1, 31.3, 14.8 and actuaries 55.8, 25.0, 9.8."),
    2018: ((60.4, 26.5, 10.9), 2018, "Society of Actuaries 2019", SOA, "Early death (72.6) is a separate line and is left out."),
    2019: ((65.1, 28.0, 12.2), 2019, "Society of Actuaries 2019, projection", SOA, "Middle projection for 2019."),
}
SHARE_1999, SHARE_2000 = 0.8, 0.9           # of the 2001 level. Our choice; no reason is on record
HEROIN_1996 = (5.0, 11.513 - 5.027, 5.2)    # Mark and co-authors 2001, dollars of 1996: medical care, lost work without early death, crime. Social welfare (0.1) is left out
HEROIN_YEARS = range(2015, 2024)            # the studies include heroin from 2015
LOW_GROSS, HIGH_GROSS = 940, 1800           # see the notes printed at the end

A = {y: [to2017(v, s[1]) for v in s[0]] for y, s in STUDIES.items()}
base = [to2017(v, 1996) for v in HEROIN_1996]
rows, first, last = [], min(A), max(A)
for y in range(1999, 2024):
    if y in A: v, src, url, step = A[y], *STUDIES[y][2:]
    elif y < first: k = SHARE_1999 if y == 1999 else SHARE_2000; v, src, url, step = [k * x for x in A[first]], "", "", f"{k} of the 2001 level"
    elif y > last: v, src, url, step = A[last], "", "", "Held at the 2019 level"
    else:
        a, b = max(k for k in A if k < y), min(k for k in A if k > y); w = (y - a) / (b - a)
        v, src, url, step = [p * (1 - w) + q * w for p, q in zip(A[a], A[b])], "", "", f"Straight line between {a} and {b}"
    d = base if y in HEROIN_YEARS else [0, 0, 0]
    pub = STUDIES[y][0] if y in STUDIES else ("", "", ""); r = lambda x: x if x == "" else round(x, 3)
    rows.append([y, *map(r, pub), STUDIES[y][1] if y in STUDIES else "", *map(r, v), *map(r, d), *(r(p - q) for p, q in zip(v, d)), r(sum(v) - sum(d)), src, url, step])
    rows[-1].append((v, d))
head = ("year health_published lost_work_published justice_published published_in_dollars_of health_2017usd lost_work_2017usd justice_2017usd "
        "heroin_health_off heroin_lost_work_off heroin_justice_off health_net lost_work_net justice_net net_total source url step").split()
with open(HERE / "series_opioid-epidemic-us-1999.csv", "w", newline="", encoding="utf8") as f:
    w = csv.writer(f); w.writerow(head); w.writerows(r[:-1] for r in rows)

gross = [sum(r[-1][0][j] for r in rows) for j in range(3)]; off = [sum(r[-1][1][j] for r in rows) for j in range(3)]; net = [g - o for g, o in zip(gross, off)]
G, O, N = sum(gross), sum(off), sum(net)
print("billions of 2017 dollars, 1999 to 2023")
for n, g, o, t in zip(("health", "lost work", "justice"), gross, off, net): print(f"{n:10} gross {g:9.3f}  heroin of 1996 {o:8.3f}  net {t:9.3f}")
print(f"{'all':10} gross {G:9.3f}  heroin of 1996 {O:8.3f}  net {N:9.3f}")
print(f"share of the net total before 2014: {sum(r[14] for r in rows if r[0] < 2014) / N:.3f}")
print(f"low: {LOW_GROSS} less heroin {O:.1f} = {LOW_GROSS - O:.1f}, factor {(LOW_GROSS - O) / N:.4f} on every row")
print(f"high: {HIGH_GROSS}, factor {HIGH_GROSS / N:.4f} on every row")
alt = .437 * 1000 * CPI[2017] / CPI[2016] + 6 * 81.2
print(f"check of {LOW_GROSS}: 43.7 percent of Altarum's 1,000 for 2001-2017, plus CDC's 81.2 for each of 2018-2023 = {alt:.0f}, plus about 10 for 1999-2000 = {alt + 10:.0f}")
y18 = sum(r[5] + r[6] + r[7] for r in rows if r[0] <= 2018); l18 = sum(A[2018]); cea = to2017(277, 2024)
print(f"check of {HIGH_GROSS}: gross to 2018 {y18:.0f}, then a straight rise from {l18:.1f} in 2018 to {cea:.1f} in 2023 (277 of 2024, Council of Economic Advisers) = {y18 + sum(l18 + (cea - l18) * k / 5 for k in range(1, 6)):.0f}")
