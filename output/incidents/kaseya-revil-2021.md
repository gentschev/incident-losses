# Kaseya VSA ransomware

`kaseya-revil-2021` · cyber · started 2021-07-02 · confidence low

The REvil gang used flaws in software for managed IT providers to encrypt 800 to 1,500 small businesses at once. The Swedish grocery chain Coop closed about half its 800 stores.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $54.4M | $130M | $376M |
| Loss to society | $49.2M | $122M | $361M |
| Loss to those harmed, lives and injuries priced | $54.4M | $130M | $376M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Response costs at encrypted businesses: response_cleanup | 47.5 | 118.8 | 356.4 | 1 | calculated |
| 2 | Coop Sweden lost margin: business_interruption | 6.8 | 11.4 | 19.4 | 0.25 | calculated |
| 3 | Downtime at other businesses: business_interruption | not measured | not measured | not measured | not known |  |

### 1. Response costs at encrypted businesses

800 to 1,500 businesses. Low: 800 at $50,000. Central: 1,200 at about $85,000, close to the $90,000 average response cost Arctic Wolf reports for a similar flaw. High: 1,500 at $200,000.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `firms_low * cost_low` | 40,000,000 | 40,000,000 |
| central | `firms * cost` | 102,000,000 | 100,000,000 |
| high | `firms_high * cost_high` | 300,000,000 | 300,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 2. Coop Sweden lost margin

Coop Sweden. About half of 800 stores were closed for about five days. Sales of roughly SEK 40 billion a year (from company size) give SEK 274 million of lost sales. Margin 30 percent, the default for retail. Low and high are the standard range for an estimate (0.6 and 1.7 times). Shoppers could go to other grocers, so the share is 0.25.

| | Formula | Gives | Stored, SEK of 2021 |
|---|---|---|---|
| low | `(coop_year_sales / days_in_year * days_closed * half_stores * margin_retail) * range_estimate_low` | 49,315,068 | 49,300,000 |
| central | `coop_year_sales / days_in_year * days_closed * half_stores * margin_retail` | 82,191,781 | 82,200,000 |
| high | `(coop_year_sales / days_in_year * days_closed * half_stores * margin_retail) * range_estimate_high` | 139,726,027 | 140,000,000 |

To 2025 US dollars: divide by 8.577 SEK for a dollar, then multiply by 1.1881 (US consumer prices).

### 3. Downtime at other businesses

Downtime at the other 800 to 1,500 businesses encrypted. No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `firms_low` | 800 | businesses | [Ars Technica, July 2021](https://arstechnica.com/gadgets/2021/07/up-to-1500-businesses-infected-in-one-of-the-worst-ransomware-attacks-ever/) “800 to 1,500 businesses that are managed by Kaseya’s customers were infected” |
| `firms_high` | 1,500 | businesses | [Ars Technica, July 2021](https://arstechnica.com/gadgets/2021/07/up-to-1500-businesses-infected-in-one-of-the-worst-ransomware-attacks-ever/) “800 to 1,500 businesses” |
| `firms` | 1,200 | businesses | **Our judgement.** About the middle of the published range of 800 to 1,500. |
| `cost_low` | 50,000 | USD | **Our judgement.** Allowance. A small firm that restores from copies with help of its IT supplier. |
| `cost` | 85,000 | USD | **Our judgement.** Close to the $90,000 average response cost Arctic Wolf reports for a similar flaw. |
| `cost_high` | 200,000 | USD | **Our judgement.** Allowance. A firm that has to rebuild and stands still for weeks. |
| `days_closed` | 5 | days | Press reports of the Coop closures (no link kept) About five days. |
| `half_stores` | 0.5 | share | **Our judgement.** About half of the 800 stores were closed (Ars Technica). |
| `coop_year_sales` | 40,000,000,000 | SEK a year | **Our judgement.** Rounded from the size of the company. No page kept. |
| `days_in_year` | 365 | days | **Our judgement.** Calendar. |

Standard values from `data/cost_model.toml`: `margin_retail` = 0.3, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Coop Sweden lost margin | A quarter is a loss to society. | Shoppers could go to other grocers. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No published total found.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [REvil ransom demand, via Ars Technica](https://arstechnica.com/gadgets/2021/07/up-to-1500-businesses-infected-in-one-of-the-worst-ransomware-attacks-ever/) | other | USD 70,000,000 (2021) | A demand and not a loss. No source read says it was paid. |
