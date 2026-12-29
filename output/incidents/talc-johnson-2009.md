# Johnson & Johnson talc litigation

`talc-johnson-2009` · product_health · started 2009 · confidence low

Tens of thousands of claims that talc powders, some with asbestos traces, caused ovarian cancer and mesothelioma.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.9B | $5.22B | $6.57B |
| Loss to society | $2.9B | $5.22B | $6.57B |
| Loss to those harmed, lives and injuries priced | $2.9B | $5.22B | $6.57B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Treatment of cancer: health_care | not measured | not measured | not measured | 1 |  |
| 2 | Defence and lawyers of claimants: legal_admin | 2,899.8 | 5,219.6 | 6,572.9 | 1 | calculated |
| 3 | Settlements, awards and reserve: death_injury_compensation (beside the loss, not added) | 4,736.3 | 13,435.8 | 13,435.8 | 0 | calculated |

### 1. Treatment of cancer

Treatment of cancers caused by the powder. Whether talc causes ovarian cancer is disputed and no number of attributable cases exists, so no amount is given.

### 2. Defence and lawyers of claimants

Defence: nearly $1B by October 2021 and $10M to $20M a month since, about $0.9B over five years (company court brief). Plus a quarter (10 to 33 percent) of about $13.9B paid and reserved for US injury claims. The later monthly rate is assumed to have continued.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `defence_2021 + months * defence_month_low + legal_injury_low * (paid_2021 + settled_later + reserve)` | 2,992,600,000 | 3,000,000,000 |
| central | `defence_2021 + months * mean(defence_month_low, defence_month_high) + legal_injury_central * (paid_2021 + settled_later + reserve)` | 5,381,500,000 | 5,400,000,000 |
| high | `defence_2021 + months * defence_month_high + legal_injury_high * (paid_2021 + settled_later + reserve)` | 6,795,580,000 | 6,800,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 3. Settlements, awards and reserve

About $3.5B paid by October 2021, about $1.4B of settlements with law firms since, and a reserve of $9.0B in the third quarter of 2026. Low leaves out the reserve.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `paid_2021 + settled_later` | 4,926,000,000 | 4,900,000,000 |
| central | `paid_2021 + settled_later + reserve` | 13,926,000,000 | 13,900,000,000 |
| high | `paid_2021 + settled_later + reserve` | 13,926,000,000 | 13,900,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `defence_2021` | 1,000,000,000 | USD | [LTL Management, informational brief to the US bankruptcy court 2021](https://www.rouxinc.com/wp-content/uploads/2022/02/LTL-Informational-Brief.pdf) “having incurred nearly $1 billion in defense” By October 2021. |
| `defence_month_low` | 10,000,000 | USD a month | [LTL Management, informational brief to the US bankruptcy court 2021](https://www.rouxinc.com/wp-content/uploads/2022/02/LTL-Informational-Brief.pdf) “paying anywhere from $10 million to $20 million in defense costs on a monthly basis” |
| `defence_month_high` | 20,000,000 | USD a month | [LTL Management, informational brief to the US bankruptcy court 2021](https://www.rouxinc.com/wp-content/uploads/2022/02/LTL-Informational-Brief.pdf) |
| `months` | 60 | months | **Our judgement.** October 2021 to the third quarter of 2026. The monthly rate is assumed to have continued. |
| `paid_2021` | 3,500,000,000 | USD | [LTL Management, informational brief to the US bankruptcy court 2021](https://www.rouxinc.com/wp-content/uploads/2022/02/LTL-Informational-Brief.pdf) “approximately $3.5 billion” Paid in verdicts and settlements by October 2021. |
| `settled_later` | 1,426,000,000 | USD | [Red River Talc, disclosure statement 2024](https://document.epiq11.com/document/getdocumentbycode/?docId=4339529&projectCode=RRI) “gynecological cancer claims for a total of approximately $1.426 billion” Settlements with law firms. |
| `reserve` | 9,000,000,000 | USD | [Johnson & Johnson, Form 10-Q, third quarter of 2026](https://www.sec.gov/Archives/edgar/data/200406/000020040626000197/R20.htm) “the total present value of the reserve for talc related matters is approximately $9.0 billion” |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Treatment of cancer | Left without an amount. | Whether talc causes ovarian cancer is disputed, and no number of attributable cases exists. | Count mesothelioma only. | not worked out |
| Defence and lawyers of claimants | The company's documented defence cost is added to a quarter of the payments. | The company reports its own defence and nobody reports the claimants' lawyers. | Let a quarter of the payments cover both sides. | −$1.85B |
| Defence and lawyers of claimants | Defence is taken to have gone on at the monthly rate of 2021 for five years. | No later figure was found. | Stop in 2021. | −$888M |
| Settlements, awards and reserve | The reserve of the third quarter of 2026 is used. | It is the latest. It swung by $8B in a year on legal strategy. | Leave the reserve out, as in the low case. | −$8.67B |

## Lives and injuries

Deaths: not known (low / central / high). Causation is disputed; no count.

Serious injuries: not known (low / central / high). Unknown. 76,500 people had claims pending in September 2026; that is not a number of injuries caused by the powder.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The loss is the cost of the legal cases only. The reserve swung by $8B in a year on legal strategy, not on any change in harm. Illness caused by the powder has no agreed number of cases.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Johnson & Johnson Form 10-Q, Q3 2026](https://www.sec.gov/Archives/edgar/data/200406/000020040626000197/R20.htm) | settlement_compensation | USD 9,000,000,000 (2026) | Remaining reserve in present value, including a proposed $5.5B ovarian cancer settlement announced in July 2026. The reserve was $11.6B at end-2024 and $3.4B at end-2025, as three bankruptcy plans failed. Amounts already paid are extra. |
| [LTL Management, informational brief (US bankruptcy court)](https://www.rouxinc.com/wp-content/uploads/2022/02/LTL-Informational-Brief.pdf) | settlement_compensation | USD 3,500,000,000 (2021) | Paid in verdicts and settlements by October 2021. Defence cost nearly $1B on top. |
