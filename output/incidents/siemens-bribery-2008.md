# Siemens bribery

`siemens-bribery-2008` · misconduct_legal · started 2006-11 · confidence medium

A large engineering group paid bribes for contracts in many countries.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.25B | $2.07B | $2.4B |
| Loss to society | $1.25B | $2.07B | $2.4B |
| Loss to those harmed, lives and injuries priced | $1.25B | $2.07B | $2.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Outside advisers, year to September 2007: legal_admin | 446.9 | 738.4 | 738.4 | 1 | adopted |
| 2 | Outside advisers, two years to September 2009: legal_admin | 798.3 | 1,330.5 | 1,662.6 | 1 | adopted |
| 3 | Overpayment by public buyers: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Outside advisers, year to September 2007

Outside lawyers, auditors and advisers in the year to September 2007 (Siemens annual report on Form 20-F, 2008). Some of it paid for new controls; low takes off 40 percent for that (our assumption).

| | Formula | Gives | Stored, EUR of 2007 |
|---|---|---|---|
| low | `advisers_2007*(1-controls_share)` | 208,200,000 | 210,000,000 |
| central | `advisers_2007` | 347,000,000 | 347,000,000 |
| high | `advisers_2007` | 347,000,000 | 347,000,000 |

To 2025 US dollars: divide by 0.7297 EUR for a dollar, then multiply by 1.5527 (US consumer prices).

### 2. Outside advisers, two years to September 2009

The same cost in the two years to September 2009: 510M euros in the first (annual report 2008) and 95M in the second (annual report 2009). Low takes off 40 percent for new controls (our assumption). High is the standard range for a booked cost, because the monitor stayed for up to four years and the company's own staff time is not in the figures.

| | Formula | Gives | Stored, EUR of 2008 |
|---|---|---|---|
| low | `(advisers_2008+advisers_2009)*(1-controls_share)` | 363,000,000 | 363,000,000 |
| central | `advisers_2008+advisers_2009` | 605,000,000 | 605,000,000 |
| high | `(advisers_2008+advisers_2009)*range_reported_high` | 756,250,000 | 756,000,000 |

To 2025 US dollars: divide by 0.6799 EUR for a dollar, then multiply by 1.4953 (US consumer prices).

### 3. Overpayment by public buyers

Public buyers paid more for contracts won with more than $1.4B of bribes. The overpayment was not measured. Fines of $1.6B are not a measure of it.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `advisers_2007` | 347,000,000 | EUR | [Siemens, annual report 2008 (Form 20-F)](https://www.sec.gov/Archives/edgar/data/1135644/000132693208000323/f02099e20vf.htm) “€510 million in fiscal 2008 compared to €347 million in the prior year” Outside lawyers, auditors and advisers. Includes work on new controls. |
| `advisers_2008` | 510,000,000 | EUR | [Siemens, annual report 2008 (Form 20-F)](https://www.sec.gov/Archives/edgar/data/1135644/000132693208000323/f02099e20vf.htm) “€510 million in fiscal 2008 compared to €347 million in the prior year” Outside lawyers, auditors and advisers. Includes work on new controls. |
| `controls_share` | 0.4 | share | **Our judgement.** Part of the advisers' work built new controls, which the data set does not count as a loss. The filing does not split it. 40 percent is our assumption, used in the low value only. |
| `advisers_2009` | 95,000,000 | EUR | [Siemens, annual report 2009 (Form 20-F)](https://www.sec.gov/Archives/edgar/data/1135644/000095012309068324/f03197e20vf.htm) “activities fell to €95 million in fiscal 2009 from €430 million a year earlier” The report for 2009 gives 430 million for 2008 on this narrower count, against 510 million in the report for 2008. So 95 million may leave out a part. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | Use the costs in the filing in place of the usual 3 percent of the fines | A documented cost comes before the rule. 3 percent of the $1.6 billion of fines would be only $48 million. |  |  |
| Overpayment by public buyers | Leave blank what public buyers overpaid | The bribes were more than $1.4 billion, but the overpayment was not measured. The fines do not measure it either. | Take the bribes as a floor for the overpayment | not worked out |
| the whole record | Treat the case as one event dated November 2006 | It is dated by when it was found. The conduct began in 2001. | Class it as a programme that ran for several years *Disputed:* A reviewer would not class a fraud of many years as an event. | not worked out |
| Outside advisers, two years to September 2009 | Count all adviser costs as legal cost in the central value | The filings give one sum for investigations and new controls and do not split it. | Take off the assumed 40 percent for new controls | −$532M |
| the whole record | Count the three years to September 2009 | Costs fell by four fifths in 2009, and the parts read of the report for 2010 name no such cost for that year. | Read the later reports and add the cost of the monitor | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: business misconduct with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The legal cost is what the company paid outside advisers in 2007 and 2008; part of it built new controls. US authorities put the bribes at more than $1.4 billion. How much more public buyers paid as a result was not measured. Dated by when it was found or collapsed; the conduct began in 2001.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Department of Justice](https://www.justice.gov/opa/pr/2008/December/08-crm-1105.html) | fine_penalty | USD 1,600,000,000 (2008) | Fines and disgorged profits in the US and Germany. |
| [Siemens annual report 2008 (Form 20-F)](https://www.sec.gov/Archives/edgar/data/1135644/000132693208000323/f02099e20vf.htm) | other | EUR 510,000,000 (2008) | Outside advisers for investigations and new controls, year to September 2008; 347M euros in the year before. |
