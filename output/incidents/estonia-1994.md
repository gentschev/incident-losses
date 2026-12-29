# MS Estonia sinking

`estonia-1994` · transport · started 1994-09-28 · confidence low

Bow visor failure sank the ferry.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $157M | $245M | $352M |
| Loss to society | $155M | $240M | $339M |
| Loss to those harmed, lives and injuries priced | $1.93B | $4.54B | $12.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Ferry lost: property_damage | 80.2 | 133.7 | 167.1 | 1 | adjusted |
| 2 | Rescue, wreck covering and inquiry: response_cleanup | 70.4 | 91.8 | 122.4 | 1 | calculated |
| 3 | Lost ferry earnings: business_interruption | 4.3 | 10.9 | 27.1 | 0.5 | assumed |
| 4 | Payments to survivors and families: death_injury_compensation (beside the loss, not added) | 228.2 | 285.2 | 357.1 | 0 | adopted |
| 5 | Lawyers and administration: legal_admin | 2.3 | 8.6 | 35.7 | 1 | calculated |

### 1. Ferry lost

Ship valued at $60M when bought in January 1993 (Delfi Arileht). Low takes off 40 percent, the standard for an estimate, because the ship was 14 years old and the price dates from 20 months before. High adds a quarter for cargo, vehicles and refit.

| | Formula | Gives | Stored, USD of 1993 |
|---|---|---|---|
| low | `purchase_value * range_estimate_low` | 36,000,000 | 36,000,000 |
| central | `purchase_value` | 60,000,000 | 60,000,000 |
| high | `purchase_value * range_reported_high` | 75,000,000 | 75,000,000 |

To 2025 US dollars: multiply by 2.2286 (US consumer prices).

### 2. Rescue, wreck covering and inquiry

SEK 230M paid out for covering the wreck before the work was stopped, plus about SEK 70M for rescue, dives and the investigation (judgement). Low is the covering work alone. High is the SEK 360M budget plus SEK 40M.

| | Formula | Gives | Stored, SEK of 1996 |
|---|---|---|---|
| low | `covering_paid` | 230,000,000 | 230,000,000 |
| central | `covering_paid + rescue_probe` | 300,000,000 | 300,000,000 |
| high | `covering_budget + rescue_probe_high` | 400,000,000 | 400,000,000 |

To 2025 US dollars: divide by 6.706 SEK for a dollar, then multiply by 2.0526 (US consumer prices).

### 3. Lost ferry earnings

A replacement ship entered service on 11 November 1994, so about six weeks were lost at an assumed $0.5M a week of fares net of saved costs = $3M, plus $2M for fewer bookings afterwards. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times). Other ferries took part of the traffic, so the share is 0.5.

| | Formula | Gives | Stored, USD of 1994 |
|---|---|---|---|
| low | `(weeks_lost * fares_net_per_week + fewer_bookings) * range_allowance_low` | 2,000,000 | 2,000,000 |
| central | `weeks_lost * fares_net_per_week + fewer_bookings` | 5,000,000 | 5,000,000 |
| high | `(weeks_lost * fares_net_per_week + fewer_bookings) * range_allowance_high` | 12,500,000 | 12,500,000 |

To 2025 US dollars: multiply by 2.1720 (US consumer prices).

### 4. Payments to survivors and families

Payments by the liability insurer Skuld of $135M to survivors and relatives. No other payments were found. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 1995 |
|---|---|---|---|
| low | `(skuld_paid) * range_reported_low` | 108,000,000 | 108,000,000 |
| central | `skuld_paid` | 135,000,000 | 135,000,000 |
| high | `(skuld_paid) * range_reported_high` | 168,750,000 | 169,000,000 |

To 2025 US dollars: multiply by 2.1127 (US consumer prices).

### 5. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, USD of 1995 |
|---|---|---|---|
| low | `payments_low * legal_other_low` | 1,080,000 | 1,080,000 |
| central | `payments_central * legal_other_central` | 4,050,000 | 4,050,000 |
| high | `payments_high * legal_other_high` | 16,875,000 | 16,900,000 |

To 2025 US dollars: multiply by 2.1127 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `purchase_value` | 60,000,000 | USD | [Delfi Arileht, 2024](https://arileht.delfi.ee/artikkel/120324755/raha-estonia-ostuks-saadi-napilt-enne-ostu-tund-aega-hiljem-voinuks-tehing-ara-jaada) “Laev oli väärt 60 miljonit dollarit” Value of the ship at purchase, January 1993. |
| `covering_paid` | 230,000,000 | SEK | [Seainfo, 2024](https://www.seainfo.se/files/MS-Estonia-30-year-2408-en.pdf) “The budgeted cost was SEK 360 million, of which SEK 230 million was paid out” Covering the wreck; budget SEK 360M, stopped part way. |
| `covering_budget` | 360,000,000 | SEK | [Seainfo, 2024](https://www.seainfo.se/files/MS-Estonia-30-year-2408-en.pdf) “The budgeted cost was SEK 360 million, of which SEK 230 million was paid out” Covering the wreck; budget SEK 360M, stopped part way. |
| `rescue_probe` | 70,000,000 | SEK | **Our judgement.** About SEK 70M for rescue, dives and investigation. |
| `rescue_probe_high` | 40,000,000 | SEK | **Our judgement.** Added to the budget in the high case. |
| `weeks_lost` | 6 | weeks | **Our judgement.** A replacement ship entered service on 11 November 1994. |
| `fares_net_per_week` | 500,000 | USD a week | **Our judgement.** Assumed fares net of saved costs. |
| `fewer_bookings` | 2,000,000 | USD | **Our judgement.** Allowance for fewer bookings afterwards. |
| `skuld_paid` | 135,000,000 | USD | [Baird Maritime, 2019](https://www.bairdmaritime.com/passenger/ro-pax/editorial-justice-prevails-in-latest-estonia-litigation) “at a cost of US$135 million” Skuld P&I compensation to survivors and relatives. |
| `payments_central` | 135,000,000 | USD | `skuld_paid` Payments, central case. |
| `payments_high` | 168,750,000 | USD | `(skuld_paid) * range_reported_high` Payments, high case. |
| `payments_low` | 108,000,000 | USD | `(skuld_paid) * range_reported_low` Payments, low case. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Ferry lost | The January 1993 purchase value stands for value at the loss. | It was 20 months before the sinking. |  |  |

## Lives and injuries

Deaths: 852 / 852 / 852 (low / central / high). Swedish Accident Investigation Authority

Serious injuries: not known (low / central / high). 137 people survived. How many were in hospital was not found.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Baird Maritime](https://www.bairdmaritime.com/passenger/ro-pax/editorial-justice-prevails-in-latest-estonia-litigation) | settlement_compensation | USD 135,000,000 (1995) | Skuld P&I compensation to survivors and relatives. |
| [Delfi Arileht](https://arileht.delfi.ee/artikkel/120324755/raha-estonia-ostuks-saadi-napilt-enne-ostu-tund-aega-hiljem-voinuks-tehing-ara-jaada) | direct_damage | USD 60,000,000 (1993) | Value of the ship at purchase, January 1993. |
| [Seainfo](https://www.seainfo.se/files/MS-Estonia-30-year-2408-en.pdf) | response_cleanup | SEK 230,000,000 (1996) | Covering the wreck; budget SEK 360M, stopped part way. |
