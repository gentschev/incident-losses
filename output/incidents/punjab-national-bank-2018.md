# Punjab National Bank fraud (Nirav Modi)

`punjab-national-bank-2018` · fraud · started 2018-02 · confidence high

Branch staff issued bank guarantees to jewellers without recording them in the bank's main system.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.85B | $2.28B | $2.62B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $1.85B | $2.28B | $2.62B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Fraud less property restored: victim_financial_loss | 1,852.2 | 2,275.9 | 2,624.6 | 0 | calculated |
| 2 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Fraud less property restored

13,500 crore rupees less 1,053 crore restored in the Modi case (finance minister, 2024) and 310 crore handed over in the Choksi case (2025). Low deducts all 2,566 crore attached in the Choksi case. High: 14,000 crore, also reported, with no return.

| | Formula | Gives | Stored, INR of 2018 |
|---|---|---|---|
| low | `fraud - restored_modi - attached_choksi` | 98,815,200,000 | 98,800,000,000 |
| central | `fraud - restored_modi - restored_choksi` | 121,374,200,000 | 121,400,000,000 |
| high | `fraud_high` | 140,000,000,000 | 140,000,000,000 |

To 2025 US dollars: divide by 68.39 INR for a dollar, then multiply by 1.2821 (US consumer prices).

### 2. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `fraud` | 135,000,000,000 | INR | [The Economic Times](https://economictimes.indiatimes.com/news/india/mehul-choksi-arrested-what-are-the-crimes-of-the-fugitive-diamantaire-who-hit-indian-banking-sector/articleshow/120269246.cms) “cheated Punjab National Bank of ₹13,500 crore” 13,500 crore. |
| `fraud_high` | 140,000,000,000 | INR | [The Economic Times](https://economictimes.indiatimes.com/news/india/pnb-scam-expect-to-recover-rs-50-100-cr-from-accounts-related-to-nirav-modi-says-pnb-ceo/articleshow/102137076.cms) “to siphon off Rs 14,000 crore from state-owned Punjab National Bank” 14,000 crore. |
| `restored_modi` | 10,525,800,000 | INR | [Finance minister, via The Hindu BusinessLine, December 2024](https://www.thehindubusinessline.com/news/real-estate/properties-worth-22280-crore-from-fugitives-restored-to-banks-fm-tells-lok-sabha/article68996002.ece) “properties to the tune of ₹1,052.58 crore have been restored” 1,052.58 crore, Modi case. |
| `restored_choksi` | 3,100,000,000 | INR | [Bhaskar English, November 2025](https://www.bhaskarenglish.in/national/news/mehul-choksis-4-attached-flats-handed-over-to-liquidator-136502064.html) “₹310 crore worth of assets transferred so far” Choksi case. |
| `attached_choksi` | 25,659,000,000 | INR | [Finance minister, via The Hindu BusinessLine, December 2024](https://www.thehindubusinessline.com/news/real-estate/properties-worth-22280-crore-from-fugitives-restored-to-banks-fm-tells-lok-sabha/article68996002.ece) “have been attached and will be auctioned” 2,565.90 crore, Choksi case. |
| `handed_over_2024` | 1,250,000,000 | INR | [DD News, Indian public broadcaster, December 2024](https://ddnews.gov.in/en/ed-initiates-restitution-of-assets-in-mehul-choksi-case) “Properties worth over Rs 125 crore [...] have already been handed over to the Liquidator” 125 crore, Choksi case, at the time when the court allowed the sale of all 2,565.90 crore. Used only for an alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Fraud less property restored | Property that was attached but not handed over is not taken off. | The court allowed the sale of property worth 2,565.90 crore rupees in September 2024, and the money from the sales goes into deposits at the banks. Only 125 crore had been handed over in December 2024 and 310 crore by late 2025. | Take off everything attached in the Choksi case. *Disputed:* A reviewer would say that one magazine (Fortune India) calls this property already restored to the banks. The statements of the enforcement agency do not support that. | −$423M |
| Fraud less property restored | Nothing counts as a loss to society. | The jewellers gained what the bank lost. |  |  |
| Fraud less property restored | The later figure for property handed over in the Choksi case is used. | It is the newest that was found. | Use the 125 crore of December 2024. | +$34.7M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Dated by when it was found or collapsed; the conduct began in 2011.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [The Economic Times](https://economictimes.indiatimes.com/news/india/mehul-choksi-arrested-what-are-the-crimes-of-the-fugitive-diamantaire-who-hit-indian-banking-sector/articleshow/120269246.cms) | victim_financial_loss | INR 135,000,000,000 (2018) | Total fraud, before recoveries. |
| [The Hindu BusinessLine](https://www.thehindubusinessline.com/news/real-estate/properties-worth-22280-crore-from-fugitives-restored-to-banks-fm-tells-lok-sabha/article68996002.ece) | settlement_compensation | INR 10,525,800,000 (2024) | Property given back to banks in the Modi case. |
