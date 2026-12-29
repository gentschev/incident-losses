# Marks & Spencer and Co-op ransomware attacks

`ms-coop-retail-attacks-2025` · cyber · started 2025-04-17 · confidence medium

Attackers posing as staff got help-desk passwords at two British retailers. M&S stopped online clothing orders for seven weeks and Co-op shelves ran short.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $618M | $679M | $747M |
| Loss to society | $257M | $298M | $337M |
| Loss to those harmed, lives and injuries priced | $618M | $679M | $747M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Incident response and recovery costs: response_cleanup | 136.9 | 171.2 | 200.1 | 1 | adjusted |
| 2 | Lost profit at both retailers: business_interruption | 480.6 | 508.2 | 546.4 | 0.25 | adopted |

### 1. Incident response and recovery costs

M&S £109.3 million and Co-op £21 million, as booked. Low takes off a fifth, the standard for booked costs. High uses the full M&S £131.3 million; the difference is risk management work that looks like prevention.

| | Formula | Gives | Stored, GBP of 2025 |
|---|---|---|---|
| low | `(ms_response + coop_costs) * range_reported_low` | 104,240,000 | 104,000,000 |
| central | `ms_response + coop_costs` | 130,300,000 | 130,000,000 |
| high | `ms_all + coop_costs` | 152,300,000 | 152,000,000 |

To 2025 US dollars: divide by 0.7595 GBP for a dollar, then multiply by 1.0000 (US consumer prices).

### 2. Lost profit at both retailers

The companies' own statements of lost profit: M&S about £300 million of operating profit before savings and insurance (May 2025), Co-op £86 million. Low and high use the M&S accounts instead. Profit for the half year to September 2025 fell £229 million after £100 million of insurance, so £329 million (high). Over £50 million of that was new taxes and levies (taken off in low). M&S books its incident costs apart, so they are not counted twice. Shoppers could go to other shops at once, so the share is 0.25.

| | Formula | Gives | Stored, GBP of 2025 |
|---|---|---|---|
| low | `ms_fall + ms_insurance - ms_new_taxes + coop_margin` | 365,000,000 | 365,000,000 |
| central | `ms_profit + coop_margin` | 386,000,000 | 386,000,000 |
| high | `ms_fall + ms_insurance + coop_margin` | 415,000,000 | 415,000,000 |

To 2025 US dollars: divide by 0.7595 GBP for a dollar, then multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `ms_response` | 109,300,000 | GBP | [Marks & Spencer financial statements to March 2026](https://corporate.marksandspencer.com/newsroom/press-releases/full-year-results-52-weeks-ended-28-march-2026) “£109.3m of these costs related to immediate incident systems response and recovery” |
| `ms_all` | 131,300,000 | GBP | [Marks & Spencer results, year to March 2026](https://corporate.marksandspencer.com/newsroom/press-releases/full-year-results-52-weeks-ended-28-march-2026) “£131.3m of incident-related costs” All incident costs. |
| `coop_costs` | 21,000,000 | GBP | [Co-op annual report 2025](https://downloads.ctfassets.net/5ywmq66472jr/3vZ3dF7zxBuI6vY9i0wOK/f4397c01e12ffaa374753c9f38bf0aa6/Co-op_Group_Annual_Report_2025.pdf) “Non-recurring incremental costs of £21m” |
| `ms_profit` | 300,000,000 | GBP | [Marks & Spencer, May 2025, quoted by the Cyber Monitoring Centre](https://cybermonitoringcentre.com/2025/06/20/cyber-monitoring-centre-statement-on-ransomware-incidents-in-the-retail-sector-june-2025/) “c.£300m for 2025/26, which will be reduced through management of costs, insurance and trading actions” Operating profit, before savings and insurance. |
| `coop_margin` | 86,000,000 | GBP | [Co-op annual report 2025](https://downloads.ctfassets.net/5ywmq66472jr/3vZ3dF7zxBuI6vY9i0wOK/f4397c01e12ffaa374753c9f38bf0aa6/Co-op_Group_Annual_Report_2025.pdf) “Sales and gross margin estimated impact of £285m and £86m” |
| `ms_fall` | 229,000,000 | GBP | [Marks & Spencer half-year results 2025/26](https://corporate.marksandspencer.com/sites/marksandspencer/files/2025-11/marks-and-spencer-hy-2526-rns.pdf) “adjusted profit before tax of £184.1m declined by £229.0m versus the prior year” Half year to September 2025. |
| `ms_insurance` | 100,000,000 | GBP | [Marks & Spencer half-year results 2025/26](https://corporate.marksandspencer.com/sites/marksandspencer/files/2025-11/m-and-s-half-year-results-2025-26.pdf) “partly offset by £100.0m of related insurance proceeds taken centrally” Inside the profit, so added back. |
| `ms_new_taxes` | 50,000,000 | GBP | [Marks & Spencer half-year results 2025/26](https://corporate.marksandspencer.com/sites/marksandspencer/files/2025-11/marks-and-spencer-hy-2526-rns.pdf) “significant new cost increases of over £50m” New packaging levy and payroll tax. |

Standard values from `data/cost_model.toml`: `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Incident response and recovery costs | Risk management and adviser work is left out of the central case. | It looks like prevention. | Use the full M&S figure. | +$29.4M |
| Lost profit at both retailers | A quarter is a loss to society. | Shoppers could go to other shops at once. | *Disputed:* A reviewer would use one treatment of competitor substitution across retail and hotel records. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The loss to the two companies is above the Cyber Monitoring Centre range of £270 to 440 million. The loss to society is lower because most shoppers bought elsewhere.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Cyber Monitoring Centre](https://cybermonitoringcentre.com/2025/06/20/cyber-monitoring-centre-statement-on-ransomware-incidents-in-the-retail-sector-june-2025/) | total_economic | GBP 270,000,000 to 440,000,000 (2025) | Lost sales margin at both retailers, franchisees and suppliers plus response costs. Made two months in. Does not net off gains at rivals. |
| [Marks & Spencer results, year to March 2026](https://corporate.marksandspencer.com/newsroom/press-releases/full-year-results-52-weeks-ended-28-march-2026) | response_cleanup | GBP 131,300,000 (2026) | Recovery and adviser costs only; £109.3 million was for the immediate response. Lost profit is separate: clothing and home operating profit fell from £478.0 million to £213.4 million. Insurance paid £100 million. |
| [Co-op annual report 2025](https://downloads.ctfassets.net/5ywmq66472jr/3vZ3dF7zxBuI6vY9i0wOK/f4397c01e12ffaa374753c9f38bf0aa6/Co-op_Group_Annual_Report_2025.pdf) | other | GBP 107,000,000 (2025) | £86 million of lost margin on £285 million of lost sales, and £21 million of costs. Compared with the company's own forecast. |
| [Marks & Spencer half-year results to September 2025](https://corporate.marksandspencer.com/sites/marksandspencer/files/2025-11/marks-and-spencer-hy-2526-rns.pdf) | business_interruption | GBP 229,000,000 (2025) | Fall in adjusted profit before tax after £100 million of insurance income. Includes over £50 million of new taxes and levies unrelated to the attack. |
