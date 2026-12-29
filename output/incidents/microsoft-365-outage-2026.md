# Microsoft 365 global outage

`microsoft-365-outage-2026` · software_it · started 2026-11-12 · confidence low

A latent gateway-server defect took Outlook, Teams and Copilot down for a large share of users.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.38B | $6.77B | $15.5B |
| Loss to society | $1.69B | $3.38B | $7.73B |
| Loss to those harmed, lives and injuries priced | $3.38B | $6.77B | $15.5B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost working time of employers: business_interruption | 3,383.1 | 6,766.2 | 15,465.6 | 0.5 | adopted |

### 1. Lost working time of employers

Anderson Economic Group (November 2026): 26 million users on Thursday and 51 million on Friday lost real work after work-arounds. Its $7 billion comes to about $91 for each affected user and day. The value per user is assumed, not measured. High is Kovrr's $16 billion on a lost-productivity basis. Low assumes that half was made up in normal hours. Work done later or by other means is a gain for society but not for the employer who paid for the lost hours, so the share is 0.5. Insurers expect to pay $100 million to $700 million.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `aeg_total * (1 - share_made_up)` | 3,500,000,000 | 3,500,000,000 |
| central | `aeg_total` | 7,000,000,000 | 7,000,000,000 |
| high | `kovrr_total` | 16,000,000,000 | 16,000,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `aeg_total` | 7,000,000,000 | USD | [Anderson Economic Group via CBS](https://www.cbsnews.com/news/tech-outages-november-2026/) “cost employers and users roughly $7 billion” Anderson counts 26 million users on Thursday and 51 million on Friday (https://www.egyptindependent.com/massive-microsoft-outage-disrupts-businesses-schools-and-governments-around-the-world/). The $91 per user-day in the basis is $7 billion divided by 77 million. |
| `kovrr_total` | 16,000,000,000 | USD | [Kovrr via The Insurer](https://www.theinsurer.com/4837bf656b03/ti/news/microsoft-outage-could-generate-700-million-in-insured-losses-kovrr-2026-11-13/) “economic losses of about $16 billion on a lost-productivity basis” |
| `share_made_up` | 0.5 | share | **Our judgement.** Low case: half of the lost work was only delayed and was done later in normal hours. No source measured it. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost working time of employers | Anderson's $7 billion is central. | It is the only published estimate that already allows for work-arounds. | Take half of it, on the view that most work was only delayed. *Disputed:* A reader could hold that wage-time estimates overstate lost output, which was the first research view and put the central at $3 billion. | −$3.38B |
| Lost working time of employers | Half is a loss to society. | Work done later or by other means is a gain for society but not for the employer who paid for the lost hours. | Count all of it for society. | not worked out |
| Lost working time of employers | Kovrr's $16 billion is the high. | It counts lost productivity and calls itself rough. |  |  |
| Lost working time of employers | Insured loss estimates are not used. | Insurers expect to pay $100 million to $700 million, which covers only insured firms. |  |  |
| the whole record | Value per user is assumed by the source and output was not measured. | No measured figure exists, so the total could be far lower. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The estimates value lost working time and none measured output, so the total could be far lower. Insurers put insured loss at under $100 million to $700 million.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Anderson Economic Group via CBS](https://www.cbsnews.com/news/tech-outages-november-2026/) | total_economic | USD 7,000,000,000 (2026) | Worldwide direct losses to employers and users |
| [Kovrr via The Insurer](https://www.theinsurer.com/4837bf656b03/ti/news/microsoft-outage-could-generate-700-million-in-insured-losses-kovrr-2026-11-13/) | total_economic | USD 16,000,000,000 (2026) | Lost-productivity basis, self-described rough |
| [CyberCube](https://www.cybcube.com/news/cybercube-estimates-less-than-100m-global-insured-losses-from-m364-outage) | insured | USD 100,000,000 (2026) | Global insured, under this figure; upper case $350M |
