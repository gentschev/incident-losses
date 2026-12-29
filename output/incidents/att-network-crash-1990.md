# AT&T long-distance network crash

`att-network-crash-1990` · software_it · started 1990-01-15 · confidence low

A bug cascaded through long-distance switches for about nine hours.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $35.5M | $59.1M | $103M |
| Loss to society | $17.7M | $29.6M | $51.7M |
| Loss to those harmed, lives and injuries priced | $35.5M | $59.1M | $103M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | AT&T's lost margin on calls: business_interruption | 35.5 | 59.1 | 103.5 | 0.5 | calculated |
| 2 | Customers' lost business: business_interruption | not measured | not measured | not measured | not known |  |

### 1. AT&T's lost margin on calls

AT&T lost $60 million of revenue (Computerworld). Margin 40 percent, the default for services other than software. Low is the standard range for an estimate. High uses the 70 percent of software, because a lost call saves the network almost nothing. Callers could reach other carriers in part, so the share is 0.5.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `revenue_lost * margin_other * range_estimate_low` | 14,400,000 | 14,400,000 |
| central | `revenue_lost * margin_other` | 24,000,000 | 24,000,000 |
| high | `revenue_lost * margin_software` | 42,000,000 | 42,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 2. Customers' lost business

Lost business of AT&T's customers during nine hours, such as airlines and telephone sales. No figure was found; the earlier $40 million was an allowance.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `revenue_lost` | 60,000,000 | USD | [Computerworld](https://www.computerworld.com/article/1524595/epic-failures-11-infamous-software-bugs.html) “lost an estimated $60 million in long-distance charges” |

Standard values from `data/cost_model.toml`: `margin_other` = 0.4, `margin_software` = 0.7, `range_estimate_low` = 0.6.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Computerworld](https://www.computerworld.com/article/1524595/epic-failures-11-infamous-software-bugs.html) | business_interruption | USD 60,000,000 (1990) | AT&T lost call revenue only |
