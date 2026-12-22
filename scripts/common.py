"""Shared loading, currency and price conversion. Standard library only."""
from __future__ import annotations
import csv, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT, REF, EXT = ROOT / "data", ROOT / "output", ROOT / "data" / "reference", ROOT / "data" / "external"

CATEGORIES = """cyber software_it ai_automation power_infrastructure transport industrial energy_nuclear
financial_market fraud misconduct_legal biological product_health terrorism_cbrn natural environmental""".split()
CAUSES = "malicious accident design_defect software_fault human_error misconduct market pathogen natural".split()
RECORD_TYPES = "loss near_miss mitigated_nonevent overestimated_threat modelled_scenario".split()
UNITS = "event programme many_cases annual_aggregate part_of_other".split()
COMPONENTS = """property_damage business_interruption output_loss response_cleanup health_care victim_financial_loss
environmental_damage legal_admin relocation other_loss
death_injury_compensation induced_response time_loss""".split()   # last three are shown beside the loss, see build.py
NATURES = "resource taken moved".split()
ORIGINS = "calculated adjusted adopted assumed".split()
KINDS = """total_economic insured direct_damage business_interruption response_cleanup health victim_financial_loss
fine_penalty settlement_compensation market_cap gdp_output mitigation_pre mitigation_post policy_induced predicted_loss other""".split()
SOURCE_TYPES = "gov court company_filing insurer academic modeler ngo news wiki".split()

# Legacy euro-area currencies: the World Bank series switches to euros in 1999.
_LEGACY = {"DEM": 1998, "FRF": 1998, "ITL": 1998, "IEP": 1998, "ATS": 1998, "NLG": 1998, "BEF": 1998, "ESP": 1998}


def read_csv(path):
    with open(path, newline="", encoding="utf8") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = fields or list(rows[0])
    with open(path, "w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def num(x):
    if x is None or x == "":
        return None
    return float(x)


class Prices:
    """Convert an amount in (currency, price_year) to US dollars of the model's price year.

    Foreign amounts are converted at the average market rate of their price year, then moved
    with US CPI-U. That answers "what did it cost in dollars then", restated in today's dollars.
    """

    def __init__(self, target_year: int):
        self.target = target_year
        self.cpi = {int(r["year"]): float(r["cpi_u_annual_avg"]) for r in read_csv(REF / "us_cpi_u.csv")}
        self.fx = {(r["currency"], int(r["year"])): float(r["units_per_usd"]) for r in read_csv(REF / "fx_per_usd.csv")}
        self.gdp = {int(r["year"]): float(r["world_gdp_usd"]) for r in read_csv(REF / "world_gdp_nominal_usd.csv")}

    def usd_nominal(self, amount, currency, year):
        year = int(year)
        if currency == "USD":
            return amount
        if currency in _LEGACY and year > _LEGACY[currency]:
            raise KeyError(f"{currency} ended in {_LEGACY[currency]}; use EUR for {year}")
        for y in (year, year - 1, year + 1):      # latest year can lag
            if (currency, y) in self.fx:
                return amount / self.fx[(currency, y)]
        raise KeyError(f"no exchange rate for {currency} {year}")

    def deflator(self, year):
        year = int(year)
        first = min(self.cpi)
        if year < first - 13:
            raise KeyError(f"no CPI before {first}")
        return self.cpi[self.target] / self.cpi[min(max(year, first), max(self.cpi))]   # 1900-1912 use the 1913 level

    def to_target(self, amount, currency, year):
        if amount is None:
            return None
        return self.usd_nominal(amount, currency, year) * self.deflator(year)

    def scale_to_world_gdp(self, amount_target_usd, year):
        """The same share of world output today: how big the event was for the economy it hit."""
        year = int(year)
        last = max(self.gdp)
        if year < min(self.gdp):
            return None
        nominal = amount_target_usd / self.deflator(year)
        return nominal * self.gdp[min(self.target, last)] / self.gdp[min(year, last)]


def load_model():
    with open(DATA / "cost_model.toml", "rb") as f:
        return tomllib.load(f)
