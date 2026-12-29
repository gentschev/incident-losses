# Space Shuttle Challenger

`challenger-1986` · transport · started 1986-01-28 · confidence medium

O-ring failure destroyed the orbiter at launch; fleet grounded 32 months.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $6.43B | $9.31B | $11.8B |
| Loss to society | $6.43B | $9.31B | $11.8B |
| Loss to those harmed, lives and injuries priced | $6.45B | $9.35B | $11.9B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Orbiter, satellite and boosters: property_damage | 5,404.5 | 7,754.3 | 9,399.1 | 1 | calculated |
| 2 | Recovery, inquiry and booster repair: response_cleanup | 1,028.0 | 1,559.7 | 2,408.5 | 1 | adopted |
| 3 | Fleet standing still for 32 months: business_interruption | not measured | not measured | not measured | 1 |  |

### 1. Orbiter, satellite and boosters

A replacement orbiter cost $2.1B in 1987, or $2.0B in 1986 prices; 91 of its 100 design flights were left, which gives $1.84B. Central adds $0.8B for the satellite, its cradle and upper stage, the manipulator arm and other equipment: a hearing in Congress in 1986 put the cost of replacing everything lost at $2.8B and that of the orbiter alone at about $2B. Low is the orbiter alone. High is the $3.2B that the acting head of NASA gave in March 1986 for all assets lost.

| | Formula | Gives | Stored, USD of 1986 |
|---|---|---|---|
| low | `orbiter_new * cpi(1987, 1986) * life_left` | 1,843,440,158 | 1,840,000,000 |
| central | `orbiter_new * cpi(1987, 1986) * life_left + replace_all - replace_orbiter` | 2,643,440,158 | 2,640,000,000 |
| high | `assets_nasa` | 3,200,000,000 | 3,200,000,000 |

To 2025 US dollars: multiply by 2.9372 (US consumer prices).

### 2. Recovery, inquiry and booster repair

Extra budget of $531M in 1986 to deal with the immediate consequences, including debris recovery, the inquiry and correcting the faulty booster (Congressional Budget Office 1987). Low is the first estimate for redesign of the booster joint, $350M. High adds the $0.3B that Congress gave NASA for 1987 to replace fees lost from customers whose launches were cancelled (General Accounting Office 1989). The new orbiter, $2.1B in 1987, is in the row above.

| | Formula | Gives | Stored, USD of 1986 |
|---|---|---|---|
| low | `redesign_first` | 350,000,000 | 350,000,000 |
| central | `extra_budget` | 531,000,000 | 531,000,000 |
| high | `extra_budget + lost_fees * cpi(1987, 1986)` | 820,394,059 | 820,000,000 |

To 2025 US dollars: multiply by 2.9372 (US consumer prices).

### 3. Fleet standing still for 32 months

The fleet stood still for 32 months. Satellites waited or moved to other rockets, and the fixed cost of the fleet went on. Nobody has measured it.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `orbiter_new` | 2,100,000,000 | USD | [NASA, Aeronautics and Space Report](https://www.nasa.gov/wp-content/uploads/2023/01/presrep2003.pdf) “Includes $2.1 billion for replacement of Space Shuttle Challenger in 1987.” Money of 1987, changed to prices of 1986 in the formulas. |
| `design_flights` | 100 | flights | [US Congress, joint hearing on the Columbia accident, February 2003](https://www.govinfo.gov/content/pkg/CHRG-108jhrg85090/html/CHRG-108jhrg85090.htm) “just over a quarter of its certified life of a hundred flights” Said of Columbia. The same for all orbiters. |
| `flights_done` | 9 | flights | [Wikipedia, Space Shuttle orbiter](https://en.wikipedia.org/wiki/Space_Shuttle_orbiter) “it disintegrated 73 seconds after launch on its 10th mission” |
| `life_left` | 0.91 | share | `1 - flights_done / design_flights` 91 percent. |
| `assets_nasa` | 3,200,000,000 | USD | [Acting head of NASA, via UPI, March 1986](https://www.upi.com/Archives/1986/03/11/The-Challenger-disaster-cost-the-nation-32-billion-and/5659510901200) “were worth $3.2 billion” The page does not list the assets. |
| `redesign_first` | 350,000,000 | USD | [Acting head of NASA, March 1986, in NASA history SP-4219](https://www.nasa.gov/history/SP-4219/Chapter15.html) “estimated the cost of the redesign at $350 million” |
| `extra_budget` | 531,000,000 | USD | [US Congressional Budget Office 1987](https://www.cbo.gov/sites/default/files/100th-congress-1987-1988/reports/doc04a.pdf) “$531 million in 1986 to cope with the immediate consequences of the accident” |
| `replace_all` | 2,800,000,000 | USD | [US House of Representatives, hearing on the NASA budget, 1986](https://www.govinfo.gov/content/pkg/GPO-CHRG-99hhrg64294-vol1/pdf/GPO-CHRG-99hhrg64294-vol1.pdf) “The $2.8 billion figure fm a replacement cost came when you added all the things that were in Challenger and lost in the explo- sion” Orbiter, satellite, its cradle and upper stage, manipulator arm, space suits. The acting head of NASA gave the same sum (UPI, March 1986). |
| `replace_orbiter` | 2,000,000,000 | USD | [US House of Representatives, hearing on the NASA budget, 1986](https://www.govinfo.gov/content/pkg/GPO-CHRG-99hhrg64294-vol1/pdf/GPO-CHRG-99hhrg64294-vol1.pdf) “you are looking at a cost more of around $2 billion for a replacement of a specific orbit- er” The same speaker also names $1.82B. |
| `lost_fees` | 300,000,000 | USD | [US General Accounting Office, NSIAD-89-102FS, 1989](https://gao.justia.com/department-of-defense/1989/3/space-funding-nsiad-89-102fs/NSIAD-89-102FS-full-report.pdf) “about $0.3 billion to cover the anticipated loss of” Appropriated for 1987, for fees lost because of the accident. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Orbiter, satellite and boosters | The orbiter counts at the share of its design flights still left. | Property counts at its value before the loss. | Count the full price of the replacement. | +$546M |
| Orbiter, satellite and boosters | The $3.2B given by NASA in March 1986 is the high case only. | The page does not list what is in it. | Use it as the central value. | +$1.64B |
| Recovery, inquiry and booster repair | Repair of the booster joint counts as loss. | The joint was faulty. | Count only the first estimate for the redesign. | −$532M |
| Fleet standing still for 32 months | The row is left blank, so the total is a floor. | Nobody has measured it. |  |  |
| Orbiter, satellite and boosters | Nothing is taken off the other equipment for age. | The satellite was new. No source gives the age of the rest. The boosters are not named in the list and may be missing. | Leave the equipment out. | −$2.34B |

## Lives and injuries

Deaths: 7 / 7 / 7 (low / central / high). Wikipedia death toll list

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The cost of a fleet standing still for 32 months is not measured, so the total is a floor. Repair of the faulty booster joint is counted.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [NASA aeronautics and space report](https://www.nasa.gov/wp-content/uploads/2023/01/presrep2003.pdf) | direct_damage | USD 2,100,000,000 (1987) | Appropriation for the replacement orbiter (Endeavour). |
| [Acting head of NASA, via UPI](https://www.upi.com/Archives/1986/03/11/The-Challenger-disaster-cost-the-nation-32-billion-and/5659510901200) | direct_damage | USD 3,200,000,000 (1986) | National assets lost in the accident, as given by the acting head of NASA in March 1986. The page does not list them. |
| [Congressional Budget Office](https://www.cbo.gov/sites/default/files/100th-congress-1987-1988/reports/doc04a.pdf) | response_cleanup | USD 531,000,000 (1986) | Extra budget in 1986. |
