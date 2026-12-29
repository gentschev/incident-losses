# Conficker worm

`conficker-worm-2008` · cyber · started 2008-11-21 · confidence low

A worm that infected five to thirteen million Windows computers and built a network its authors barely used. The main cost was finding and cleaning machines.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $150M | $1.35B | $4.68B |
| Loss to society | $150M | $1.35B | $4.68B |
| Loss to those harmed, lives and injuries priced | $150M | $1.35B | $4.68B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Finding and cleaning infected computers: response_cleanup | 150.0 | 1,350.0 | 4,680.0 | 1 | calculated |

### 1. Finding and cleaning infected computers

The Conficker Working Group counted 5 to 13 million computers behind about 6 million addresses. In 2025 dollars, a machine that may be in an office or a home costs $30, $225 or $360 (average of the office and home prices in the worm cost schedule: office price measured at four universities after the Blaster worm, home price from Consumer Reports). Low: 5 million at $30. Central: 6 million at $225. High: 13 million at $360. Many machines were never cleaned, so the central case may be too high and the class above $1 billion depends on it.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_office_or_home_pc_low` | 150,000,000 | 150,000,000 |
| central | `n_central * machine_office_or_home_pc_central` | 1,350,000,000 | 1,350,000,000 |
| high | `n_high * machine_office_or_home_pc_high` | 4,680,000,000 | 4,680,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_low` | 5,000,000 | computers | [Conficker Working Group, Lessons Learned (2010, published 2011)](https://www.senki.org/wp-content/uploads/2020/11/Conficker-Working-Group-Lessons-Learned-June-2010-Published-January-2011-whitepaper_76813745321.pdf) “between five and thirteen million computers from approximately 6 million unique IP addresses” Lower count. |
| `n_central` | 6,000,000 | computers | [Conficker Working Group, Lessons Learned (2010, published 2011)](https://www.senki.org/wp-content/uploads/2020/11/Conficker-Working-Group-Lessons-Learned-June-2010-Published-January-2011-whitepaper_76813745321.pdf) “between five and thirteen million computers from approximately 6 million unique IP addresses” The number of addresses, used as the number of machines. |
| `n_high` | 13,000,000 | computers | [Conficker Working Group, Lessons Learned (2010, published 2011)](https://www.senki.org/wp-content/uploads/2020/11/Conficker-Working-Group-Lessons-Learned-June-2010-Published-January-2011-whitepaper_76813745321.pdf) “between five and thirteen million computers from approximately 6 million unique IP addresses” Upper count. |

Standard values from `data/cost_model.toml`: `machine_office_or_home_pc_central` = 225, `machine_office_or_home_pc_high` = 360, `machine_office_or_home_pc_low` = 30.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Finding and cleaning infected computers | 6 million machines centrally, the number of addresses. | Many machines were never cleaned, so this may be too high. | Use the 5 million lower count. | −$225M |
| Finding and cleaning infected computers | Price of a machine that may be at home or in an office. | The count does not separate them. | Use the home price. | −$390M |
| the whole record | The feared action on 1 April 2009 adds nothing. | Nothing happened that day and the botnet was barely used. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Expected at the time to trigger on 1 April 2009 and did not. The Conficker Working Group effort is a good example of low-cost collective defence. Feared payload date: Millions of computers carried a worm due to contact its controllers on 1 April 2009. A volunteer group blocked the domains. Nothing happened that day and the botnet was barely used.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Cyber Secure Institute, via IT Pro](https://www.itpro.com/610638/conficker-cost-may-hit-62-billion) | total_economic | USD 9,100,000,000 (2009) | Multiplies infection counts by average costs of earlier attacks, so it inherits the mi2g-era figures. Includes spending on countermeasure software, which is mitigation. The $9.1 billion usually quoted is the top of the range. |
| [Manchester City Council, via The Register](https://www.theregister.com/2009/07/01/conficker_council_infection) | response_cleanup | GBP 1,500,000 (2009) | One city council. About £600,000 of it was new thin-client hardware and £43,000 was uncollected traffic fines, so the pure cleanup cost was near £0.8 million. |
| [Cyber Secure Institute, via TG Daily](https://tgdaily.com/web/security/nefarious-conficker-worm-racks-up-9-1-billion-bill/) | total_economic | USD 9,100,000,000 (2009) | Claimed cost to date in wasted time and effort, not theft. The Institute's own low case, using 200,000 machines, was $200M (via ESET). A 45-fold range from one method. Trust it very little. |
