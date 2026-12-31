# Microsoft Exchange server attacks (Hafnium)

`exchange-server-hafnium-2021` · cyber · started 2021-01 · confidence low

Chinese state hackers used unknown flaws in Microsoft's mail server. After disclosure many groups joined in and left back doors on up to about 250,000 servers.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $53M | $398M | $933M |
| Loss to society | $53M | $398M | $933M |
| Loss to those harmed, lives and injuries priced | $53M | $398M | $933M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning servers with back doors: response_cleanup | 53.0 | 398.0 | 933.0 | 1 | calculated |

### 1. Cleaning servers with back doors

About 250,000 servers worldwide, at least 30,000 US organisations (Krebs). Price of a server with a back door in the worm cost schedule: three days of a systems administrator at $66 an hour with benefits (US Bureau of Labor Statistics, May 2024), about $1,590; the days are assumed. Low: 100,000 servers at one day. High: adds 5,000 organisations with outside help at about $107,000 each, from the 2 percent of Coalition's exposed clients with a claim and the $90,000 average response cost of Arctic Wolf.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `servers_low * machine_server_with_back_door_low` | 53,000,000 | 53,000,000 |
| central | `servers * machine_server_with_back_door_central` | 397,500,000 | 398,000,000 |
| high | `servers * machine_server_with_back_door_central + helped_orgs * outside_help * cpi(2021, 2025)` | 932,150,884 | 933,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `servers` | 250,000 | servers | [Krebs on Security and press counts of March 2021](https://krebsonsecurity.com/2021/03/at-least-30000-u-s-organizations-newly-hacked-via-holes-in-microsofts-email-software/) About 250,000 servers worldwide, at least 30,000 US organisations. We could not confirm that this page gives the 250,000. |
| `servers_low` | 100,000 | servers | **Our judgement.** Low case. No reason on record. |
| `helped_orgs` | 5,000 | organisations | **Our judgement.** From the 2 percent of Coalition's exposed clients with a claim (2 percent of 250,000 is 5,000). |
| `outside_help` | 90,000 | USD of 2021 | [Arctic Wolf, Log4Shell retrospective](https://arcticwolf.com/resources/blog/log4j-retrospective/) “the average Log4Shell incident response engagement costing over US$90,000” A different flaw, Log4Shell. |

Standard values from `data/cost_model.toml`: `machine_server_with_back_door_central` = 1590, `machine_server_with_back_door_low` = 530.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cleaning servers with back doors | Every server is priced at three days of an administrator. | A server with a back door needs a search for what the attacker did. The days are assumed. | Add outside help for 2 percent, as in the high case. | +$535M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No credible total exists. The insurer Coalition says 98 percent of its exposed clients were fixed within a week and 2 percent had a claim, which argues against the high case.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Tom Uren, Australian Strategic Policy Institute](https://www.aspistrategist.org.au/microsoft-exchange-hack-could-change-the-course-of-us-china-relations/) | other | USD 100,000,000 (2021) | Speculation about possible ransom payments two weeks after disclosure, with no calculation. No later estimate of the realised total was found. |
