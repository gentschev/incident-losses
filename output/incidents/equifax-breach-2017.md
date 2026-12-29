# Equifax breach

`equifax-breach-2017` · cyber · started 2017-09 · confidence medium

Attackers used a known flaw that had not been patched to take names, birth dates and Social Security numbers of a large part of the US adult population from a credit bureau. The start date used is the public disclosure.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $402M | $629M | $1.33B |
| Loss to society | $402M | $629M | $1.33B |
| Loss to those harmed, lives and injuries priced | $402M | $629M | $1.33B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Legal, investigation and liability costs: legal_admin | 306.0 | 381.6 | 477.3 | 1 | calculated |
| 2 | Technology spending that repaired damage: response_cleanup | 0.0 | 151.1 | 754.3 | 1 | assumed |
| 3 | Lawyers' fees for consumers: legal_admin | 96.4 | 96.4 | 96.4 | 1 | adopted |
| 4 | Harm to consumers: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Legal, investigation and liability costs

What the company booked, before insurance: $164.0 million in 2017 (investigation, repair, lawyers and free credit monitoring) and $94.0 million and $45.2 million for lawyers, investigation and free monitoring in 2018 and 2019. Technology spending of 2018 and 2019 is in the next row. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `(costs_2017 + costs_2018 + costs_2019) * range_reported_low` | 242,560,000 | 243,000,000 |
| central | `costs_2017 + costs_2018 + costs_2019` | 303,200,000 | 303,000,000 |
| high | `(costs_2017 + costs_2018 + costs_2019) * range_reported_high` | 379,000,000 | 379,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. Technology spending that repaired damage

Technology and data security spending of $599 million in 2018 and 2019. Central assumes that one fifth repaired damage; the rest is upgrading and is recorded as mitigation. Low counts none of it, high all of it.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `0` | 0 | 0 |
| central | `tech_spending * repair_share` | 119,860,000 | 120,000,000 |
| high | `tech_spending` | 599,300,000 | 599,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 3. Lawyers' fees for consumers

Fees of the lawyers for consumers, awarded by the court out of the settlement fund of at least $380 million.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `class_fees` | 77,500,000 | 77,500,000 |
| central | `class_fees` | 77,500,000 | 77,500,000 |
| high | `class_fees` | 77,500,000 | 77,500,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 4. Harm to consumers

Harm to consumers. No wave of fraud was traced to the data and no direct measure was found. The settlement fund paid mainly for monitoring and small claims. The earlier $100 million was a judgement.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `costs_2018` | 94,000,000 | USD | [Equifax 8-K, fourth quarter 2019](https://www.sec.gov/Archives/edgar/data/33185/000003318520000004/a2019q48-kexhibit991.htm) Legal, investigation and product liability costs, 2018. |
| `costs_2019` | 45,200,000 | USD | [Equifax 8-K, fourth quarter 2019](https://www.sec.gov/Archives/edgar/data/33185/000003318520000004/a2019q48-kexhibit991.htm) The same, 2019. |
| `tech_spending` | 599,300,000 | USD | [Equifax 8-K, technology and data security spending 2018 and 2019](https://www.sec.gov/Archives/edgar/data/33185/000003318520000004/a2019q48-kexhibit991.htm) “Technology and data security 75.9 113.9 292.1 307.2” $307.2 million in 2018 plus $292.1 million in 2019. |
| `repair_share` | 0.2 | share | **Our judgement.** Allowance. One fifth of the technology spending is taken as repair of what the attack broke. The rest built new systems and is recorded as mitigation. The company gives no split. |
| `class_fees` | 77,500,000 | USD | [Certum Group, on the final approval order](https://certumgroup.com/blog/casi/make-the-deal-sweeten-the-deal-the-appeal-of-injunctive-relief-remedies-in-class-wide-settlements) “a minimum of $380 million into a common fund as the class benefit, $77.5 million of which was dedicated to attorneys’ fees” |
| `costs_2017` | 164,000,000 | USD | [Equifax 10-K, fiscal 2017](https://www.sec.gov/Archives/edgar/data/33185/000003318518000011/efx10k20171231.htm) “the Company recorded $164.0 million of pretax expenses related to the cybersecurity incident” Before $50 million of insurance. $113.3 million for investigation, repair and lawyers and $50.7 million for free credit monitoring. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Technology spending that repaired damage | One fifth of the technology spending counts. | The rest is upgrading. | Count all of it. *Disputed:* A reviewer would use one rule for taking technology upgrades out of company costs across breach records. | +$604M |
| Harm to consumers | Left unmeasured. | No wave of fraud was traced to the data. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

About $1.7 billion is the headline number, but roughly 80 percent of it is settlements, fines and technology spending.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Equifax 8-K, fourth quarter 2019](https://www.sec.gov/Archives/edgar/data/33185/000003318520000004/a2019q48-kexhibit991.htm) | total_economic | USD 1,703,400,000 (2019) | Includes about $600 million for rebuilding technology and security in 2018 and 2019 (mostly mitigation after the event) and $800.9 million of legal accruals for settlements and fines. Net of directors' insurance but before $125 million of cyber insurance: that is our inference, because the company's table shows $1,138 million for 2019 and $401 million for 2018 before cyber insurance, which leaves $164 million for 2017. |
| [Equifax 8-K, fourth quarter 2019, legal accruals](https://www.sec.gov/Archives/edgar/data/33185/000003318520000004/a2019q48-kexhibit991.htm) | settlement_compensation | USD 800,900,000 (2019) | Settlements with consumers, regulators and shareholders, net of directors' insurance. A transfer. |
| [Equifax 8-K, technology and data security spending 2018 and 2019](https://www.sec.gov/Archives/edgar/data/33185/000003318520000004/a2019q48-kexhibit991.htm) | mitigation_post | USD 599,300,000 (2019) | $307.2 million in 2018 plus $292.1 million in 2019. The company says it includes transforming its technology infrastructure. |
| [Certum Group, on the final approval order](https://certumgroup.com/blog/casi/make-the-deal-sweeten-the-deal-the-appeal-of-injunctive-relief-remedies-in-class-wide-settlements) | settlement_compensation | USD 77,500,000 (2020) | Court-awarded fees of class counsel, paid out of the fund for consumers. |
