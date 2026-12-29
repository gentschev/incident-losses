# Salisbury and Amesbury Novichok poisonings

`salisbury-novichok-2018` · terrorism_cbrn · started 2018-03-04 · confidence medium

Russian agents used a nerve agent on a former spy; a discarded perfume bottle later killed a local woman.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $46.9M | $65.7M | $99.6M |
| Loss to society | $44.1M | $58.8M | $82.3M |
| Loss to those harmed, lives and injuries priced | $49.7M | $72.3M | $120M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Police, decontamination and council work: response_cleanup | 41.1 | 51.3 | 64.1 | 1 | calculated |
| 2 | Lost visitor trade: business_interruption | 5.5 | 13.9 | 34.6 | 0.5 | calculated |
| 3 | Intensive care: health_care | 0.3 | 0.5 | 0.9 | 1 | calculated |

### 1. Police, decontamination and council work

Police £10M+, decontamination £13M in 2018-19 (environment department), council recovery work £7M. FEMA cites about £12M for the Salisbury clean-up and a press total of £30M. Low and high are the standard range for booked costs.

| | Formula | Gives | Stored, GBP of 2018 |
|---|---|---|---|
| low | `(police_cost + decontamination_cost + council_cost) * range_reported_low` | 24,000,000 | 24,000,000 |
| central | `police_cost + decontamination_cost + council_cost` | 30,000,000 | 30,000,000 |
| high | `(police_cost + decontamination_cost + council_cost) * range_reported_high` | 37,500,000 | 37,500,000 |

To 2025 US dollars: divide by 0.7495 GBP for a dollar, then multiply by 1.2821 (US consumer prices).

### 2. Lost visitor trade

Shops, cafes and hotels in a city of 45,000 are taken to sell £270M a year. Visitor counts fell by 4 to 16 percent over nine months; we take 10. Margin 40 percent, the default. Visitors went to other places, so the share is 0.5. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, GBP of 2018 |
|---|---|---|---|
| low | `spending_year * trade_fall * trade_years * margin_other * range_allowance_low` | 3,240,000 | 3,240,000 |
| central | `spending_year * trade_fall * trade_years * margin_other` | 8,100,000 | 8,100,000 |
| high | `spending_year * trade_fall * trade_years * margin_other * range_allowance_high` | 20,250,000 | 20,200,000 |

To 2025 US dollars: divide by 0.7495 GBP for a dollar, then multiply by 1.2821 (US consumer prices).

### 3. Intensive care

Five people spent about 157 days in hospital, counted at £2,000 a day as intensive care. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, GBP of 2018 |
|---|---|---|---|
| low | `hospital_days * intensive_day * range_estimate_low` | 188,400 | 188,000 |
| central | `hospital_days * intensive_day` | 314,000 | 314,000 |
| high | `hospital_days * intensive_day * range_estimate_high` | 533,800 | 534,000 |

To 2025 US dollars: divide by 0.7495 GBP for a dollar, then multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `police_cost` | 10,000,000 | GBP | [Wiltshire Police and Crime Commissioner](https://www.wiltshire-pcc.gov.uk/my-office/opcc-news/2018/august-2018/police-bill-for-novichok-incidents-in-salisbury-and-amesbury-tops-10million/) “The overall policing cost has now exceeded £10million” |
| `decontamination_cost` | 13,000,000 | GBP | [Defra annual report, decontamination](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/818863/defra-annual-report-2018-2019-web.pdf) “We worked with HM Treasury to manage this requirement, funding £13 million across 2018–19.” |
| `council_cost` | 7,000,000 | GBP | [Salisbury Journal, council recovery spending](https://www.salisburyjournal.co.uk/news/16989675.breakdown-wiltshire-council-spend-salisbury-recovery/) “Figures obtained by the Journal show that £7,338,974 of the funds have already been spent, or have been pledged” Published as GBP 7.34 million spent or pledged; part is aid. |
| `spending_year` | 270,000,000 | GBP | **Our judgement.** 45,000 residents at about £6,000 a year for shops, food and leisure. Visitors and residents who shop elsewhere are taken to cancel out. |
| `trade_fall` | 0.1 | share | **Our judgement.** Middle of a fall in visitor counts of 4 to 16 percent over the months (Wiltshire Council). |
| `trade_years` | 0.75 | years | **Our judgement.** March to December 2018. |
| `hospital_days` | 157 | days | **Our judgement.** Our count from the published dates of admission and discharge: 75, 36, 18, 8 and 20 days. The dates were not looked up again. |
| `intensive_day` | 2,000 | GBP a day | **Our judgement.** About the cost of a day in intensive care in the British health service. |

Standard values from `data/cost_model.toml`: `margin_other` = 0.4, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 1 / 1 / 1 (low / central / high). Dawn Sturgess, 8 July 2018 (UK public inquiry).

Serious injuries: 4 / 4 / 4 (low / central / high). Sergei and Yulia Skripal, a police officer, and Dawn Sturgess's partner (US FEMA case study).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The later public inquiry is not included.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Wiltshire Police and Crime Commissioner](https://www.wiltshire-pcc.gov.uk/my-office/opcc-news/2018/august-2018/police-bill-for-novichok-incidents-in-salisbury-and-amesbury-tops-10million/) | response_cleanup | GBP 10,000,000 (2018) | Police only, to August 2018. |
| [Defra annual report, decontamination](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/818863/defra-annual-report-2018-2019-web.pdf) | response_cleanup | GBP 13,000,000 (2019) | Decontamination of both towns in 2018-19. |
| [Salisbury Journal, council recovery spending](https://www.salisburyjournal.co.uk/news/16989675.breakdown-wiltshire-council-spend-salisbury-recovery/) | response_cleanup | GBP 7,340,000 (2018) | Support to businesses, events and site protection to October 2018. Part is aid (transfer). |
