# US Tobacco Master Settlement Agreement

`tobacco-settlement-1998` · misconduct_legal · started 1998-11-23 · confidence low

Cigarette companies agreed to pay states for the public cost of treating smokers.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.34B | $10.2B | $15.6B |
| Loss to society | $3.34B | $10.2B | $15.6B |
| Loss to those harmed, lives and injuries priced | $3.34B | $10.2B | $15.6B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Fees awarded to lawyers in arbitration: legal_admin | 2,377.0 | 8,976.7 | 14,395.1 | 1 | adopted |
| 2 | Fees agreed directly with states: legal_admin | 966.4 | 1,208.0 | 1,208.0 | 1 | adopted |

### 1. Fees awarded to lawyers in arbitration

Lawyers of the states that chose arbitration were awarded about $6.08B (US Court of Appeals for the Sixth Circuit, Lorillard v. Chester Willcox, 2008). Payments are capped each year and spread over about 25 years, so they are taken at 2010 prices. Much of the award was a reward for risk and not the cost of work. Low is the work alone: about 300 lawyers for four full years at $500 an hour, in 2010 prices. High adds the companies' own lawyers, put at $600M a year in 1997 (Business Week), for the 4.5 years from the first suit by a state to the settlement. That figure covers all suits against the companies. The $206B settlement is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `states_lawyers*hours_per_lawyer*hourly_rate*cpi(1998,2010)` | 1,605,241,461 | 1,610,000,000 |
| central | `arbitration_fees` | 6,080,000,000 | 6,080,000,000 |
| high | `arbitration_fees+defence_per_year*defence_years*cpi(1997,2010)` | 9,747,843,281 | 9,750,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 2. Fees agreed directly with states

Fees agreed directly with about 21 states and territories, about $625M (same judgment). Low is the standard range for an amount paid, because part of the fee is a reward for risk and not the cost of work.

| | Formula | Gives | Stored, USD of 1999 |
|---|---|---|---|
| low | `agreed_fees*range_reported_low` | 500,000,000 | 500,000,000 |
| central | `agreed_fees` | 625,000,000 | 625,000,000 |
| high | `agreed_fees` | 625,000,000 | 625,000,000 |

To 2025 US dollars: multiply by 1.9327 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `arbitration_fees` | 6,080,000,000 | USD | [US Court of Appeals, Sixth Circuit, Lorillard v. Chester Willcox, 2008](http://www.ca6.uscourts.gov/opinions.pdf/08a0401p-06.pdf) “received a total award of approximately $6.08 billion” Lawyers of the states and territories that chose arbitration. |
| `agreed_fees` | 625,000,000 | USD | [US Court of Appeals, Sixth Circuit, Lorillard v. Chester Willcox, 2008](http://www.ca6.uscourts.gov/opinions.pdf/08a0401p-06.pdf) “approximately $625 million” About 21 states and territories. |
| `settlement` | 206,000,000,000 | USD | [Congressional Research Service, LSB10379](https://www.congress.gov/crs_external_products/LSB/PDF/LSB10379/LSB10379.2.pdf) “to pay approximately $206 billion over the first 25 years of the agreement” Not discounted. Used only for the alternative. |
| `states_lawyers` | 300 | lawyers | [US Chamber of Commerce, court brief, citing the Manhattan Institute, 2003](https://www.uschamber.com/assets/documents/Atlantic20Richfield20Company2C20et20al.20v.20County20of20Santa20Clara2C20California2C20et20al.2028NCLC20Brief20Supporting20Cert.29.pdf) “approximately 300 lawyers from 86 firms would earn up to $30 billion total over 25 years” Lawyers for all states, so slightly too many for this record. |
| `hours_per_lawyer` | 8,000 | hours | **Our judgement.** Four years of 2,000 hours, from the first suits of 1994 to the settlement of 1998, as if each lawyer did nothing else. A generous count. |
| `hourly_rate` | 500 | USD of 1998 | **Our judgement.** A high hourly rate for a senior US lawyer in 1998. Our assumption. |
| `defence_per_year` | 600,000,000 | USD a year | [Business Week, 8 June 1997](https://www.bloomberg.com/news/articles/1997-06-08/insurers-should-weigh-in-on-the-tobacco-talks) “With estimated annual legal defense costs of $600 million” All suits against the companies, not only those of the states. |
| `defence_years` | 4.5 | years | **Our judgement.** From the first suit by a state in May 1994 to the settlement in November 1998. |

Standard values from `data/cost_model.toml`: `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Fees awarded to lawyers in arbitration | Use the documented fees in place of the usual 3 percent of the settlement | A documented cost comes before the rule. 3 percent of the $206 billion settlement gives a similar sum. | Use the general rule | −$1.06B |
| Fees awarded to lawyers in arbitration | Price the arbitration fees at 2010 | Payments are capped each year and spread over about 25 years, so a middle year stands in for them. | Price them at 1998, which gives a higher figure in 2025 dollars | not worked out |
| the whole record | Count only the 46-state settlement | Four states settled earlier on separate terms. With them the fees came to $14.25 billion. | Count the fees of all states, $14.25 billion | not worked out |
| the whole record | Leave out the $206 billion settlement | It moves money from the companies, and through higher prices from smokers, to the states. The harm from smoking is in another record. |  |  |
| Fees awarded to lawyers in arbitration | Treat the full award as the cost of legal work in the central value | The rule of the data set takes the documented cost. The award was paid for risk as well as work, and no record of hours was read. | Count only the work at an hourly rate *Disputed:* A reviewer could call most of the award a transfer to the lawyers. | −$6.61B |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 in this record. It holds the legal cost of the settlement; illness from smoking is in tobacco-us-1950.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The settlement is a transfer, and smokers paid most of it through higher prices. The harm from smoking is in tobacco-us-1950. This record holds only the legal cost. Four states settled earlier on separate terms; with them the fees awarded to the states' lawyers came to $14.25 billion.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Congressional Research Service](https://www.congress.gov/crs_external_products/LSB/PDF/LSB10379/LSB10379.2.pdf) | settlement_compensation | USD 206,000,000,000 (1998) | Payments over the first 25 years, not discounted. Paid mainly by smokers through higher prices. |
| [US Court of Appeals, Sixth Circuit, Lorillard v. Chester Willcox](http://www.ca6.uscourts.gov/opinions.pdf/08a0401p-06.pdf) | other | USD 6,080,000,000 (2010) | Fees awarded to lawyers of the states that chose arbitration under the 46-state settlement. Paid over about 25 years. A further $625M was agreed with other states. With the states that settled earlier the total is $14.25B. |
