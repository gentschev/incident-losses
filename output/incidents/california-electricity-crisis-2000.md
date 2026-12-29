# California electricity crisis

`california-electricity-crisis-2000` · misconduct_legal · started 2000-05 · confidence low

A newly created wholesale power market failed: prices rose about tenfold, a large utility went bankrupt and there were 42 hours of rolling blackouts in 2001. Traders exploited the rules.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $29.7B | $45B | $71.9B |
| Loss to society | $789M | $1.56B | $14.5B |
| Loss to those harmed, lives and injuries priced | $29.7B | $45B | $71.9B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Higher prices paid by customers: victim_financial_loss | 28,909.4 | 43,455.0 | 57,455.1 | 0 | calculated |
| 2 | Blackouts and slower growth: output_loss | 229.1 | 458.2 | 9,091.0 | 1 | calculated |
| 3 | Extra cost of generation: other_loss | 401.8 | 630.9 | 3,800.0 | 1 | adjusted |
| 4 | Lawyers: legal_admin | 158.2 | 472.7 | 1,581.8 | 1 | calculated |

### 1. Higher prices paid by customers

Added energy cost of $40B over 2000 and 2001 (Weare, Public Policy Institute of California 2003). Borenstein, Bushnell and Wolak (2002) find that 21 percent of the rise was real production cost, which leaves $31.6B, and settlements returned about $7.7B, which leaves about $24B. The California Attorney General lists $8.74B, but that takes the Enron settlement at its face value of $1.52B; about $0.5B of it was likely paid (our estimate). Low takes only market power, 59 percent, less the refunds. High is before refunds. Generators and traders gained this money.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `added_cost * market_power - refunds` | 15,881,690,000 | 15,900,000,000 |
| central | `added_cost * (1 - production_share) - refunds` | 23,881,690,000 | 23,900,000,000 |
| high | `added_cost * (1 - production_share)` | 31,600,000,000 | 31,600,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 2. Blackouts and slower growth

Rolling blackouts of 42 hours with an average shortfall of 600 MW (Weare 2003) = 25,200 MWh. Central values it at $10,000 per MWh and low at $5,000. High is Weare's allowance of up to $5B for blackouts and slower growth together.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `blackout_hours * shortfall * value_low` | 126,000,000 | 126,000,000 |
| central | `blackout_hours * shortfall * value_central` | 252,000,000 | 252,000,000 |
| high | `total_high - added_cost` | 5,000,000,000 | 5,000,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 3. Extra cost of generation

Extra real cost of generation because plants were held back and dearer ones ran: about $0.35B for June to October 2000 (Borenstein, Bushnell and Wolak 2002). Low takes the larger of its two parts. High applies the same share of payments, 3.9 percent of $8.98B, to two years at about $27B a year (Weare 2003).

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `waste_imports` | 221,000,000 | 221,000,000 |
| central | `waste_instate + waste_imports` | 347,000,000 | 347,000,000 |
| high | `(waste_instate + waste_imports) / payments_summer * payments_year * 2` | 2,086,636,971 | 2,090,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 4. Lawyers

3 percent (1 to 10) of the $8.74B of refund settlements. It also has to cover the bankruptcy of Pacific Gas and Electric, whose professional fees were $33M by September 2001.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `legal_other_low * settlements_listed` | 87,413,100 | 87,000,000 |
| central | `legal_other_central * settlements_listed` | 262,239,300 | 260,000,000 |
| high | `legal_other_high * settlements_listed` | 874,131,000 | 870,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `added_cost` | 40,000,000,000 | USD | [Weare, Public Policy Institute of California, 2003](https://www.ppic.org/wp-content/uploads/content/pubs/report/R_103CWR.pdf) “This crisis has cost $40 billion in added energy costs over the last two years” 2000 and 2001. |
| `total_high` | 45,000,000,000 | USD | [Weare, Public Policy Institute of California, 2003](https://www.ppic.org/wp-content/uploads/content/pubs/report/R_103CWR.pdf) “conservatively, the total costs can be placed around $40 billion to $45 billion” With an allowance for blackouts and slower growth. |
| `production_share` | 0.21 | share of the rise | [Borenstein, Bushnell and Wolak, American Economic Review, 2002](https://www.aeaweb.org/articles?id=10.1257%2F000282802762024557) “21 percent of this increase was due to production costs, 20 percent to competitive rents, and 59 percent to market power” Rise from summer 1999 to summer 2000, applied to both years. |
| `market_power` | 0.59 | share of the rise | [Borenstein, Bushnell and Wolak, American Economic Review, 2002](https://www.aeaweb.org/articles?id=10.1257%2F000282802762024557) “21 percent of this increase was due to production costs, 20 percent to competitive rents, and 59 percent to market power” |
| `settlements_listed` | 8,741,310,000 | USD | [California Attorney General, energy settlements](https://oag.ca.gov/cfs/energy/money) “TOTAL \| $8,741,310,000” Paid over many years, partly as cheaper contracts. The page has no date. |
| `enron_listed` | 1,523,000,000 | USD | [California Attorney General, energy settlements](https://oag.ca.gov/cfs/energy/money) “Enron \| $1,523,000,000” Face value of a claim against a bankrupt company. |
| `enron_paid` | 500,000,000 | USD | **Our judgement.** Creditors of Enron got about 50 cents on the dollar, and the penalty in the settlement ranked behind other claims. Our estimate, rounded up. |
| `refunds` | 7,718,310,000 | USD | `settlements_listed - enron_listed + enron_paid` About $7.7B. |
| `blackout_hours` | 42 | hours | [Weare, Public Policy Institute of California, 2003](https://www.ppic.org/wp-content/uploads/content/pubs/report/R_103CWR.pdf) “involuntary rolling blackouts for a total of 42 hours of outages” |
| `shortfall` | 600 | MW | [Weare, Public Policy Institute of California, 2003](https://www.ppic.org/wp-content/uploads/content/pubs/report/R_103CWR.pdf) “average shortfall of 600 MW of electricity” |
| `value_central` | 10,000 | USD per MWh | **Our judgement.** Value of power not delivered. The middle of the range of $5,000 to $20,000 that this data set uses to check other blackouts. |
| `value_low` | 5,000 | USD per MWh | **Our judgement.** The lower end of the same range. |
| `waste_instate` | 126,000,000 | USD | [Borenstein, Bushnell and Wolak, working paper 102](https://haas.berkeley.edu/wp-content/uploads/archive/csemwp102.pdf) “Oligopoly Inefficiency – instate \| 31 \| 31 \| 126” June to October 2000. |
| `waste_imports` | 221,000,000 | USD | [Borenstein, Bushnell and Wolak, working paper 102](https://haas.berkeley.edu/wp-content/uploads/archive/csemwp102.pdf) “Oligopoly Inefficiency – imports \| 13 \| 24 \| 221” June to October 2000. |
| `payments_summer` | 8,980,000,000 | USD | [Borenstein, Bushnell and Wolak, American Economic Review, 2002](https://www.aeaweb.org/articles?id=10.1257%2F000282802762024557) “In summer 2000, wholesale electricity expenditures were $8.98 billion” June to October 2000. |
| `payments_year` | 27,000,000,000 | USD a year | [Weare, Public Policy Institute of California, 2003](https://www.ppic.org/wp-content/uploads/content/pubs/report/R_103CWR.pdf) “they were about $27 billion per year from 2000 through 2001” |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Higher prices paid by customers | The rise in prices counts as a loss to customers and as no loss to society. | Generators and traders gained the money. | Leave price rises out. *Disputed:* A reviewer would ask for one rule for price rises in all records. The Colonial Pipeline record leaves higher fuel prices out. | −$43.5B |
| Higher prices paid by customers | All of the rise except real production cost counts, also the part from fair competition. | Customers paid all of it. Only the real cost of production bought them something. | Count only market power. | −$14.6B |
| Higher prices paid by customers | Enron is taken at about $0.5B and not at $1.52B. | It was bankrupt and could not pay the face value. | Use the total as listed. | −$1.89B |
| Higher prices paid by customers | The shares of summer 2000 are used for both years. | No reason on record. |  |  |
| Blackouts and slower growth | Slower growth is only in the high case. | It was never measured well. | Add the allowance of Weare. | +$8.63B |
| Lawyers | The bankruptcy of Pacific Gas and Electric has no row of its own. | The share of the settlements also has to cover it. Its professional fees were $33M by September 2001. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Nearly all of the loss is money that moved from customers to generators and traders. The loss to society is about $1.6B: blackouts, extra generation cost and lawyers. The effect of the crisis on wider economic growth was never measured well and is only in the high case.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Public Policy Institute of California (Weare)](https://www.ppic.org/wp-content/uploads/content/pubs/report/R_103CWR.pdf) | total_economic | USD 40,000,000,000 to 45,000,000,000 (2001) | $40B of added energy cost in 2000-01 plus an allowance for blackouts and slower growth. Most of the $40B was paid to generators and traders, so it is largely a transfer |
| [California Attorney General, energy crisis settlements](https://oag.ca.gov/cfs/energy/money) | settlement_compensation | USD 8,741,310,000 (2001) | Refunds and settlements from sellers; part of it was paid in later years and in contracts. The page has no date, so the year is our estimate. |
| [Borenstein, Bushnell and Wolak, American Economic Review](https://www.aeaweb.org/articles?id=10.1257%2F000282802762024557) | victim_financial_loss | USD 8,980,000,000 (2000) | Wholesale spending in summer 2000. Of the rise from 1999, 21 percent was production cost, 20 percent competitive rent and 59 percent market power. |
