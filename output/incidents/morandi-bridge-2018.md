# Morandi bridge collapse

`morandi-bridge-2018` · power_infrastructure · started 2018-08-14 · confidence low

Motorway bridge collapsed after maintenance failures.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $708M | $992M | $1.57B |
| Loss to society | $545M | $720M | $1.11B |
| Loss to those harmed, lives and injuries priced | $797M | $1.21B | $2.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Bridge, demolition and firms' direct damage: property_damage | 372.5 | 423.9 | 579.9 | 1 | calculated |
| 2 | Housing the displaced, rescue, roads: response_cleanup | 8.8 | 22.0 | 54.8 | 1 | assumed |
| 3 | Lost profit of firms: business_interruption | 325.5 | 543.6 | 923.6 | 0.5 | adopted |
| 4 | Drivers' longer trips: time_loss (beside the loss, not added) | not measured | not measured | not measured | not known |  |
| 5 | Payments to families, shown beside: death_injury_compensation (beside the loss, not added) | 75.7 | 90.8 | 113.6 | 0 | adopted |
| 6 | Lawyers and administration: legal_admin | 0.8 | 2.7 | 11.4 | 1 | calculated |

### 1. Bridge, demolition and firms' direct damage

The new bridge cost EUR 202 million. The old one was 51 years old; on a 100-year life (assumed) EUR 99 million was left. Added: EUR 118 million for demolition and other work (the rest of the EUR 320 million the motorway company had paid by March 2020) and EUR 63 million of direct damage declared by firms. Low assumes a life of 75 years, as for the I-35W bridge. High takes nothing off for age.

| | Formula | Gives | Stored, EUR of 2018 |
|---|---|---|---|
| low | `new_bridge * (design_life_short - age_years) / design_life_short + (company_paid - new_bridge) + firms_direct` | 245,640,000 | 246,000,000 |
| central | `new_bridge * (design_life - age_years) / design_life + (company_paid - new_bridge) + firms_direct` | 279,980,000 | 280,000,000 |
| high | `company_paid + firms_direct` | 383,000,000 | 383,000,000 |

To 2025 US dollars: divide by 0.8468 EUR for a dollar, then multiply by 1.2821 (US consumer prices).

### 2. Housing the displaced, rescue, roads

Judgement: a year of rent at EUR 6,000 for 566 displaced people in about 250 households is EUR 1.5M. The rest, EUR 13M, is an allowance for rescue and emergency roads. Demolition is counted under property. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, EUR of 2018 |
|---|---|---|---|
| low | `(households * rent + rescue_roads) * range_allowance_low` | 5,800,000 | 5,800,000 |
| central | `households * rent + rescue_roads` | 14,500,000 | 14,500,000 |
| high | `(households * rent + rescue_roads) * range_allowance_high` | 36,250,000 | 36,200,000 |

To 2025 US dollars: divide by 0.8468 EUR for a dollar, then multiply by 1.2821 (US consumer prices).

### 3. Lost profit of firms

Lost profit and extra cost declared by 2,058 firms and professionals. Self-declared, not audited. Other roads, ports and firms took part of the trade, so the share is 0.5. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, EUR of 2018 |
|---|---|---|---|
| low | `firms_indirect * range_estimate_low` | 215,400,000 | 215,000,000 |
| central | `firms_indirect` | 359,000,000 | 359,000,000 |
| high | `firms_indirect * range_estimate_high` | 610,300,000 | 610,000,000 |

To 2025 US dollars: divide by 0.8468 EUR for a dollar, then multiply by 1.2821 (US consumer prices).

### 4. Drivers' longer trips

Longer trips of drivers over two years. No figure was found.

### 5. Payments to families, shown beside

About EUR 60M paid to victims' families. Low is the EUR 50M first set aside. High is the standard range for booked costs.

| | Formula | Gives | Stored, EUR of 2018 |
|---|---|---|---|
| low | `first_set_aside` | 50,000,000 | 50,000,000 |
| central | `families_paid` | 60,000,000 | 60,000,000 |
| high | `families_paid * range_reported_high` | 75,000,000 | 75,000,000 |

To 2025 US dollars: divide by 0.8468 EUR for a dollar, then multiply by 1.2821 (US consumer prices).

### 6. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, EUR of 2018 |
|---|---|---|---|
| low | `legal_other_low * first_set_aside` | 500,000 | 500,000 |
| central | `legal_other_central * families_paid` | 1,800,000 | 1,800,000 |
| high | `legal_other_high * families_paid * range_reported_high` | 7,500,000 | 7,500,000 |

To 2025 US dollars: divide by 0.8468 EUR for a dollar, then multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `new_bridge` | 202,000,000 | EUR | [QuiFinanza](https://quifinanza.it/attualita/ponte-morandi-viadotti-autostrade/844548) “costato oltre 202 milioni di euro” |
| `design_life` | 100 | years | **Our judgement.** Assumed. |
| `age_years` | 51 | years | Basis of the row. The bridge opened in 1967. (no link kept) Opened in September 1967, fell in August 2018. |
| `company_paid` | 320,000,000 | EUR | [Atlantia, first quarter 2020 report](https://www.mundys.com/sites/default/files/documents/Informativa%20finanziaria%20al%2031%20marzo%202020.pdf) “sono stati pagati complessivi 320 milioni di euro per le attività di demolizione e ricostruzione del viadotto” Paid to 31 March 2020 for demolition and rebuilding. |
| `firms_direct` | 63,000,000 | EUR | [La Notizia](https://www.lanotiziagiornale.it/crollo-del-ponte-morandi-imprese-e-i-professionisti-danni-per-oltre-422-milioni-di-euro) “circa 63 milioni sono danni diretti e 359 danni indiretti” The quote gives 63 million of direct damage. |
| `firms_indirect` | 359,000,000 | EUR | [La Notizia](https://www.lanotiziagiornale.it/crollo-del-ponte-morandi-imprese-e-i-professionisti-danni-per-oltre-422-milioni-di-euro) “circa 63 milioni sono danni diretti e 359 danni indiretti” |
| `families_paid` | 60,000,000 | EUR | [Fanpage](https://www.fanpage.it/attualita/le-43-vittime-i-57-imputati-e-la-manutenzione-ignorata-a-8-anni-dal-crollo-del-ponte-morandi-arriva-la-sentenza) “ammontano in tutto a circa 60 milioni di euro” |
| `first_set_aside` | 50,000,000 | EUR | [Il Sole 24 Ore, on Autostrade per l'Italia](https://www.ilsole24ore.com/art/ponte-genova-aspi-50-milioni-i-familiari-vittime-AEOsdzzG) “Autostrade per l'Italia ha stanziato 50 milioni” |
| `design_life_short` | 75 | years | **Our judgement.** The life assumed for the I-35W bridge in this data set. |
| `households` | 250 | households | **Our judgement.** 566 displaced people at a little over two to a household. |
| `rent` | 6,000 | EUR a year | **Our judgement.** Rent of a small flat in Genoa, assumed. |
| `rescue_roads` | 13,000,000 | EUR | **Our judgement.** Allowance. Rescue over several days and emergency roads to the port and across the valley. About a tenth of what the company paid for demolition and other work. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Bridge, demolition and firms' direct damage | The old bridge is counted at half its replacement cost, for age. | The rules value property just before the loss. The 100-year life is assumed. | Take nothing off, as in the high case. | +$156M |
| Lost profit of firms | Self-declared losses of 2,058 firms are central. | No measured figure was found. Half is a loss to society because other roads, ports and firms took part of the trade. |  |  |

## Lives and injuries

Deaths: 43 / 43 / 43 (low / central / high). Reuters

Serious injuries: 0 / not known / 16 (low / central / high). 16 people were injured (Wikipedia). How many were in hospital is not known.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Reuters](https://www.reuters.com/world/europe/atlantia-signs-deal-close-dispute-over-genoa-bridge-disaster-2021-10-15/) | settlement_compensation | EUR 3,400,000,000 (2021) | Autostrade settlement with the state: new bridge, compensation, toll cuts, other works. |
| [Wikipedia disaster cost list](https://en.wikipedia.org/wiki/List_of_disasters_by_cost) | total_economic | USD 575,000,000 (2018) | Listed cost. |
| [Atlantia, first quarter 2020 report](https://www.mundys.com/sites/default/files/documents/Informativa%20finanziaria%20al%2031%20marzo%202020.pdf) | direct_damage | EUR 320,000,000 (2019) | Demolition and rebuilding, paid up to 31 March 2020. |
| [QuiFinanza](https://quifinanza.it/attualita/ponte-morandi-viadotti-autostrade/844548) | direct_damage | EUR 202,000,000 (2020) | New bridge only. |
| [La Notizia](https://www.lanotiziagiornale.it/crollo-del-ponte-morandi-imprese-e-i-professionisti-danni-per-oltre-422-milioni-di-euro) | business_interruption | EUR 359,000,000 (2018) | Indirect damage declared by firms and professionals; EUR 63M of direct damage is extra. |
| [Fanpage](https://www.fanpage.it/attualita/le-43-vittime-i-57-imputati-e-la-manutenzione-ignorata-a-8-anni-dal-crollo-del-ponte-morandi-arriva-la-sentenza) | settlement_compensation | EUR 60,000,000 (2018) | Civil compensation to the families; paid over several years. |
