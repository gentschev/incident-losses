# New York City blackout

`new-york-blackout-1977` · power_infrastructure · started 1977-07-13 · confidence medium

Lightning and operator failures blacked out the city; widespread arson and looting.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $738M | $1.15B | $1.79B |
| Loss to society | $547M | $830M | $1.38B |
| Loss to those harmed, lives and injuries priced | $738M | $1.15B | $1.79B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Goods looted from shops: victim_financial_loss | 191.2 | 318.7 | 411.7 | 0 | adjusted |
| 2 | Shops burned or broken: property_damage | 191.2 | 318.7 | 411.7 | 1 | adjusted |
| 3 | Lost output in the city: output_loss | 157.2 | 262.4 | 653.4 | 1 | adjusted |
| 4 | Emergency and restoration costs: response_cleanup | 113.7 | 142.4 | 177.9 | 1 | adopted |
| 5 | Power equipment and spoiled goods: property_damage | 85.0 | 106.2 | 132.8 | 1 | adopted |

### 1. Goods looted from shops

Goods looted from shops. The Congressional Research Service puts riot losses at $120 million; a study for the Department of Energy gives $155 million, the high case. The split in half between stolen goods and burned or broken property is our assumption. Low is the standard range for an estimate.

| | Formula | Gives | Stored, USD of 1977 |
|---|---|---|---|
| low | `riot_total * stolen_share * range_estimate_low` | 36,000,000 | 36,000,000 |
| central | `riot_total * stolen_share` | 60,000,000 | 60,000,000 |
| high | `riot_high * stolen_share` | 77,500,000 | 77,500,000 |

To 2025 US dollars: multiply by 5.3119 (US consumer prices).

### 2. Shops burned or broken

The other half of the riot losses: shops burned or broken. Value as insured or claimed; no deduction for age was possible. Low is the standard range for an estimate, high the $155 million of the study for the Department of Energy.

| | Formula | Gives | Stored, USD of 1977 |
|---|---|---|---|
| low | `riot_total * (1 - stolen_share) * range_estimate_low` | 36,000,000 | 36,000,000 |
| central | `riot_total * (1 - stolen_share)` | 60,000,000 | 60,000,000 |
| high | `riot_high * (1 - stolen_share)` | 77,500,000 | 77,500,000 |

To 2025 US dollars: multiply by 5.3119 (US consumer prices).

### 3. Lost output in the city

Output lost in the city after catching up, $49.0 million, plus $0.4 million of interest on delayed output (Congressional Research Service, table 5). Low is the standard range for an estimate. High adds its $73.5 million for the rest of the country, which is a multiplier and not measured. City tax losses are left out because they are part of the same output.

| | Formula | Gives | Stored, USD of 1977 |
|---|---|---|---|
| low | `(output_lost + deferral_cost) * range_estimate_low` | 29,640,000 | 29,600,000 |
| central | `output_lost + deferral_cost` | 49,400,000 | 49,400,000 |
| high | `output_lost + deferral_cost + national_output` | 122,900,000 | 123,000,000 |

To 2025 US dollars: multiply by 5.3119 (US consumer prices).

### 4. Emergency and restoration costs

Costs of the city and other governments, $16.8 million, of which emergency services $12.2 million, and the power company's restoration and lost sales, $10 million (same report). New equipment bought afterwards is left out because it is an improvement. Low and high are the standard range for booked costs.

| | Formula | Gives | Stored, USD of 1977 |
|---|---|---|---|
| low | `(government_costs + utility_restoration) * range_reported_low` | 21,440,000 | 21,400,000 |
| central | `government_costs + utility_restoration` | 26,800,000 | 26,800,000 |
| high | `(government_costs + utility_restoration) * range_reported_high` | 33,500,000 | 33,500,000 |

To 2025 US dollars: multiply by 5.3119 (US consumer prices).

### 5. Power equipment and spoiled goods

Damaged power equipment $10 million and spoiled goods $10 million (same report). Low and high are the standard range for booked costs.

| | Formula | Gives | Stored, USD of 1977 |
|---|---|---|---|
| low | `(equipment_damage + spoilage) * range_reported_low` | 16,000,000 | 16,000,000 |
| central | `equipment_damage + spoilage` | 20,000,000 | 20,000,000 |
| high | `(equipment_damage + spoilage) * range_reported_high` | 25,000,000 | 25,000,000 |

To 2025 US dollars: multiply by 5.3119 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `riot_total` | 120,000,000 | USD | [Congressional Research Service, committee print on the 1977 blackout, 1978](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) “we estimate total riot damage at $120 million” Table 1. The report also gives $156 million from the Small Business Administration. |
| `riot_high` | 155,000,000 | USD | [Systems Control for the Department of Energy, 1978; the CRS print gives $156 million for the same Small Business Administration survey](https://ferc.gov/sites/default/files/2020-05/impact-77.pdf) “reported a total estimated damage of $155.4 million” |
| `stolen_share` | 0.5 | share | **Our judgement.** The split between stolen goods and burned or broken property is our assumption. |
| `output_lost` | 49,000,000 | USD | [Congressional Research Service, committee print on the 1977 blackout, 1978](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) “Output lost $49.0” Table 5. |
| `deferral_cost` | 400,000 | USD | [Congressional Research Service, committee print on the 1977 blackout, 1978](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) “Deferral costs .4” Table 5. |
| `national_output` | 73,500,000 | USD | [Congressional Research Service, committee print on the 1977 blackout, 1978](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) “we estimate national losses as $73.5 million” A multiplier of 1.5 times city output, not measured. |
| `government_costs` | 16,800,000 | USD | [Congressional Research Service, committee print on the 1977 blackout, 1978](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) “Total Government costs 16.8” Table 1. Emergency services alone are 12.2 million; the rest is repairs, clean-up and other costs. |
| `utility_restoration` | 10,000,000 | USD | [Congressional Research Service, committee print on the 1977 blackout, 1978](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) “Revenue losses and service restoration 10.0” Table 5. |
| `equipment_damage` | 10,000,000 | USD | [Congressional Research Service, committee print on the 1977 blackout, 1978](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) “Damaged equipment 10.0” Table 5. |
| `spoilage` | 10,000,000 | USD | [Congressional Research Service, committee print on the 1977 blackout, 1978](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) “Spoilage and damage 10.0” Table 5. |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Goods looted from shops | Riot losses are split in half between stolen goods and damaged property. | Our assumption. It matters because stolen goods are not a loss to society. | Count all of it as damaged property. | +$319M |
| Lost output in the city | The national multiplier is left to the high case. | It is a multiplier and not measured. | Include it centrally. | +$390M |
| Emergency and restoration costs | New equipment bought afterwards is left out. | It is an improvement. The Department of Energy report counts it in its $350 million. |  |  |
| the whole record | City tax losses are left out. | They are part of the same lost output. |  |  |
| the whole record | The report's parts are added, not a single total. | The parts can be split into looted goods, property, output and response, which count differently. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Systems Control Inc for DOE](https://ferc.gov/sites/default/files/2020-05/impact-77.pdf) | total_economic | USD 350,000,000 (1977) | Direct $55.5M plus indirect $290.2M; includes $76M of new equipment that is mitigation. |
| [CRS committee print](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) | total_economic | USD 310,000,000 (1977) | $172.7M economic and $136.8M social, including $120M riot damage. |
