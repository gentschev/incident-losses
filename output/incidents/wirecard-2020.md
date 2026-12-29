# Wirecard fraud

`wirecard-2020` · fraud · started 2020-06-18 · confidence medium

A payments company in the main German share index reported cash that did not exist.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.62B | $4.55B | $9.8B |
| Loss to society | $114M | $213M | $497M |
| Loss to those harmed, lives and injuries priced | $3.62B | $4.55B | $9.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Banks and bond holders, less costs: victim_financial_loss | 3,509.4 | 4,333.5 | 9,306.3 | 0 | adjusted |
| 2 | Administrator and lawyers: legal_admin | 113.7 | 213.1 | 497.3 | 1 | assumed |

### 1. Banks and bond holders, less costs

Debts of 3.2 billion euros to banks and bond holders in the administrator's report of 2020, less the costs below; nothing had been paid out by September 2026. Low deducts the 650 million in the estate. High: all claims filed by 2025 except the shareholders' 8.5 billion.

| | Formula | Gives | Stored, EUR of 2020 |
|---|---|---|---|
| low | `debts - estate - cost_share_low * realised` | 2,470,000,000 | 2,470,000,000 |
| central | `debts - cost_share * realised` | 3,050,000,000 | 3,050,000,000 |
| high | `claims_filed - claims_shareholders - (realised - estate)` | 6,550,000,000 | 6,550,000,000 |

To 2025 US dollars: divide by 0.8755 EUR for a dollar, then multiply by 1.2439 (US consumer prices).

### 2. Administrator and lawyers

No figure for the administrator's costs was found. The administrator had collected a little over 1 billion euros by May 2022 (Reuters). Central takes 15 percent of it, between the shares in the Celsius and Stanford cases; the share is our judgement. Low uses the 8 percent of Celsius. High is the gap between the 1 billion collected and the 650 million in the estate in 2025, part of which may have gone to creditors of subsidiaries. The creditors' row is lower by the same amount.

| | Formula | Gives | Stored, EUR of 2020 |
|---|---|---|---|
| low | `cost_share_low * realised` | 80,000,000 | 80,000,000 |
| central | `cost_share * realised` | 150,000,000 | 150,000,000 |
| high | `realised - estate` | 350,000,000 | 350,000,000 |

To 2025 US dollars: divide by 0.8755 EUR for a dollar, then multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `debts` | 3,200,000,000 | EUR | [FinanzBusiness, on the administrator's report of 2020](https://finanzbusiness.de/nachrichten/regulierung/article12375403.ece) “Verbindlichkeiten von rund 3,2 Milliarden Euro” |
| `estate` | 650,000,000 | EUR | [German Federal Court of Justice, November 2025](https://www.bundesgerichtshof.de/SharedDocs/Pressemitteilungen/DE/2025/2025211.html) “Die derzeit vorhandene Insolvenzmasse beträgt etwa 650 Millionen Euro” Not yet paid out. |
| `claims_filed` | 15,400,000,000 | EUR | [Frankfurter Allgemeine Zeitung](https://www.faz.net/aktuell/wirtschaft/unternehmen/wirecard-aktionaere-vor-bgh-urteil-es-gibt-mehr-esser-am-kuchen-110735349.html) “insgesamt Forderungen in Höhe von 15,4 Milliarden Euro angemeldet” |
| `claims_shareholders` | 8,500,000,000 | EUR | [German Federal Court of Justice, November 2025](https://www.bundesgerichtshof.de/SharedDocs/Pressemitteilungen/DE/2025/2025211.html) “des Erwerbs der Aktien in Höhe von rund 8,5 Milliarden Euro zur Insolvenztabelle an” Claims filed by shareholders, 8.5 billion. |
| `realised` | 1,000,000,000 | EUR | [Reuters, in Handelsblatt, June 2022](https://www.handelsblatt.com/finanzen/banken-versicherungen/banken/bilanzbetrug-wirecard-insolvenzverwalter-sichert-ueber-200-millionen-euro-von-tochterunternehmen/28413090.html) “Insgesamt hat Jaffe im Zuge des Insolvenzverfahrens damit nach Reuters-Berechnungen mehr als eine Milliarde Euro erlöst.” Collected by the administrator up to May 2022, a little over 1 billion. |
| `cost_share` | 0.15 | share of money collected | **Our judgement.** Share of the money collected that goes to costs. In the two smallest estates of this list with a figure it is 8 percent (Celsius) and 20 percent (Stanford). In the larger ones it runs from 3 percent (Enron) to 22 percent (BCCI). |
| `cost_share_low` | 0.08 | share of money collected | **Our judgement.** The share in the Celsius bankruptcy. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Banks and bond holders, less costs | The debts to banks and bond holders are the central amount. Other claims are left out. | They are in the administrator's report. The other claims were filed but not accepted. | Count all claims except those of shareholders. | +$4.97B |
| Banks and bond holders, less costs | Shareholders' losses are left out. | They are falls in a price that rested on false accounts. The court ruled in 2025 that shareholders do not rank as ordinary creditors. |  |  |
| Banks and bond holders, less costs | The 650 million euros in the estate is taken off only in the low amount. | Nothing had been paid out by September 2026. | Take it off. *Disputed:* A reviewer would take it off, because the money is there and will be paid to creditors. | −$924M |
| Administrator and lawyers | The costs are set at 15 percent of the money collected. | No figure was found. Costs are paid out of what is collected, so a share of that fits better than a share of the debts. | Take everything that was collected and is no longer in the estate. | +$284M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The Federal Court of Justice ruled in 2025 that shareholders do not rank as ordinary creditors. Shareholders' losses are revaluations of a price that rested on false accounts.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [European Parliament briefing](https://www.europarl.europa.eu/RegData/etudes/BRIE/2021/659639/IPOL_BRI%282021%29659639_EN.pdf) | other | EUR 1,900,000,000 (2020) | Missing cash. |
| [Bloomberg](https://www.bloomberg.com/news/articles/2020-06-26/wirecard-s-creditors-prepare-for-battle-over-missing-billions) | victim_financial_loss | EUR 3,200,000,000 (2020) | Money lent by banks and bondholders, before recoveries. |
| [Frankfurter Allgemeine Zeitung](https://www.faz.net/aktuell/wirtschaft/unternehmen/wirecard-aktionaere-vor-bgh-urteil-es-gibt-mehr-esser-am-kuchen-110735349.html) | other | EUR 15,400,000,000 (2025) | All claims filed with the insolvency administrator, including about 7 billion from shareholders. Claimed, not accepted. |
| [FinanzBusiness, on the administrator's report](https://finanzbusiness.de/nachrichten/regulierung/article12375403.ece) | victim_financial_loss | EUR 3,200,000,000 (2020) | Debts, mostly to banks and bond holders, before recoveries. |
| [German Federal Court of Justice](https://www.bundesgerichtshof.de/SharedDocs/Pressemitteilungen/DE/2025/2025211.html) | other | EUR 650,000,000 (2025) | Money in the estate. Not yet paid out. |
