# Facebook, Instagram and WhatsApp outage

`facebook-outage-2021` · software_it · started 2021-10-04 · confidence low

A backbone configuration change took Meta services offline for about six hours.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $49.9M | $66.5M | $83.2M |
| Loss to society | $12.5M | $16.6M | $20.8M |
| Loss to those harmed, lives and injuries priced | $49.9M | $66.5M | $83.2M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Meta's lost advertising margin: business_interruption | 49.9 | 66.5 | 83.2 | 0.25 | calculated |
| 2 | Sellers on Meta platforms: business_interruption | not measured | not measured | not measured | not known |  |

### 1. Meta's lost advertising margin

Meta lost about $60 million of advertising revenue (Ars Technica) to $100 million (Fortune estimate); central is the middle, $80 million. Margin 70 percent, the default for online firms. Advertisers could use other channels or later slots, so the share is 0.25.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `revenue_low * margin_software` | 42,000,000 | 42,000,000 |
| central | `mean(revenue_low, revenue_high) * margin_software` | 56,000,000 | 56,000,000 |
| high | `revenue_high * margin_software` | 70,000,000 | 70,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 2. Sellers on Meta platforms

Businesses that sell or take orders through Facebook, Instagram and WhatsApp, for about six hours. No measured figure exists; the NetBlocks calculator assumes a share of national output.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `revenue_low` | 60,000,000 | USD | [Ars Technica](https://arstechnica.com/information-technology/2021/10/facebook-outage-likely-caused-60m-loss-impacted-small-businesses/) “Downtime estimated to cost Facebook over $60 million” |
| `revenue_high` | 100,000,000 | USD | [Fortune estimate, via CNBC, 6 October 2021](https://www.cnbc.com/make-it/2021/10/06/facebook-outage-lost-ad-revenue-advertisers-could-seek-refunds.html) “Fortune estimated that Facebook lost nearly $100 million on Monday” |

Standard values from `data/cost_model.toml`: `margin_software` = 0.7.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Market value fall (about $47B) is not a loss measure.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Ars Technica](https://arstechnica.com/information-technology/2021/10/facebook-outage-likely-caused-60m-loss-impacted-small-businesses/) | business_interruption | USD 60,000,000 (2021) | Meta revenue only, from average revenue rate |
