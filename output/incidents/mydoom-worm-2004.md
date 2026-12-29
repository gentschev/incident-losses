# MyDoom worm

`mydoom-worm-2004` · cyber · started 2004-01-26 · confidence low

An e-mail worm that at its peak was in about one in 12 e-mails, left back doors on infected PCs and flooded the SCO Group website.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $15M | $113M | $900M |
| Loss to society | $15M | $113M | $900M |
| Loss to those harmed, lives and injuries priced | $15M | $113M | $900M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning infected computers: response_cleanup | 15.0 | 113.0 | 900.0 | 1 | calculated |
| 2 | Mail delays and lost time: business_interruption | not measured | not measured | not measured | not known |  |

### 1. Cleaning infected computers

Network Associates counted 400,000 to 500,000 infected PCs. In 2025 dollars, a machine that may be in an office or a home costs $30, $225 or $360 (average of the office and home prices in the worm cost schedule: office price measured at four universities after the Blaster worm, home price from Consumer Reports). Low: 500,000 at $30. Central: 500,000 at $225. High: 2.5 million at $360, allowing for undercounting.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_office_or_home_pc_low` | 15,000,000 | 15,000,000 |
| central | `n_central * machine_office_or_home_pc_central` | 112,500,000 | 113,000,000 |
| high | `n_high * machine_office_or_home_pc_high` | 900,000,000 | 900,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Mail delays and lost time

Mail delays, filtering work and lost time. No measured figure exists; the earlier $150 million was an assumption. Symantec said at the time that businesses were better prepared than for Melissa or ILOVEYOU.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_low` | 500,000 | computers | [Network Associates, in CNET News](https://moglen.law.columbia.edu/CPC/archive/viruses/2100-7349_3-5149764.html) “between 400,000 and 500,000 PCs worldwide had been infected by MyDoom” Upper figure, used for low too. |
| `n_central` | 500,000 | computers | [Network Associates, in CNET News](https://moglen.law.columbia.edu/CPC/archive/viruses/2100-7349_3-5149764.html) “between 400,000 and 500,000 PCs worldwide had been infected by MyDoom” |
| `n_high` | 2,500,000 | computers | **Our judgement.** Allows for undercounting. No further reason on record. |

Standard values from `data/cost_model.toml`: `machine_office_or_home_pc_central` = 225, `machine_office_or_home_pc_high` = 360, `machine_office_or_home_pc_low` = 30.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Mail delays and lost time | Left unmeasured. | No measured figure exists; the earlier $150 million was an assumption. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

$38.5 billion over 500,000 PCs is $77,000 per infected PC. This is the least credible large figure in the cyber literature, yet it is still quoted as the most costly cyber event.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [mi2g, reported and disputed in the Sydney Morning Herald](https://www.smh.com.au/technology/mydoom-damage-estimate-termed-absurd-20040206-gdiaya.html) | total_economic | USD 38,500,000,000 (2004) | Issued about ten days into the outbreak by a security vendor with an unpublished model. Includes help desk support, overtime, lost business, lost bandwidth, lost productivity and software upgrades. |
| [Johansmeyer 2026, selected value from published claims](https://strategiccompetition.org/index.php/josc/article/download/22/3/93) | total_economic | USD 38,000,000,000 (2004) | Eight published claims, five of which repeat $38 billion. The paper notes the credibility problem. |
