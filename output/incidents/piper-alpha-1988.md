# Piper Alpha platform fire

`piper-alpha-1988` · industrial · started 1988-07-06 · confidence medium

A gas leak during a permit-to-work mix-up destroyed the platform.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.39B | $2.31B | $2.31B |
| Loss to society | $1.39B | $2.31B | $2.31B |
| Loss to those harmed, lives and injuries priced | $1.74B | $3.16B | $4.77B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Loss of the platform: property_damage | 1,388.4 | 2,314.0 | 2,314.0 | 1 | adopted |
| 2 | Lost margin on oil production: business_interruption | not measured | not measured | not measured | 0.25 |  |

### 1. Loss of the platform

Marsh, 100 Largest Losses, 29th edition: original loss of $850M for property, debris removal and clean-up, in prices of 1988. It replaces the inflation-adjusted figure, which used a refinery cost index. Nothing is deducted for age in the central value because the source gives no age; low takes off 40 percent for a partly worn plant (our assumption).

| | Formula | Gives | Stored, USD of 1988 |
|---|---|---|---|
| low | `property_marsh*(1-worn_share)` | 510,000,000 | 510,000,000 |
| central | `property_marsh` | 850,000,000 | 850,000,000 |
| high | `property_marsh` | 850,000,000 | 850,000,000 |

To 2025 US dollars: multiply by 2.7224 (US consumer prices).

### 2. Lost margin on oil production

Lost margin on oil from Piper and the fields that sent oil through it, about 10 percent of British output, for months to years. The oil stayed in the ground and was partly produced later. No company or government figure for the lost margin was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `property_marsh` | 850,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “The actual property damage loss as quantified at the time of occurrence” Original loss value in US dollars of 1988. Covers property, debris removal and clean-up. Leaves out lost trade, injuries and liability. The quote is the definition of the column; the amount stands in the table entry for this accident. |
| `worn_share` | 0.4 | share | **Our judgement.** Low takes off 40 percent for a partly worn plant. The source gives no age, so this is an assumption, used in the low value only. |
| `marsh_2025` | 2,530,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “Adjusted property loss value 2025” Adjusted by Marsh with cost indices. The quote is the heading of the column. Used only for the alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Loss of the platform | Deduct nothing for age in the central value | The source gives no age for the plant. | Take off the 40 percent used in the low value | −$926M |
| Loss of the platform | Use the loss as recorded in 1988, not the figure of $2,530 million that Marsh gives at 2025 values | The adjusted figure uses a refinery cost index. The data set brings all losses to 2025 with consumer prices. | Use the adjusted figure | +$216M |
| Lost margin on oil production | Leave blank the lost margin on oil | No company or government figure was found. Piper and the fields that sent oil through it were about 10 percent of British output, so the missing part is likely to be large. | Estimate lost barrels times price less running cost, then discount for oil produced later | not worked out |

## Lives and injuries

Deaths: 167 / 167 / 167 (low / central / high). official

Serious injuries: 20 / 20 / 61 (low / central / high). More than 20 of the 61 survivors were still in hospital the next day (STV news report of 7 July 1988). High is all survivors.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Lost oil income is not measured. It is likely to be large, because the platform also carried oil and gas from other fields.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 2,530,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$850M; excludes business interruption, deaths, liability |
