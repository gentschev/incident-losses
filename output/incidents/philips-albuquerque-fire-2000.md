# Philips Albuquerque chip fab fire

`philips-albuquerque-fire-2000` · industrial · started 2000-03-17 · confidence medium

A lightning-triggered 10-minute fire contaminated cleanrooms and cut supply of phone chips; Ericsson had no second source.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $179M | $299M | $449M |
| Loss to society | $95.3M | $131M | $168M |
| Loss to those harmed, lives and injuries priced | $179M | $299M | $449M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to the chip plant: property_damage | 67.3 | 74.8 | 74.8 | 1 | adopted |
| 2 | Ericsson's lost margin: business_interruption | 112.2 | 224.4 | 373.9 | 0.25 | calculated |

### 1. Damage to the chip plant

Damage to the Philips plant of about $40M (Sheffi). Low is the insurance settlement of 39M euros, about $36M.

| | Formula | Gives | Stored, USD of 2000 |
|---|---|---|---|
| low | `plant_insurance/fx("EUR",2000)` | 36,020,889 | 36,000,000 |
| central | `plant_damage` | 40,000,000 | 40,000,000 |
| high | `plant_damage` | 40,000,000 | 40,000,000 |

To 2025 US dollars: multiply by 1.8696 (US consumer prices).

### 2. Ericsson's lost margin

Ericsson lost $400M of sales (Chopra and Sodhi, MIT Sloan Management Review 2004) at the 30 percent default margin for manufacturing = $120M. Low 15 percent, high 50 percent. Share 0.25: Nokia and others sold phones to the same buyers at once.

| | Formula | Gives | Stored, USD of 2000 |
|---|---|---|---|
| low | `ericsson_sales*ericsson_margin_low` | 60,000,000 | 60,000,000 |
| central | `ericsson_sales*margin_manufacturing` | 120,000,000 | 120,000,000 |
| high | `ericsson_sales*ericsson_margin_high` | 200,000,000 | 200,000,000 |

To 2025 US dollars: multiply by 1.8696 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `plant_damage` | 40,000,000 | USD | [Sheffi, Building a Resilient Organization](https://web.mit.edu/sheffi/www/selectedMedia/wpd_building_a_resilient_organization.pdf) “The damage to the Philips plant was about $40 million” |
| `ericsson_sales` | 400,000,000 | USD | [Chopra and Sodhi, MIT Sloan Management Review, 2004](https://sloanreview.mit.edu/article/managing-risk-to-avoid-supplychain-breakdown/) “Ericsson lost $400 million in sales.” |
| `ericsson_margin_low` | 0.15 | share | **Our judgement.** Low value, half of the default margin for manufacturing. Our assumption, without a source. |
| `ericsson_margin_high` | 0.5 | share | **Our judgement.** High value. Our assumption, without a source. |
| `plant_insurance` | 39,000,000 | EUR | [Sheffi, The Resilient Enterprise, chapter 1](http://mitp-content-server.mit.edu:18180/books/content/sectbyfn?collid=books_pres_0&fn=9780262693493_sch_0001.pdf&id=5919) “Direct damage to the plant was offset by a 39 million Euro insurance settlement” |

Standard values from `data/cost_model.toml`: `margin_manufacturing` = 0.3.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Ericsson's lost margin | Count the loss of one customer and leave out the lost sales of Philips | No reason on record for leaving out Philips. The book by Sheffi puts its lost sales at about $40 million. | Add the lost margin of Philips | not worked out |
| Ericsson's lost margin | Count a quarter as a loss to society | Nokia and others sold phones to the same buyers at once. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 0 / 0 / 0 (low / central / high). none

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [MIT Sloan Management Review (Chopra and Sodhi)](https://sloanreview.mit.edu/article/managing-risk-to-avoid-supplychain-breakdown/) | business_interruption | USD 400,000,000 (2000) | Ericsson lost sales (revenue, not profit) |
