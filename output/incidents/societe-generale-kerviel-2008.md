# Societe Generale unauthorised trading (Kerviel)

`societe-generale-kerviel-2008` · financial_market · started 2008-01-24 · confidence high

A trader hid very large index-futures positions behind false trades; unwinding them cost 4.9 billion euros.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $10.8B | $10.8B | $10.8B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $10.8B | $10.8B | $10.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Trading loss of the bank: victim_financial_loss | 10,776.2 | 10,800.4 | 10,800.4 | 0 | adopted |

### 1. Trading loss of the bank

The bank's loss, net of the trader's gains in 2007. The other side of the trades gained it, so it is a transfer at the level of society.

| | Formula | Gives | Stored, EUR of 2008 |
|---|---|---|---|
| low | `loss_press` | 4,900,000,000 | 4,900,000,000 |
| central | `loss_accounts` | 4,911,000,000 | 4,911,000,000 |
| high | `loss_accounts` | 4,911,000,000 | 4,911,000,000 |

To 2025 US dollars: divide by 0.6799 EUR for a dollar, then multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_press` | 4,900,000,000 | EUR | [France 24, 18 February 2009](https://www.france24.com/en/20090218-despite-crisis-societe-generale-posts-profits-2008-) “4.9-billion-euro loss” The same loss, rounded. |
| `loss_accounts` | 4,911,000,000 | EUR | [Societe Generale, 2008 financial statements](https://investors.societegenerale.com/sites/default/files/documents/R%C3%A9sultats%20financiers/2008%20EN/consolidated-financial-statements-31-12-2008.pdf) “-(4,911)” Net loss before tax, booked in the 2007 accounts. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Trading loss of the bank | Use the loss net of the trader's gains in 2007 | The accounts give the net figure and the bank's books bore the net amount. | Count the gross loss on unwinding the positions in January 2008, without the hidden gains of 2007 | not worked out |
| Trading loss of the bank | Price year 2008 although the loss was booked in the 2007 accounts | The positions were closed in January 2008. No other reason on record. | Use 2007 prices and the exchange rate of 2007, about 3 percent less in 2025 dollars | not worked out |
| the whole record | No legal cost is recorded | No reason on record. The basis covers only the trading loss. | Look up the fine by the French regulator and apply the usual rule, as in the Sumitomo and UBS records | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Societe Generale 2008 financial statements](https://investors.societegenerale.com/sites/default/files/documents/R%C3%A9sultats%20financiers/2008%20EN/consolidated-financial-statements-31-12-2008.pdf) | victim_financial_loss | EUR 4,911,000,000 (2007) | Net loss booked in the 2007 accounts, before tax. |
| [France 24](https://www.france24.com/en/20090218-despite-crisis-societe-generale-posts-profits-2008-) | victim_financial_loss | EUR 4,900,000,000 (2008) | Same loss. |
