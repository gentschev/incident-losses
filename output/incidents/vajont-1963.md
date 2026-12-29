# Vajont dam landslide and overtopping

`vajont-1963` · industrial · started 1963-10-09 · confidence low

A known unstable slope slid into the reservoir and a wave over the dam destroyed downstream towns.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $184M | $547M | $2.22B |
| Loss to society | $184M | $547M | $2.22B |
| Loss to those harmed, lives and injuries priced | $4.14B | $10.2B | $32B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Homes, firms, roads and the dam: property_damage | 144.3 | 447.4 | 1,967.9 | 1 | calculated |
| 2 | Soldiers, relief and clearing: response_cleanup | 19.2 | 47.9 | 119.8 | 1 | assumed |
| 3 | Lost output of the valley: output_loss | 20.5 | 51.3 | 128.2 | 1 | assumed |
| 4 | Payment to the people of Longarone: death_injury_compensation (beside the loss, not added) | 130.8 | 163.5 | 204.4 | 0 | adopted |

### 1. Homes, firms, roads and the dam

895 homes at 5M lire = 4.5bn; 205 firms at 20M = 4.1bn; 4 km of road, 2 km of railway and public buildings about 3bn; dam and reservoir made useless 15bn (planned cost). The counts are from CNR-IRPI, the unit costs are our assumptions. Low is homes and firms alone, without public works and without the dam, which still stands. High is state spending of EUR 986M in 2011 prices, taken back to 1963 with the project's exchange rates and price index.

| | Formula | Gives | Stored, ITL of 1963 |
|---|---|---|---|
| low | `homes*cost_home+firms*cost_firm` | 8,575,000,000 | 8,580,000,000 |
| central | `homes*cost_home+firms*cost_firm+public_works+dam_cost` | 26,575,000,000 | 26,600,000,000 |
| high | `state_spending/fx("EUR",2011)*cpi(2011,1963)*fx("ITL",1963)` | 116,786,742,317 | 117,000,000,000 |

To 2025 US dollars: divide by 625 ITL for a dollar, then multiply by 10.5124 (US consumer prices).

### 2. Soldiers, relief and clearing

Soldiers and relief for about 5,000 people for three months at 3,000 lire a day = 1.35bn, plus an allowance of 1.5bn for clearing of debris and works on the lake, a tenth of the planned cost of the dam. No published total was found. Low and high are the standard range for an assumption.

| | Formula | Gives | Stored, ITL of 1963 |
|---|---|---|---|
| low | `(relief_people*relief_days*relief_day_cost+clearing_allowance)*range_allowance_low` | 1,140,000,000 | 1,140,000,000 |
| central | `relief_people*relief_days*relief_day_cost+clearing_allowance` | 2,850,000,000 | 2,850,000,000 |
| high | `(relief_people*relief_days*relief_day_cost+clearing_allowance)*range_allowance_high` | 7,125,000,000 | 7,120,000,000 |

To 2025 US dollars: divide by 625 ITL for a dollar, then multiply by 10.5124 (US consumer prices).

### 3. Lost output of the valley

205 firms with about 10 workers each at 1M lire of value added a year = 2.05bn for one year, plus about 1bn for electricity and farm output lost. The unit values are our assumptions, so low and high are the standard range for an assumption.

| | Formula | Gives | Stored, ITL of 1963 |
|---|---|---|---|
| low | `(firms*workers_per_firm*value_added_worker+power_and_farms)*range_allowance_low` | 1,220,000,000 | 1,220,000,000 |
| central | `firms*workers_per_firm*value_added_worker+power_and_farms` | 3,050,000,000 | 3,050,000,000 |
| high | `(firms*workers_per_firm*value_added_worker+power_and_farms)*range_allowance_high` | 7,625,000,000 | 7,620,000,000 |

To 2025 US dollars: divide by 625 ITL for a dollar, then multiply by 10.5124 (US consumer prices).

### 4. Payment to the people of Longarone

Enel's payment of 10bn lire to the people of the town in 1965 (La Stampa). Low and high are the standard range for an amount paid. The 55.6bn lire award of 1997 mixes property and moral damage of the municipality and is not used.

| | Formula | Gives | Stored, ITL of 1965 |
|---|---|---|---|
| low | `enel_payment*range_reported_low` | 8,000,000,000 | 8,000,000,000 |
| central | `enel_payment` | 10,000,000,000 | 10,000,000,000 |
| high | `enel_payment*range_reported_high` | 12,500,000,000 | 12,500,000,000 |

To 2025 US dollars: divide by 625 ITL for a dollar, then multiply by 10.2178 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `homes` | 895 | homes | [CNR-IRPI Polaris, Italian National Research Council](https://polaris.irpi.cnr.it/9-ottobre-1963-il-disastro-del-vajont) “Vennero distrutte 895 abitazioni, e 205 unità produttive a Longarone” |
| `firms` | 205 | firms | [CNR-IRPI Polaris, Italian National Research Council](https://polaris.irpi.cnr.it/9-ottobre-1963-il-disastro-del-vajont) “Vennero distrutte 895 abitazioni, e 205 unità produttive a Longarone” |
| `cost_home` | 5,000,000 | ITL | **Our judgement.** Per home. Our assumption, without a source. |
| `cost_firm` | 20,000,000 | ITL | **Our judgement.** Per firm. Our assumption, without a source. |
| `public_works` | 3,000,000,000 | ITL | **Our judgement.** 4 km of road, 2 km of railway and public buildings. The lengths are from CNR-IRPI. The amount is ours. |
| `dam_cost` | 15,000,000,000 | ITL | [Fondazione Vajont, chronology](https://fondazionevajont.org/wp-content/uploads/2024/10/Cronologia_italiano.pdf) “costo previsto 15 miliardi di Lire” Planned cost of the dam and reservoir in 1957, not the final cost. |
| `state_spending` | 986,000,000 | EUR | [CNR-IRPI Polaris, Italian National Research Council](https://polaris.irpi.cnr.it/9-ottobre-1963-il-disastro-del-vajont) “Dal 1964 al 1993 lo Stato ha speso almeno 986 milioni di Euro (attualizzati al 2011)” Includes development aid beyond replacement. |
| `workers_per_firm` | 10 | people | **Our judgement.** Average number of workers. Our assumption, without a source. |
| `value_added_worker` | 1,000,000 | ITL a year | **Our judgement.** Value added per worker, for one year. Our assumption, without a source. |
| `power_and_farms` | 1,000,000,000 | ITL | **Our judgement.** Electricity and farm output lost. Our assumption, without a source. |
| `enel_payment` | 10,000,000,000 | ITL | [La Stampa (archive)](https://web.archive.org/web/20131019200536/http://archivio.lastampa.it/LaStampaArchivio/main/History/tmpl_viewObj.jsp?objid=1718924) “aveva gia' risarcito nel 1965 gli abitanti del paese con 10 miliardi” |
| `relief_people` | 5,000 | people | **Our judgement.** Soldiers, rescuers and homeless people kept for three months. Our assumption, without a source. |
| `relief_days` | 90 | days | **Our judgement.** Three months. |
| `relief_day_cost` | 3,000 | ITL a day | **Our judgement.** Food, lodging and pay for one person. Our assumption, without a source. |
| `clearing_allowance` | 1,500,000,000 | ITL | **Our judgement.** Allowance. Clearing of the debris and works to drain and control the lake. A tenth of the planned cost of the dam, because the works included pumps and a bypass tunnel. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Homes, firms, roads and the dam | Build the damage from counts and assumed unit costs | No published total with a method was found. The 900 billion lire on Italian Wikipedia has no stated method. | Use state spending over 30 years | +$1.52B |
| Homes, firms, roads and the dam | Count the dam and reservoir as lost | The slide filled the reservoir and made the dam useless, although the dam still stands. | Leave the dam out | −$253M |

## Lives and injuries

Deaths: 1900 / 1917 / 2100 (low / central / high). ARIA range

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Loss figure very weak. Unit prices used in the build-up: https://fondazionevajont.org/wp-content/uploads/2024/10/Cronologia_italiano.pdf.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Italian Wikipedia](https://it.wikipedia.org/wiki/Disastro_del_Vajont) | total_economic | ITL 900,000,000,000 (1963) | Damage figure with no stated method |
| [CNR-IRPI Polaris](https://polaris.irpi.cnr.it/9-ottobre-1963-il-disastro-del-vajont) | other | EUR 986,000,000 (2011) | State spending 1964-1993, at least; includes development aid beyond replacement. |
| [La Stampa (archive)](https://web.archive.org/web/20131019200536/http://archivio.lastampa.it/LaStampaArchivio/main/History/tmpl_viewObj.jsp?objid=1718924) | settlement_compensation | ITL 10,000,000,000 (1965) | Enel's payment to the people of Longarone. |
