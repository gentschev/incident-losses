# Flixborough cyclohexane explosion

`flixborough-1974` · industrial · started 1974-06-01 · confidence medium

A temporary bypass pipe installed without engineering review failed, releasing a vapour cloud.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $227M | $379M | $379M |
| Loss to society | $227M | $379M | $379M |
| Loss to those harmed, lives and injuries priced | $300M | $555M | $908M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to the plant: property_damage | 227.2 | 378.7 | 378.7 | 1 | adopted |
| 2 | Lost caprolactam output: business_interruption | not measured | not measured | not measured | 0.5 |  |

### 1. Damage to the plant

Marsh, 100 Largest Losses, 29th edition: original loss of $58M for property, debris removal and clean-up, in prices of 1974. It replaces the inflation-adjusted figure, which used a refinery cost index. Nothing is deducted for age in the central value because the source gives no age; low takes off 40 percent for a partly worn plant (our assumption).

| | Formula | Gives | Stored, USD of 1974 |
|---|---|---|---|
| low | `property_marsh*(1-worn_share)` | 34,800,000 | 34,800,000 |
| central | `property_marsh` | 58,000,000 | 58,000,000 |
| high | `property_marsh` | 58,000,000 | 58,000,000 |

To 2025 US dollars: multiply by 6.5292 (US consumer prices).

### 2. Lost caprolactam output

Lost output of the only caprolactam plant in Britain. No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `property_marsh` | 58,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “The actual property damage loss as quantified at the time of occurrence” Original loss value in US dollars of 1974. Covers property, debris removal and clean-up. Leaves out lost trade, injuries and liability. The quote is the definition of the column; the amount stands in the table entry for this accident. |
| `worn_share` | 0.4 | share | **Our judgement.** Low takes off 40 percent for a partly worn plant. The source gives no age, so this is an assumption, used in the low value only. |
| `aria_total` | 100,000,000 | USD | [French ARIA accident database](https://www.aria.developpement-durable.gouv.fr/wp-content/files_mf/FD_5611_flixborough_1974_ang.pdf) “topped USD 100 million” Total cost, contents not stated. Used only for the alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage to the plant | Use the property loss in Marsh | Marsh states what its figure covers. The larger figure in the French database does not say what it includes. | Use the figure in the French database | +$274M |

## Lives and injuries

Deaths: 28 / 28 / 28 (low / central / high). workers

Serious injuries: 89 / 89 / 89 (low / central / high). 36 workers and 53 offsite injured

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [French ARIA accident database](https://www.aria.developpement-durable.gouv.fr/wp-content/files_mf/FD_5611_flixborough_1974_ang.pdf) | direct_damage | USD 100,000,000 (1974) | Total cost |
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 381,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$58M; excludes business interruption, deaths, liability |
