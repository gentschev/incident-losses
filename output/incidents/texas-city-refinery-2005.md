# BP Texas City refinery explosion

`texas-city-refinery-2005` · industrial · started 2005-03-23 · confidence low

An isomerisation unit overfilled during startup and exploded.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.48B | $2.71B | $3.71B |
| Loss to society | $706M | $1.39B | $1.79B |
| Loss to those harmed, lives and injuries priced | $1.52B | $2.78B | $4.19B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to the refinery: property_damage | 197.8 | 329.7 | 329.7 | 1 | adopted |
| 2 | Lost profit in 2006: business_interruption | 1,038.1 | 1,756.7 | 2,555.2 | 0.25 | adjusted |
| 3 | Legal cost of the injury claims: legal_admin | 248.4 | 621.1 | 822.9 | 1 | calculated |
| 4 | Payments for deaths and injuries: death_injury_compensation (beside the loss, not added) | 2,484.3 | 2,484.3 | 3,260.7 | 0 | adopted |

### 1. Damage to the refinery

Marsh, 100 Largest Losses, 29th edition: original loss of $200M for property, debris removal and clean-up, in prices of 2005. It replaces the inflation-adjusted figure, which used a refinery cost index. Nothing is deducted for age in the central value because the source gives no age; low takes off 40 percent for a partly worn plant (our assumption).

| | Formula | Gives | Stored, USD of 2005 |
|---|---|---|---|
| low | `property_marsh*(1-worn_share)` | 120,000,000 | 120,000,000 |
| central | `property_marsh` | 200,000,000 | 200,000,000 |
| high | `property_marsh` | 200,000,000 | 200,000,000 |

To 2025 US dollars: multiply by 1.6485 (US consumer prices).

### 2. Lost profit in 2006

BP's annual report for 2006: Texas City cut profit by about $1.1B against 2005 while it was brought back in stages. Low is the first quarter of 2006 alone ($650M, BP). High compares with 2004, the last full year: the plant then made about $200M a quarter and in the third quarter of 2006 lost $200M (Energy Intelligence, 2006), which is $1.6B if all four quarters of 2006 were like that. All three values are for 2006 only. The full stop from September 2005 was ordered for Hurricane Rita, so the losses of 2005 are left out. 2006 is counted because BP kept units shut for safety repairs that followed the explosion. Share 0.25: other refineries served the customers.

| | Formula | Gives | Stored, USD of 2006 |
|---|---|---|---|
| low | `lost_profit_q1` | 650,000,000 | 650,000,000 |
| central | `lost_profit_2006` | 1,100,000,000 | 1,100,000,000 |
| high | `4*(loss_q3_2006+profit_quarter_2004)` | 1,600,000,000 | 1,600,000,000 |

To 2025 US dollars: multiply by 1.5970 (US consumer prices).

### 3. Legal cost of the injury claims

Rule of this data set: 25 percent (10 to 33 percent) of payments won in US injury suits, here the $1.6B BP had set aside for deaths and injuries by 2007.

| | Formula | Gives | Stored, USD of 2007 |
|---|---|---|---|
| low | `victim_provision*legal_injury_low` | 160,000,000 | 160,000,000 |
| central | `victim_provision*legal_injury_central` | 400,000,000 | 400,000,000 |
| high | `victim_provision*legal_injury_high` | 528,000,000 | 530,000,000 |

To 2025 US dollars: multiply by 1.5527 (US consumer prices).

### 4. Payments for deaths and injuries

BP had set aside $1.6B for death and injury claims by 2007. High is the $2.1B of civil settlements given on Wikipedia.

| | Formula | Gives | Stored, USD of 2007 |
|---|---|---|---|
| low | `victim_provision` | 1,600,000,000 | 1,600,000,000 |
| central | `victim_provision` | 1,600,000,000 | 1,600,000,000 |
| high | `settlements_later` | 2,100,000,000 | 2,100,000,000 |

To 2025 US dollars: multiply by 1.5527 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `property_marsh` | 200,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “The actual property damage loss as quantified at the time of occurrence” Original loss value in US dollars of 2005. Covers property, debris removal and clean-up. Leaves out lost trade, injuries and liability. The quote is the definition of the column; the amount stands in the table entry for this accident. |
| `worn_share` | 0.4 | share | **Our judgement.** Low takes off 40 percent for a partly worn plant. The source gives no age, so this is an assumption, used in the low value only. |
| `lost_profit_q1` | 650,000,000 | USD | [BP, first quarter results 2006 (Form 6-K)](https://www.sec.gov/Archives/edgar/data/313807/000119163806000904/bp200604256k.txt) “some $650 million” First quarter of 2006 against the first quarter of 2005. Includes the effect on related businesses and the cost of restarting. |
| `lost_profit_2006` | 1,100,000,000 | USD | [BP, annual report 2006 (Form 20-F)](https://www.sec.gov/Archives/edgar/data/313807/000115697307000346/b848881-20f.htm) “a reduction of around $1.1 billion due to the impact of the progressive recommissioning of Texas City during the year” 2006 against 2005. |
| `press_top` | 2,400,000,000 | USD | [Energy Intelligence, 2006](https://www.energyintel.com/0000017b-a7ad-de4c-a17b-e7ef7f260000) “anywhere between $1.2 billion-$2.4 billion in lost profits and actual losses in the six quarters since the accident” Top of the range for April 2005 to September 2006, so it holds three quarters of 2005. Used only for the alternative. |
| `press_bottom` | 1,200,000,000 | USD | [Energy Intelligence, 2006](https://www.energyintel.com/0000017b-a7ad-de4c-a17b-e7ef7f260000) “anywhere between $1.2 billion-$2.4 billion in lost profits and actual losses in the six quarters since the accident” Used only for the alternative. |
| `victim_provision` | 1,600,000,000 | USD | [BP, third quarter results 2007 (Form 6-K)](https://www.sec.gov/Archives/edgar/data/313807/000119163807002621/bp200710256k.txt) “$1.6 billion” Set aside for claims after the explosion, mostly deaths and injuries. |
| `settlements_later` | 2,100,000,000 | USD | [Wikipedia, Texas City refinery explosion](https://en.wikipedia.org/wiki/Texas_City_refinery_explosion) “at least around $2.1 billion in civil settlements” The page is the only source read for this total. |
| `loss_q3_2006` | 200,000,000 | USD a quarter | [Energy Intelligence, 7 November 2006](https://www.energyintel.com/0000017b-a7ad-de4c-a17b-e7ef7f260000) “The plant lost $200 million pretax in the third quarter” Third quarter of 2006. |
| `profit_quarter_2004` | 200,000,000 | USD a quarter | [Energy Intelligence, 7 November 2006](https://www.energyintel.com/0000017b-a7ad-de4c-a17b-e7ef7f260000) “was making roughly that amount per quarter pretax during its last full year in operation, 2004” |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost profit in 2006 | Count 2006 only | The full stop from September 2005 was ordered for Hurricane Rita, so the losses of 2005 are left out. In 2006 units stayed shut for safety repairs that followed the explosion. BP did not separate the two causes. | Use the middle of the press range for the six quarters to September 2006 | +$1.12B |
| Legal cost of the injury claims | Apply the 25 percent rule for US injury suits to the whole provision | The provision is mostly for death and injury claims. No figure for the real legal cost was read. | Use the low rate | −$373M |
| Damage to the refinery | Use $200 million from Marsh | Marsh states what its figure covers. The totals of $1.5 billion from the Chemical Safety Board and IChemE are not broken down and probably include payments to victims. |  |  |
| Damage to the refinery | Deduct nothing for age in the central value | The source gives no age for the plant. | Take off the 40 percent used in the low value | −$132M |
| the whole record | Leave out the $1 billion programme to renew the refinery | It is prevention after the event, which the data set does not count. |  |  |
| Lost profit in 2006 | Use the fall in profit against 2005 as the loss | It is the figure that BP reports. But 2005 was already cut by the explosion and the hurricane. | Compare with 2004, the last full year before the explosion | +$799M |

## Lives and injuries

Deaths: 15 / 15 / 15 (low / central / high). workers

Serious injuries: not known / not known / 180 (low / central / high). 180 injured of all severities (Chemical Safety Board, 2007). No count of people admitted to hospital was found.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Payments for deaths and injuries are shown beside the loss. Lost profit is counted for 2006 only. The refinery was fully shut in September 2005 for Hurricane Rita, and BP did not separate the two causes, so the size of this part depends on a judgement.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BP 6-K (SEC)](https://www.sec.gov/Archives/edgar/data/313807/000119163807002621/bp200710256k.txt) | settlement_compensation | USD 1,600,000,000 (2007) | Provision for victim compensation; mostly death and injury claims |
| [IChemE, Learning Lessons from Major Incidents](https://www.icheme.org/media/24872/learning-lessons-from-major-incidents.pdf) | total_economic | USD 1,500,000,000 (2007) | Method not stated |
| [BP 6-K (SEC)](https://www.sec.gov/Archives/edgar/data/313807/000119163807002621/bp200710256k.txt) | mitigation_post | USD 1,000,000,000 (2007) | Refinery renewal programme |
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 361,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$200M; excludes business interruption, deaths, liability |
| [BP annual report 2006 (Form 20-F)](https://www.sec.gov/Archives/edgar/data/313807/000115697307000346/b848881-20f.htm) | business_interruption | USD 1,100,000,000 (2006) | Fall in profit in 2006 against 2005, after a full stop ordered for Hurricane Rita and repairs that followed the explosion. |
| [US Chemical Safety Board, final report](https://www.csb.gov/assets/1/20/csbfinalreportbp.pdf) | total_economic | USD 1,500,000,000 (2005) | Not broken down; likely to include payments for deaths and injuries. |
