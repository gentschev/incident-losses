# Sony Pictures hack

`sony-pictures-hack-2014` · cyber · started 2014-11-24 · confidence medium

Attackers the US government linked to North Korea wiped Sony Pictures computers and published internal e-mail, salaries and unreleased films over a comedy about the North Korean leader.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $47.5M | $55.7M | $69.5M |
| Loss to society | $47.5M | $55.7M | $69.5M |
| Loss to those harmed, lives and injuries priced | $47.5M | $55.7M | $69.5M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Investigation and repair: response_cleanup | 47.5 | 55.7 | 69.5 | 1 | adopted |

### 1. Investigation and repair

Investigation and repair booked by Sony in the year to March 2015. Low is the company's own earlier estimate. High adds a quarter, the standard for booked costs, for later costs and staff time that were not reported.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `first_estimate` | 35,000,000 | 35,000,000 |
| central | `booked` | 41,000,000 | 41,000,000 |
| high | `booked * range_reported_high` | 51,250,000 | 51,200,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `booked` | 41,000,000 | USD | [Sony consolidated results, fiscal year to March 2015, via Johns Hopkins Applied Physics Laboratory](https://www.jhuapl.edu/sites/default/files/2022-12/SonyNightmareBeforeChristmas.pdf) “Sony reported losses of $41 million from the attacks” Booked in the fiscal year to March 2015. |
| `first_estimate` | 35,000,000 | USD | [Hollywood Reporter, April 2015](https://www.hollywoodreporter.com/news/general-news/sony-film-unit-full-year-2-792293/) “a total of $41 million, up from a previous estimate of $35 million” The company's earlier forecast. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The Johns Hopkins report says the figure probably covers only replacement systems, so it is a floor.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Sony consolidated results, fiscal year to March 2015, via Johns Hopkins Applied Physics Laboratory](https://www.jhuapl.edu/sites/default/files/2022-12/SonyNightmareBeforeChristmas.pdf) | response_cleanup | USD 41,000,000 (2015) | Investigation and repair costs booked in the fiscal year. Excludes lost film revenue, staff time and reputational harm. |
