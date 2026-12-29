# New Orleans levee and floodwall failures

`katrina-levee-failure-2005` · power_infrastructure · started 2005-08-29 · confidence medium

Floodwall and levee breaches caused much of the city's flooding in Katrina. Share of Katrina loss only; natural trigger.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $18.1B | $33B | $58.3B |
| Loss to society | $18.1B | $33B | $58.3B |
| Loss to those harmed, lives and injuries priced | $18.4B | $34B | $63.7B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Property and public works: property_damage | 13,682.7 | 20,606.5 | 27,530.3 | 1 | calculated |
| 2 | Lost output in New Orleans: output_loss | 2,192.5 | 4,945.6 | 8,803.1 | 1 | calculated |
| 3 | Emergency response: response_cleanup | 2,192.5 | 7,418.3 | 21,925.3 | 1 | assumed |

### 1. Property and public works

Direct loss of property and public works in New Orleans was nearly $25B (US Army Corps of Engineers task force, IPET, 2009). IPET puts about half of it down to the breaches. Low is one third, because its model without breaches still has two thirds of the loss. High is two thirds, the breaches' share of the water. The Corps' repair of the levees, about $1B, is not added because it may be inside the public works figure.

| | Formula | Gives | Stored, USD of 2005 |
|---|---|---|---|
| low | `direct_loss * share_low` | 8,333,250,000 | 8,300,000,000 |
| central | `direct_loss * share_central` | 12,500,000,000 | 12,500,000,000 |
| high | `direct_loss * share_high` | 16,675,000,000 | 16,700,000,000 |

To 2025 US dollars: multiply by 1.6485 (US consumer prices).

### 2. Lost output in New Orleans

Economic losses of $4B to $8B in New Orleans (Kates and others 2006), with the same shares of one third, one half and two thirds. Check: the city lost $2.9B of wages in ten months (Bureau of Labor Statistics 2007).

| | Formula | Gives | Stored, USD of 2005 |
|---|---|---|---|
| low | `output_low * share_low` | 1,333,320,000 | 1,330,000,000 |
| central | `mean(output_low, output_high) * share_central` | 3,000,000,000 | 3,000,000,000 |
| high | `output_high * share_high` | 5,336,000,000 | 5,340,000,000 |

To 2025 US dollars: multiply by 1.6485 (US consumer prices).

### 3. Emergency response

Emergency assistance of $16B to $20B in New Orleans (Kates and others 2006). Central takes half for the breaches and then half as real extra cost: rescue, shelter, pumping, debris. The rest is cash aid that overlaps the property loss. Low is a third and a quarter. High is two thirds with nothing taken off for overlap.

| | Formula | Gives | Stored, USD of 2005 |
|---|---|---|---|
| low | `aid_low * share_low * real_low` | 1,333,320,000 | 1,330,000,000 |
| central | `mean(aid_low, aid_high) * share_central * real_central` | 4,500,000,000 | 4,500,000,000 |
| high | `aid_high * share_high` | 13,340,000,000 | 13,300,000,000 |

To 2025 US dollars: multiply by 1.6485 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `direct_loss` | 25,000,000,000 | USD | [US Army Corps of Engineers task force (IPET), volume I, 2009](https://biotech.law.lsu.edu/katrina/ipet/Volume%20I%20FINAL%2023Jun09%20mh.pdf) “the total direct property losses for New Orleans alone reach nearly $25 billion” Whole loss in the city from the storm, not only from the breaches. |
| `share_low` | 0.33333 | share due to the breaches | [Court filing on the IPET model, Eastern District of Louisiana](https://storage.courtlistener.com/recap/gov.uscourts.laed.95488/gov.uscourts.laed.95488.8286.27.pdf) “at least two-thirds of the estimated Hurricane Katrina flooding property damage losses” One third. The IPET model without breaches still has two thirds of the loss. |
| `share_central` | 0.5 | share due to the breaches | [US Army Corps of Engineers task force (IPET), volume I, 2009](https://biotech.law.lsu.edu/katrina/ipet/Volume%20I%20FINAL%2023Jun09%20mh.pdf) “two-thirds by volume, of the flooding and half of the economic” Half of the economic losses. |
| `share_high` | 0.667 | share due to the breaches | [US Army Corps of Engineers task force (IPET), volume I, 2009](https://biotech.law.lsu.edu/katrina/ipet/Volume%20I%20FINAL%2023Jun09%20mh.pdf) “two-thirds by volume, of the flooding and half of the economic” The share of the water that came through the breaches. |
| `loss_without_failures` | 10,000,000,000 | USD | [American Society of Civil Engineers, external review panel 2007](https://biotech.law.lsu.edu/katrina/reports/erpreport.pdf) “would have occurred had the levees not failed and had the pump stations operated” Property losses that would have come anyway: "an estimated $10 billion", less than half. Used only for the alternative. |
| `output_low` | 4,000,000,000 | USD | [Kates and others, Proceedings of the National Academy of Sciences, 2006](https://abag.ca.gov/sites/default/files/reconstruction_of_new_orleans_after_hurricane_katrina.pdf) “losses ($4–8 billion)” Economic losses in New Orleans from the whole hurricane. |
| `output_high` | 8,000,000,000 | USD | [Kates and others, Proceedings of the National Academy of Sciences, 2006](https://abag.ca.gov/sites/default/files/reconstruction_of_new_orleans_after_hurricane_katrina.pdf) “losses ($4–8 billion)” |
| `aid_low` | 16,000,000,000 | USD | [Kates and others, Proceedings of the National Academy of Sciences, 2006](https://abag.ca.gov/sites/default/files/reconstruction_of_new_orleans_after_hurricane_katrina.pdf) “emergency assistance ($16–20 billion)” |
| `aid_high` | 20,000,000,000 | USD | [Kates and others, Proceedings of the National Academy of Sciences, 2006](https://abag.ca.gov/sites/default/files/reconstruction_of_new_orleans_after_hurricane_katrina.pdf) “emergency assistance ($16–20 billion)” |
| `real_central` | 0.5 | share of aid | **Our judgement.** Rescue, shelter, pumping and debris are real extra cost. The rest is cash aid that overlaps the property loss. No source divides it. |
| `real_low` | 0.25 | share of aid | **Our judgement.** Half of the central share, for the same reason. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Property and public works | Half of the loss is put down to the failed levees and floodwalls. | It is the finding of the task force of the Army Corps. | Use the external review panel of the American Society of Civil Engineers. It found that $10B, less than half of the loss, would have come without the failures. | +$4.12B |
| Lost output in New Orleans | The shares found for property are also used for lost output and for emergency aid. | No separate evidence was found for them. | Leave the output row out. *Disputed:* A reviewer would accept the property row and say that the other rows only inherit its share. | −$4.95B |
| Emergency response | Half of the emergency aid counts as real extra cost. | The rest is cash aid that overlaps the property loss. | Leave the row out until the aid can be divided. The total would be about $25.6B in 2025 prices. *Disputed:* A reviewer would leave emergency spending out until it can be divided into purchases, cash aid and ordinary storm response. | −$7.42B |
| Property and public works | The repair of the levees, about $1B, is not added. | It may be inside the figure for public works. | Add $1B. | +$1.65B |
| the whole record | The comparison is the same storm with the levees and pumps working. | The record is about the failure of the levees, not about the hurricane. | Count only the breaches from failed foundations. Most breaches came from water over the top. | not worked out |

## Lives and injuries

Deaths: 485 / 667 / 1300 (low / central / high). The American Society of Civil Engineers review panel (2007) says nearly two thirds of the deaths would not have occurred if the levees and pumps had worked. Central applies this to about 1,000 deaths in the New Orleans area, low to 727 deaths in five parishes. High is about 1,300 deaths in Louisiana for the whole storm.

Serious injuries: not known (low / central / high). not sourced

Priced at 10 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The comparison is the same storm with the levees and pumps working. Shares of one third, one half and two thirds come from the Army Corps' own review. Most breaches came from overtopping (46) and few from failed foundations (4), so how much was a failure of design is contested. Do not add to a record of the whole hurricane. Over 70 percent of the dead in New Orleans were older than 70, so 10 life-years per death is our assumption.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [USACE IPET](https://biotech.law.lsu.edu/katrina/ipet/Volume%20I%20FINAL%2023Jun09%20mh.pdf) | direct_damage | USD 13,000,000,000 (2005) | Half of direct losses (direct property over $20B plus $7B public) attributed to breaches; total derived. |
| [Army Corps task force IPET, volume I](https://biotech.law.lsu.edu/katrina/ipet/Volume%20I%20FINAL%2023Jun09%20mh.pdf) | direct_damage | USD 25,000,000,000 (2005) | Whole direct loss in New Orleans, not only the part from the breaches. |
| [Kates and others, Proceedings of the National Academy of Sciences](https://abag.ca.gov/sites/default/files/reconstruction_of_new_orleans_after_hurricane_katrina.pdf) | gdp_output | USD 4,000,000,000 to 8,000,000,000 (2005) | Economic losses in New Orleans from the whole hurricane. The same sentence gives $16B to $20B of emergency assistance. |
| [US Government Accountability Office, GAO-06-934](https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-06-934/pdf/GAOREPORTS-GAO-06-934.pdf) | response_cleanup | USD 1,000,000,000 (2006) | Repair of levees and floodwalls to the level before the storm. Not added, as it may be inside the public works loss. |
