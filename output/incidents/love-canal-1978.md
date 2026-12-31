# Love Canal toxic waste contamination

`love-canal-1978` · environmental · started 1978 · confidence medium

Buried chemical waste surfaced under a neighbourhood; about 1,000 families were relocated.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $687M | $1.02B | $1.33B |
| Loss to society | $687M | $1.02B | $1.33B |
| Loss to those harmed, lives and injuries priced | $687M | $1.02B | $1.33B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Studies, clean-up and buying out families: response_cleanup | 677.6 | 985.6 | 1,232.0 | 1 | adopted |
| 2 | Lawyers and court: legal_admin | 9.9 | 29.6 | 98.6 | 1 | assumed |

### 1. Studies, clean-up and buying out families

Studies, clean-up and buying out about 1,000 families: close to $400M over 21 years (New York Times 2004, when the site came off the national list). Low is the $275M spent by 1990 (Seattle Times). High is 1.25 times the central amount. All of it is priced in 1990 dollars, because the yearly spending was not found.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `cleanup_1990` | 275,000,000 | 275,000,000 |
| central | `cleanup` | 400,000,000 | 400,000,000 |
| high | `cleanup * range_reported_high` | 500,000,000 | 500,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 2. Lawyers and court

3 percent (1 to 10) of the clean-up cost. The company repaid much of it in settlements: $98M to the state in 1994 and $129M to the federal government in 1995.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `legal_other_low * cleanup` | 4,000,000 | 4,000,000 |
| central | `legal_other_central * cleanup` | 12,000,000 | 12,000,000 |
| high | `legal_other_high * cleanup` | 40,000,000 | 40,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cleanup_1990` | 275,000,000 | USD | [Seattle Times, 24 June 1990](https://archive.seattletimes.com/archive/19900624/1078794/move-is-on-to-reoccupy-love-canal-ghost-town) “about $275 million” Studies, clean-up and buyout to 1990. Work went on until 1999. |
| `cleanup` | 400,000,000 | USD | [New York Times, 18 March 2004](https://web.archive.org/web/20170217204323/https://www.nytimes.com/2004/03/18/nyregion/love-canal-declared-clean-ending-toxic-horror.html) “took 21 years and cost close to $400 million” The whole clean-up, 1978 to 1999. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Studies, clean-up and buying out families | The $400M given in 2004 is used and not the $275M of 1990. | The clean-up went on for nine more years after 1990. One magazine says that $400M was the total cost of the company with its suits, but the newspaper of 2004 and later accounts give it as the cost of the clean-up. | Use the amount of 1990. | −$317M |
| Lawyers and court | 3 percent of the clean-up cost stands in for the legal cost. | The legal cost was not found. The settlements with the state and the federal government repaid the clean-up. About $20M went to former residents in 1983 (https://www.ebsco.com/research-starters/law/love-canal-residents-sue-chemical-company). | Add a quarter of the payments to residents. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none established

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Seattle Times](https://archive.seattletimes.com/archive/19900624/1078794/move-is-on-to-reoccupy-love-canal-ghost-town) | response_cleanup | USD 275,000,000 (1990) | Studies, cleanup and buyout |
