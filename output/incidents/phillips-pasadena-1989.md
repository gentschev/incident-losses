# Phillips Pasadena plant explosion

`phillips-pasadena-1989` · industrial · started 1989-10-23 · confidence low

A polyethylene reactor release during maintenance exploded.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.56B | $3.57B | $3.57B |
| Loss to society | $1.8B | $2.66B | $2.66B |
| Loss to those harmed, lives and injuries priced | $2.61B | $3.69B | $4.36B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to the plant: property_damage | 1,051.8 | 1,753.0 | 1,753.0 | 1 | adopted |
| 2 | Lost business: business_interruption | 1,506.3 | 1,817.9 | 1,817.9 | 0.5 | adopted |

### 1. Damage to the plant

Marsh, 100 Largest Losses, 29th edition: original loss of $675M for property, debris removal and clean-up, in prices of 1989. It replaces the inflation-adjusted figure, which used a refinery cost index. Nothing is deducted for age in the central value because the source gives no age; low takes off 40 percent for a partly worn plant (our assumption).

| | Formula | Gives | Stored, USD of 1989 |
|---|---|---|---|
| low | `property_marsh*(1-worn_share)` | 405,000,000 | 405,000,000 |
| central | `property_marsh` | 675,000,000 | 675,000,000 |
| high | `property_marsh` | 675,000,000 | 675,000,000 |

To 2025 US dollars: multiply by 2.5970 (US consumer prices).

### 2. Lost business

Business disruption loss of $700M, as repeated in slides of the American Institute of Chemical Engineers (2019). They name no source. Swiss Re gives an independent check: an insured loss of $2.4B in 2015 dollars for property and lost trade, or about $1.26B in 1989. Less the $675M of property, that leaves about $580M of insured lost trade, which is the low value. So the $700M is margin and not sales. Share 0.5: other polyethylene makers could supply part.

| | Formula | Gives | Stored, USD of 1989 |
|---|---|---|---|
| low | `insured_2015*cpi(2015,1989)-property_marsh` | 580,271,985 | 580,000,000 |
| central | `disruption_loss` | 700,000,000 | 700,000,000 |
| high | `disruption_loss` | 700,000,000 | 700,000,000 |

To 2025 US dollars: multiply by 2.5970 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `property_marsh` | 675,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “The actual property damage loss as quantified at the time of occurrence” Original loss value in US dollars of 1989. Covers property, debris removal and clean-up. Leaves out lost trade, injuries and liability. The quote is the definition of the column; the amount stands in the table entry for this accident. |
| `worn_share` | 0.4 | share | **Our judgement.** Low takes off 40 percent for a partly worn plant. The source gives no age, so this is an assumption, used in the low value only. |
| `marsh_2025` | 1,956,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “Adjusted property loss value 2025” Adjusted by Marsh with cost indices. The quote is the heading of the column. Used only for the alternative. |
| `disruption_loss` | 700,000,000 | USD | [American Institute of Chemical Engineers, North Jersey Section, 2019](https://www.aiche.org/sites/default/files/community/206296/aiche-community-site-files/2979816/phillips66explosion30yearslatercompatibilitymode.pdf) “an additional business disruption loss estimated at $700 million” The slides name no source, and the same words are in the Wikipedia article on the disaster. The insured loss at Swiss Re supports the size. |
| `insured_2015` | 2,400,000,000 | USD | [Swiss Re, sigma 1/2016, via Canadian Underwriter](https://canadianunderwriter.ca/news/claims/disasters-at-ports-can-cause-major-accumulated-losses-across-multiple-lines-of-business-swiss-re-warns) “cited by Swiss Re was in 1989, with insured losses of $2.4 billion” In 2015 dollars, brought forward by Swiss Re with consumer prices. Property and lost trade together. An independent check on the $700 million. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage to the plant | Deduct nothing for age in the central value | The source gives no age for the plant. | Take off the 40 percent used in the low value | −$701M |
| Damage to the plant | Use the loss as recorded in 1989, not the figure of $1,956 million that Marsh gives at 2025 values | The adjusted figure uses a refinery cost index. The data set brings all losses to 2025 with consumer prices. | Use the adjusted figure | +$203M |
| Damage to the plant | Use $675 million from Marsh | Marsh states what its figure covers. The slides that give the $700 million also give $715.5 million for damage, without a source. | Use $715.5 million | not worked out |
| Lost business | Accept the $700 million as lost margin in the central value | Its first source is not named, but the insured loss at Swiss Re leaves about $580 million for lost trade, and insurance pays margin. | Take it as sales and apply the default margin for manufacturing | −$1.27B |

## Lives and injuries

Deaths: 23 / 23 / 23 (low / central / high). workers

Serious injuries: not known / not known / 314 (low / central / high). 314 injured of all severities (185 employees and 129 contractors). No count of people admitted to hospital was found.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 1,956,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$675M; excludes business interruption, deaths, liability |
| [American Institute of Chemical Engineers, North Jersey Section](https://www.aiche.org/sites/default/files/community/206296/aiche-community-site-files/2979816/phillips66explosion30yearslatercompatibilitymode.pdf) | business_interruption | USD 700,000,000 (1989) | First source not named; not known whether margin or sales. |
