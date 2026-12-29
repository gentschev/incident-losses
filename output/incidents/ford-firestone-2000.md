# Ford Explorer / Firestone tyre failures

`ford-firestone-2000` · transport · started 2000-08 · confidence medium

Tyre tread separation and rollovers, two recalls.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.05B | $6.56B | $9.69B |
| Loss to society | $5.05B | $6.56B | $9.69B |
| Loss to those harmed, lives and injuries priced | $5.61B | $7.92B | $14.7B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Tyre replacement at both firms: response_cleanup | 4,891.0 | 5,800.1 | 8,181.9 | 1 | calculated |
| 2 | Vehicles wrecked in crashes: property_damage | 8.7 | 21.8 | 54.5 | 1 | calculated |
| 3 | Settlements with victims: death_injury_compensation (beside the loss, not added) | 1,478.2 | 2,945.5 | 4,418.2 | 0 | calculated |
| 4 | Lawyers and administration: legal_admin | 147.8 | 736.4 | 1,456.4 | 1 | calculated |

### 1. Tyre replacement at both firms

All amounts are before tax. Ford, second recall in 2001: its forecast was $3 billion and its later annual reports say about $2 billion; central is the middle. This includes some profit lost while plants stopped, so there is no separate row. Ford, first recall in 2000: half of the $500 million effect, the cost of speeding the recall; the other half was lost production that was to be made up. Bridgestone says it spent about $440 million on the recall. Low uses the $2 billion. High uses the $3 billion, the whole effect in 2000, and the more than $1 billion that a press report gives for Bridgestone. The $240 million that Bridgestone paid Ford in 2005 moves the cost from one firm to the other and is not added. Recalled tyres were defective, so their replacement counts.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `ford_2001_low + ford_2000_effect * recall_half + bridgestone_spent` | 2,690,000,000 | 2,690,000,000 |
| central | `mean(ford_2001_low, ford_2001_high) + ford_2000_effect * recall_half + bridgestone_spent` | 3,190,000,000 | 3,190,000,000 |
| high | `ford_2001_high + ford_2000_effect + bridgestone_high` | 4,500,000,000 | 4,500,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 2. Vehicles wrecked in crashes

About 1,000 crashes with a death or injury (271 deaths, 800 injuries) at about $12,000 per vehicle = $12M. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `(crashes * vehicle_value) * range_allowance_low` | 4,800,000 | 4,800,000 |
| central | `crashes * vehicle_value` | 12,000,000 | 12,000,000 |
| high | `(crashes * vehicle_value) * range_allowance_high` | 30,000,000 | 30,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 3. Settlements with victims

Settlements with victims by both firms. No total was published. Lawyers and experts said in 2001 that the two firms paid $3 million to $6 million for a death in most cases. Central is 271 deaths at $4.5 million plus about 800 injured at an assumed $500,000 on average, $1.6 billion. Low is the deaths alone at $3 million. High is $6 million a death and $1 million an injured person. Check: Firestone alone set aside $800 million for such claims, and the two firms had settled about 1,300 cases by late 2003. The $590 million often given for Ford is what plaintiffs asked for in suits that named an amount.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `payments_low` | 813,000,000 | 813,000,000 |
| central | `payments_central` | 1,619,500,000 | 1,620,000,000 |
| high | `payments_high` | 2,426,000,000 | 2,430,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 4. Lawyers and administration

Lawyers and administration: 25 percent (10 to 33) of the payments to victims, the rate for injury suits in US courts.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `(payments_low) * legal_injury_low` | 81,300,000 | 81,300,000 |
| central | `(payments_central) * legal_injury_central` | 404,875,000 | 405,000,000 |
| high | `(payments_high) * legal_injury_high` | 800,580,000 | 801,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `ford_2001_low` | 2,000,000,000 | USD | [Ford 10-K, fiscal 2002 and 2003](https://www.sec.gov/Archives/edgar/data/37996/000095012404000885/k83502e10vk.htm) "About $2 billion" for the replacement of about 13 million tyres in 2001, in a discussion of profit before tax. |
| `ford_2001_high` | 3,000,000,000 | USD | [CBS News and AP, 2005, on the forecast of May 2001](https://www.cbsnews.com/news/firestone-tire-settles-with-ford/) Forecast before tax; $2.1 billion after tax. The report says that Ford spent significantly less. |
| `ford_2000_effect` | 500,000,000 | USD | [Ford quarterly report, third quarter 2000](https://www.sec.gov/Archives/edgar/data/37996/000003799600000109/0000037996-00-000109.txt) “approximately $300 million ($500 million pre-tax), about one-half of which includes lost profits from a three-week production shut-down” First recall, before tax. |
| `recall_half` | 0.5 | share | **Our judgement.** Half was cost of speeding the recall. The other half was profit lost in a three-week stop, which Ford expected to make up in the next quarter. |
| `bridgestone_high` | 1,000,000,000 | USD | [NBC News, 2005](https://www.nbcnews.com/id/wbna9672183) More than $1 billion of costs related to the recall. It may include suits and payments to Ford. |
| `bridgestone_spent` | 440,000,000 | USD | [CBS News, 2005](https://www.cbsnews.com/news/firestone-tire-settles-with-ford/) “Bridgestone has spent about $440 million on recall-related costs” Costs related to the recall, up to 2005. |
| `crashes` | 1,000 | vehicles | **Our judgement.** About 1,000 crashes with a death or injury, from 271 deaths and 800 injuries, one vehicle each. |
| `vehicle_value` | 12,000 | USD a vehicle | **Our judgement.** Value of a wrecked vehicle. No source on record. |
| `payments_low` | 813,000,000 | USD | `deaths * death_low` Deaths only. |
| `payments_central` | 1,619,500,000 | USD | `deaths * mean(death_low, death_high) + injured * injury_each` Deaths and injured. |
| `payments_high` | 2,426,000,000 | USD | `deaths * death_high + injured * injury_each_high` Deaths and injured. |
| `deaths` | 271 | people | [Attorney General of Washington State, on the settlement with Ford](https://www.atg.wa.gov/news/news-releases/state-settles-ford-suv-rollover-case) “linked to rollover accidents and 271 deaths and 700 injuries nationwide” |
| `injured` | 800 | people | Count of the US road safety agency, as given in the basis (no link kept) About 800 injured. |
| `death_low` | 3,000,000 | USD a death | [Detroit News, 2001, on the web page of a law firm](https://colson.com/press-mentions/ford-settles-tire-lawsuits-quietly) “usually between $3 million and $6 million in the majority of cases where a death is involved” Experts and lawyers in the cases, both firms together. |
| `death_high` | 6,000,000 | USD a death | [Detroit News, 2001, on the web page of a law firm](https://colson.com/press-mentions/ford-settles-tire-lawsuits-quietly) “usually between $3 million and $6 million in the majority of cases where a death is involved” Experts and lawyers in the cases, both firms together. |
| `injury_each` | 500,000 | USD a person | **Our judgement.** Allowance. Average over all injured. Paralysed victims got $10 million and more; most others were hurt lightly or did not sue. |
| `injury_each_high` | 1,000,000 | USD a person | **Our judgement.** Allowance. Twice the central case. |
| `firestone_reserve` | 800,000,000 | USD | [Suk Law Firm](https://www.suklawfirm.com/lawsuit-driven-car-safety-shredding-firestone-tires-and-ford-explorer-rollovers) “Firestone set aside $800 million to handle tire-recall related claims” For one of the two firms. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Tyre replacement at both firms | Replacing the recalled tyres counts as loss. | They were defective products, so replacing them is a cost of the defect. | Count only the first recall, shared by both firms and put at over $1B. | not worked out |
| Tyre replacement at both firms | The middle of Ford's forecast and its later figure is used. | Ford forecast $3 billion before tax and wrote about $2 billion in later annual reports, and a press report says it spent significantly less than forecast. It is not clear whether the later figure is before tax, so neither is taken alone. | Ford's $2 billion plus the $440 million of Bridgestone. | −$1.36B |
| Vehicles wrecked in crashes | One vehicle per death or injury, rounded to 1,000. | No count of crashes was used. |  |  |
| Settlements with victims | Payments to victims are built from deaths and injured times a typical settlement. | No total was published. All deaths and injuries on the federal list are taken as paid, which may be too many. |  |  |
| Tyre replacement at both firms | The $240 million that Bridgestone paid Ford in 2005 is not added. | It moves a cost that is already counted at Ford. |  |  |
| Settlements with victims | The $800 million that Firestone set aside is a check and not the amount. | It covers one of the two firms and may hold more than injury claims. | Take it as the total for both. | −$1.49B |

## Lives and injuries

Deaths: 271 / 271 / 271 (low / central / high). Reuters via Auto Channel/CBS

Serious injuries: not known / not known / 800 (low / central / high). More than 800 injuries, severity not stated, so the central count is open

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Los Angeles Times](https://www.latimes.com/archives/la-xpm-2001-may-23-fi-1362-story.html) | response_cleanup | USD 3,000,000,000 (2001) | Ford's forecast; later said significantly less. |
| [CBS News (Bridgestone)](https://www.cbsnews.com/news/firestone-tire-settles-with-ford/) | response_cleanup | USD 440,000,000 (2005) | Bridgestone recall. |
| [Kiplinger](https://www.kiplinger.com/slideshow/investing/t052-s000-10-biggest-product-recalls-of-all-time/index.html) | total_economic | USD 5,600,000,000 (2001) | Ford plus Bridgestone, includes lawsuits. |
| [Ford second quarter 2001 filing](https://www.sec.gov/Archives/edgar/data/37996/000003799601500028/e072401.txt) | response_cleanup | USD 2,000,000,000 (2001) | Before tax; includes profit lost on vehicles not built. |
| [CNN](http://www.cnn.com/2001/BUSINESS/05/22/ford/index.html) | response_cleanup | USD 1,000,000,000 (2000) | First recall, shared by Ford and Firestone. |
