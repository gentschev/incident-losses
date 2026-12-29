# Ronin Bridge theft (Axie Infinity)

`ronin-bridge-theft-2022` · cyber · started 2022-03-23 · confidence high

North Korean hackers obtained five of nine approval keys and withdrew ether and stablecoins from the network behind a popular online game. Nobody noticed for six days.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $540M | $601M | $684M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $540M | $601M | $684M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Coins taken less coins returned: victim_financial_loss | 540.1 | 600.6 | 684.2 | 0 | calculated |

### 1. Coins taken less coins returned

$552 million at the price on the day of the theft, less about $6 million (60 million Norwegian kroner) that Norway's economic crime authority, Økokrim, seized and transferred to Ronin in 2024. US agents seized about $30 million in September 2022, about a tenth of the stolen coins, worth about $55 million at the theft price; no source read says it was handed over, so only low deducts it. High uses the price when the theft was noticed six days later.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `value_on_day - norway - us_share * value_on_day` | 490,800,000 | 491,000,000 |
| central | `value_on_day - norway` | 546,000,000 | 546,000,000 |
| high | `value_when_noticed` | 622,000,000 | 622,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `value_on_day` | 552,000,000 | USD | [Decrypt](https://decrypt.co/109286/investigators-recover-30m-stolen-crypto-axie-infinity-hack) “that much crypto was worth $552 million at the time of the attack, but had grown to $622 million” Value on 23 March 2022. |
| `value_when_noticed` | 622,000,000 | USD | [Decrypt](https://decrypt.co/109286/investigators-recover-30m-stolen-crypto-axie-infinity-hack) “that much crypto was worth $552 million at the time of the attack, but had grown to $622 million” Value on 29 March 2022. |
| `norway` | 6,000,000 | USD | [Økokrim, Norwegian economic crime authority](https://www.okokrim.no/nok-60-million-confiscated-in-the-axie-case.6671030-549344.html) “NOK 60 million confiscated in the Axie case” 60 million kroner at about 10 kroner to the dollar. |
| `us_share` | 0.1 | share of the stolen coins | [Chainalysis, via Reuters](https://www.reuters.com/technology/us-seizes-30-mln-crypto-north-korea-linked-hackers-2022-09-08/) “The seizures represent about 10% of the total funds stolen in March from Ronin Network” Seized by US agents in September 2022. The coins were worth $30 million then and about $55 million at the theft price. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Coins taken less coins returned | The coins seized by US agents are not taken off. | No source read says that they were handed back. | Take them off. | −$60.7M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The company and its investors repaid users, so the loss moved to them.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Decrypt, value at the time of the theft](https://decrypt.co/109286/investigators-recover-30m-stolen-crypto-axie-infinity-hack) | victim_financial_loss | USD 552,000,000 (2022) | Value on 23 March. It was worth about $622 million on 29 March when the theft was found, which is the figure usually quoted. |
| [Økokrim (Norwegian economic crime authority)](https://www.okokrim.no/nok-60-million-confiscated-in-the-axie-case.6671030-549344.html) | other | NOK 60,000,000 (2023) | Seized in Norway and transferred to Ronin |
