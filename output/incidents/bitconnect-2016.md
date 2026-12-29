# BitConnect

`bitconnect-2016` · fraud · started 2018-01 · confidence low

A scheme claiming to trade with a 'trading bot' paid old investors with new investors' money.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.1B | $2.63B | $3.15B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $2.1B | $2.63B | $3.15B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money taken less payouts: victim_financial_loss | 2,101.5 | 2,626.8 | 3,152.2 | 0 | assumed |
| 2 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Money taken less payouts

High: $2.4 billion taken in. Low deducts a third for payouts to earlier investors, the share found in OneCoin; no figure exists for this scheme. Central is the midpoint.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `taken * profits / sales` | 1,597,614,077 | 1,600,000,000 |
| central | `mean(taken * profits / sales, taken)` | 1,998,807,038 | 2,000,000,000 |
| high | `taken` | 2,400,000,000 | 2,400,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 2. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `taken` | 2,400,000,000 | USD | [US Department of Justice](https://www.justice.gov/archives/opa/pr/bitconnect-founder-indicted-global-24-billion-cryptocurrency-scheme) “obtained approximately $2.4 billion from investors” |
| `sales` | 3,353,000,000 | EUR | [US Attorney, Southern District of New York, 2019, on OneCoin](https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-charges-against-leaders-onecoin-multibillion-dollar) “OneCoin Ltd. generated €3.353 billion in sales revenue and earned “profits” of €2.232 billion” Sales of OneCoin, another scheme. |
| `profits` | 2,232,000,000 | EUR | [US Attorney, Southern District of New York, 2019, on OneCoin](https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-charges-against-leaders-onecoin-multibillion-dollar) “OneCoin Ltd. generated €3.353 billion in sales revenue and earned “profits” of €2.232 billion” Profits of OneCoin, another scheme. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Money taken less payouts | The share paid out by OneCoin is applied to BitConnect. | No figure exists for BitConnect. | Take off nothing. *Disputed:* A reviewer would say that a share from another scheme says little about this one. | +$525M |
| Money taken less payouts | The central amount is the midpoint. | It is not known how much earlier investors were paid. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The gross figure is often quoted as the loss. Dated by when it was found or collapsed; the conduct began in 2016.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Department of Justice](https://www.justice.gov/archives/opa/pr/bitconnect-founder-indicted-global-24-billion-cryptocurrency-scheme) | victim_financial_loss | USD 2,400,000,000 (2017) | Money taken in, before payouts to earlier investors. |
| [US Attorney, Southern District of California](https://www.justice.gov/usao-sdca/pr/victims-bitconnect-scheme-receive-more-17-million-compensate-losses) | settlement_compensation | USD 17,600,000 (2023) | Restitution ordered to about 800 victims. |
