# Woolworths Group (Australia) cyberattacks

`woolworths-australia-2026` · cyber · started 2026-12-04 · confidence low

Criminal intrusions forced Australia's largest supermarket group to shut online shopping and run warehouses partly by hand in the weeks before Christmas. The disruption was continuing when this was written.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $66.5M | $325M | $579M |
| Loss to society | $41.2M | $143M | $298M |
| Loss to those harmed, lives and injuries priced | $66.5M | $325M | $579M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost profit of the supermarket group: business_interruption | 33.6 | 242.9 | 373.7 | 0.25 | adopted |
| 2 | Response and recovery costs: response_cleanup | 32.8 | 82.2 | 204.9 | 1 | calculated |

### 1. Lost profit of the supermarket group

Forecasts of lost profit before tax. Central: JP Morgan, up to A$390 million for the half year. High: Morningstar, about A$600 million including extra costs. Low counts only what the company has stated: A$180 million of sales lost in the first six days, at a 30 percent margin. UBS expects nearly all lost sales to go to other shops, so the share is 0.25.

| | Formula | Gives | Stored, AUD of 2026 |
|---|---|---|---|
| low | `sales_lost_6_days * margin_retail` | 54,000,000 | 54,000,000 |
| central | `jpm` | 390,000,000 | 390,000,000 |
| high | `morningstar` | 600,000,000 | 600,000,000 |

To 2025 US dollars: divide by 1.552 AUD for a dollar, then multiply by 0.9666 (US consumer prices).

### 2. Response and recovery costs

No figure is published yet. In the attacks on M&S and Co-op in 2025, response and recovery cost 34 percent of the lost profit. The same share of the A$390 million above gives A$132 million. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times).

| | Formula | Gives | Stored, AUD of 2026 |
|---|---|---|---|
| low | `(jpm * uk_response / uk_lost_profit) * range_allowance_low` | 52,660,104 | 52,700,000 |
| central | `jpm * uk_response / uk_lost_profit` | 131,650,259 | 132,000,000 |
| high | `(jpm * uk_response / uk_lost_profit) * range_allowance_high` | 329,125,648 | 329,000,000 |

To 2025 US dollars: divide by 1.552 AUD for a dollar, then multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `jpm` | 390,000,000 | AUD | [JP Morgan forecast, in One News Australia live blog](https://www.onenewsaustralia.com/cyber-attacks-live-australia/) “Analysts now expect the hack to wipe as much as $390 million off Woolworths' first-half earnings” Half year. |
| `morningstar` | 600,000,000 | AUD | [Morningstar](https://www.morningstar.com.au/stocks/woolworths-analysts-assess-impact-cyberattacks) “We expect pretax operating costs at about 40% of foregone sales, or some AUD 600 million” Forecast, includes extra costs. |
| `sales_lost_6_days` | 180,000,000 | AUD | [Woolworths announcement of 14 December 2026, via IPCRIME](https://www.ipcrime.com/2026/12/04/woolworths-australia-14-million-record-customer-database-breach-december-4/) “reduced group sales by about A$180 million through December 13” 8 to 13 December. |
| `uk_response` | 130,300,000 | GBP | [Marks & Spencer and Co-op, year 2025](https://corporate.marksandspencer.com/newsroom/press-releases/full-year-results-52-weeks-ended-28-march-2026) “£109.3m of these costs related to immediate incident systems response and recovery” M&S £109.3 million and Co-op £21 million; see the record of the attacks on UK shops in 2025. |
| `uk_lost_profit` | 386,000,000 | GBP | Marks & Spencer and Co-op, 2025 (no link kept) M&S about £300 million and Co-op £86 million; see the same record. |

Standard values from `data/cost_model.toml`: `margin_retail` = 0.3, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost profit of the supermarket group | JP Morgan's forecast is central and Morningstar's is high; a quarter is a loss to society. | UBS expects nearly all lost sales to go to other shops. | Use Morningstar. | +$131M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Ongoing on 22 December 2026. All figures are forecasts and must be updated. Losses at the other organisations hit in the same wave are not included.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UBS forecast, via Bloomberg and Moneyweb](https://www.moneyweb.co.za/news/international/woolworths-lost-revenue-to-soar-past-a1bn-after-hack/) | business_interruption | AUD 1,100,000,000 (2026) | Forecast of lost sales in the quarter, not profit. UBS expects about half to go to Coles and the rest to other shops, so nearly all of it is a transfer between retailers. |
| [Morningstar](https://www.morningstar.com.au/stocks/woolworths-analysts-assess-impact-cyberattacks) | business_interruption | AUD 600,000,000 (2026) | Forecast effect on profit before tax from A$1.6 billion of lost sales, based on past warehouse strikes. Assumes online sales stay off for 30 days. |
| [Woolworths Group market announcement, 14 December 2026](https://announcements.asx.com.au/asxpdf/20261214/pdf/077t1md67r9rgq.pdf) | business_interruption | AUD 180,000,000 (2026) | Lost sales for six days, 8 to 13 December. |
