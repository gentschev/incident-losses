# Esso Longford gas plant explosion

`longford-1998` · industrial · started 1998-09-25 · confidence medium

A brittle heat exchanger ruptured and Victoria lost most gas supply for about three weeks.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $848M | $1.52B | $2.49B |
| Loss to society | $686M | $1.2B | $1.68B |
| Loss to those harmed, lives and injuries priced | $853M | $1.53B | $2.53B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to the plant: property_damage | 525.0 | 874.9 | 874.9 | 1 | adopted |
| 2 | Lost business in Victoria: business_interruption | 322.6 | 645.2 | 1,612.9 | 0.5 | adjusted |

### 1. Damage to the plant

Marsh, 100 Largest Losses, 29th edition: original loss of $443M for property, debris removal and clean-up, in prices of 1998. It replaces the inflation-adjusted figure, which used a refinery cost index. Nothing is deducted for age in the central value because the source gives no age; low takes off 40 percent for a partly worn plant (our assumption).

| | Formula | Gives | Stored, USD of 1998 |
|---|---|---|---|
| low | `property_marsh*(1-worn_share)` | 265,800,000 | 265,800,000 |
| central | `property_marsh` | 443,000,000 | 443,000,000 |
| high | `property_marsh` | 443,000,000 | 443,000,000 |

To 2025 US dollars: multiply by 1.9750 (US consumer prices).

### 2. Lost business in Victoria

Employer survey: A$1.3bn of lost business in Victoria. The survey does not say whether this is sales or margin. We take it as sales at the 40 percent default margin = A$520M. Low halves it for output made up later. High accepts it as margin. Share 0.5: no other gas was available, but closed factories made part of the output up later or elsewhere.

| | Formula | Gives | Stored, AUD of 1998 |
|---|---|---|---|
| low | `survey_loss*margin_other*(1-made_up_later)` | 260,000,000 | 260,000,000 |
| central | `survey_loss*margin_other` | 520,000,000 | 520,000,000 |
| high | `survey_loss` | 1,300,000,000 | 1,300,000,000 |

To 2025 US dollars: divide by 1.592 AUD for a dollar, then multiply by 1.9750 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `property_marsh` | 443,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “The actual property damage loss as quantified at the time of occurrence” Original loss value in US dollars of 1998. Covers property, debris removal and clean-up. Leaves out lost trade, injuries and liability. The quote is the definition of the column; the amount stands in the table entry for this accident. |
| `worn_share` | 0.4 | share | **Our judgement.** Low takes off 40 percent for a partly worn plant. The source gives no age, so this is an assumption, used in the low value only. |
| `marsh_2025` | 1,048,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “Adjusted property loss value 2025” Adjusted by Marsh with cost indices. The quote is the heading of the column. Used only for the alternative. |
| `survey_loss` | 1,300,000,000 | AUD | [Victorian Employers Chamber of Commerce and Industry, via Oil and Gas Journal](https://www.ogj.com/home/article/17226311/longford-gas-plant-blast-effects-still-felt) “Victorian businesses lost $1.3 billion (Australian) during the crisis” Survey of employers. It does not say whether this is sales or margin. |
| `made_up_later` | 0.5 | share | **Our judgement.** Low halves the loss for output made up later. Our assumption. |

Standard values from `data/cost_model.toml`: `margin_other` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage to the plant | Deduct nothing for age in the central value | The source gives no age for the plant. | Take off the 40 percent used in the low value | −$350M |
| Damage to the plant | Use the loss as recorded in 1998, not the figure of $1,048 million that Marsh gives at 2025 values | The adjusted figure uses a refinery cost index. The data set brings all losses to 2025 with consumer prices. | Use the adjusted figure | +$173M |
| Lost business in Victoria | Read the survey figure as lost sales | The survey does not say whether it is sales or margin, so the default margin of 40 percent is applied. | Accept it as lost margin | +$968M |
| Lost business in Victoria | Count half as a loss to society | No other gas was available, but closed factories made up part of the output later or elsewhere. The share is not measured. | Count all of it, because the whole state was short of gas | not worked out |
| Lost business in Victoria | Leave out the plant owner's own lost sales | No reason on record. The basis covers only the employers' survey. | Add the owner's lost margin on gas and oil | not worked out |

## Lives and injuries

Deaths: 2 / 2 / 2 (low / central / high). workers

Serious injuries: 8 / 8 / 8 (low / central / high). injured

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Oil and Gas Journal citing Victorian Employers Chamber survey](https://www.ogj.com/home/article/17226311/longford-gas-plant-blast-effects-still-felt) | business_interruption | AUD 1,300,000,000 (1998) | Business losses, employer survey |
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 1,048,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$443M; excludes business interruption, deaths, liability |
