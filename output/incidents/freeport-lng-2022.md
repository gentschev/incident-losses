# Freeport LNG explosion

`freeport-lng-2022` · industrial · started 2022-06-08 · confidence low

A trapped LNG pipe segment ruptured; the export terminal was offline for many months.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.44B | $7B | $9.94B |
| Loss to society | $1.84B | $3.65B | $5.12B |
| Loss to those harmed, lives and injuries priced | $3.44B | $7B | $9.94B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repair of the terminal: property_damage | 242.0 | 302.5 | 302.5 | 1 | adopted |
| 2 | Terminal owner's lost margin: business_interruption | 503.8 | 503.8 | 857.0 | 0.5 | calculated |
| 3 | Customers' cost of replacing the gas: business_interruption | 2,693.8 | 6,190.6 | 8,784.0 | 0.5 | calculated |

### 1. Repair of the terminal

Repair cost of $275M (Reuters). The plant was two to three years old. Low takes off 20 percent for age and upgrades (our assumption).

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `repair_cost*(1-age_deduction)` | 220,000,000 | 220,000,000 |
| central | `repair_cost` | 275,000,000 | 275,000,000 |
| high | `repair_cost` | 275,000,000 | 275,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 2. Terminal owner's lost margin

The owner's lost margin: $583M of insurance received by mid January 2023 less $125M for property (S&P Global Ratings). It is a floor, because the terminal was shut until February 2023. So low is the same amount, and high is the standard range for an estimate. The shares of JERA and Osaka Gas in the terminal are part of this row. Share 0.5: other sellers could supply part.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `insurance_received-insurance_property` | 458,000,000 | 458,000,000 |
| central | `insurance_received-insurance_property` | 458,000,000 | 458,000,000 |
| high | `(insurance_received-insurance_property)*range_estimate_high` | 778,600,000 | 779,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 3. Customers' cost of replacing the gas

What the buyers lost because they had to replace the gas at the prices of 2022. Two published a figure for the year to March 2023: Osaka Gas 131.7bn yen, and JERA 89.6bn yen after tax, or 124bn before tax at 28 percent. Both leave out what they lost as part owners of the terminal. They hold 4.64M of the 13.4M tons a year under contract. Central assumes that BP, TotalEnergies and SK lost as much per ton. Low is the two published figures plus the first $500M reported for BP. High is a consultancy's $8B for all buyers at market prices. Share 0.5: the price of 2022 was far above the cost of supply, so a large part of what the buyers paid was gained by other gas sellers. The rest is a real loss, because no other plant had room to make up the missing gas.

| | Formula | Gives | Stored, JPY of 2022 |
|---|---|---|---|
| low | `(osaka_gas_buyer+jera_after_tax/(1-tax_rate))+bp_first_hit*fx("JPY",2022)` | 321,893,514,666 | 322,000,000,000 |
| central | `(osaka_gas_buyer+jera_after_tax/(1-tax_rate))*contracts_all/(contract_osaka+contract_jera)` | 739,727,490,421 | 740,000,000,000 |
| high | `press_high*fx("JPY",2022)` | 1,051,985,123,550 | 1,050,000,000,000 |

To 2025 US dollars: divide by 131.5 JPY for a dollar, then multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `repair_cost` | 275,000,000 | USD | [Reuters, 14 December 2023](https://www.reuters.com/business/energy/freeport-lng-settles-with-us-epa-over-safety-failures-june-2022-texas-blast-2023-12-14/) “$275 million” |
| `age_deduction` | 0.2 | share | **Our judgement.** The plant was two to three years old and some work improved it. 20 percent is our assumption, used in the low value only. |
| `contracts_all` | 13,400,000 | tonnes a year | [Freeport LNG, company page](https://freeportlng.com/our-business/gas-liquefaction) “a total of 13.4 mtpa of production capacity under 20-year use-or-pay liquefaction tolling agreements” Osaka Gas, JERA, BP, TotalEnergies and SK. A small contract of Trafigura is not in this total. |
| `contract_osaka` | 2,320,000 | tonnes a year | [Osaka Gas, 10 December 2019](https://www.osakagas.co.jp/en/whatsnew/__icsFiles/afieldfile/2019/12/10/191210.pdf) “Osaka Gas and JERA will respectively lift approximately 2.32 MTPA of LNG” |
| `contract_jera` | 2,320,000 | tonnes a year | [Osaka Gas, 10 December 2019](https://www.osakagas.co.jp/en/whatsnew/__icsFiles/afieldfile/2019/12/10/191210.pdf) “Osaka Gas and JERA will respectively lift approximately 2.32 MTPA of LNG” |
| `insurance_received` | 583,000,000 | USD | [S&P Global Ratings, 13 January 2023](https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/2936463) “To date, Freeport has received $583 million in insurance proceeds, of which $125 million was allocated to property damage” Received by mid January 2023. The terminal was shut until February 2023. |
| `insurance_property` | 125,000,000 | USD | [S&P Global Ratings, 13 January 2023](https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/2936463) “To date, Freeport has received $583 million in insurance proceeds, of which $125 million was allocated to property damage” |
| `osaka_gas_buyer` | 131,700,000,000 | JPY | [Osaka Gas, results for the year to March 2023, 8 May 2023](https://www.daigasgroup.com/en/ir/library/financial-results/__icsFiles/afieldfile/2023/05/08/20230508_2e.pdf) “Cost incurred for the procurement of replacement LNG Gas business gross profit -131.7” Cost of replacement gas and losses on wholesale contracts. Leaves out 15.9 billion yen that the company lost as part owner of the terminal, which is in the row for the owner. |
| `jera_after_tax` | 89,600,000,000 | JPY | [JERA, results for the year to March 2023](https://www.jera.co.jp/static/files/en/ir/library/pdf/%E3%80%90%E4%BF%AE%E6%AD%A3%E7%89%88%E3%80%9120224Q_Investors%20Meeting.pdf) “Impact on LNG spot procurement -89.6” After tax. The report links it to the Freeport fire. It is the cost of buying other gas, without the share in the terminal that JERA owns. |
| `tax_rate` | 0.28 | share | **Our judgement.** Usual rate of Japanese company tax, used to bring the after-tax figure of JERA back to a loss before tax. |
| `bp_first_hit` | 500,000,000 | USD | [Reuters, August 2022, via Fox Business](https://www.foxbusiness.com/economy/lng-traders-absorb-huge-losses-supply-outages) “BP took a more than $500 million hit to replace LNG cargoes lost” From industry sources, in the second month of an outage of eight months. BP did not confirm it. |
| `press_low` | 6,000,000,000 | USD | [Capra Energy, a consultancy, via Reuters, August 2022](https://www.euronews.com/next/2022/08/11/freeport-lng-texas) “will probably be within the range of about $6-$8 billion, on a collective basis” All buyers, at market prices. Used only for the alternative. |
| `press_high` | 8,000,000,000 | USD | [Capra Energy, a consultancy, via Reuters, August 2022](https://www.euronews.com/next/2022/08/11/freeport-lng-texas) “will probably be within the range of about $6-$8 billion, on a collective basis” All buyers, at market prices of August 2022. The consultant says that some cargoes may not need replacing. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Repair of the terminal | Use the repair cost with nothing taken off for age in the central value | The plant was two to three years old. | Take off the 20 percent used in the low value | −$60.5M |
| Customers' cost of replacing the gas | Scale the two published losses to all buyers by contract volume | All five buyers lost the same product for the same eight months. The result, $5.6 billion, is just below the $6 to $8 billion of the consultancy. | Count only what was published *Disputed:* A reader could prefer published figures only. | −$3.5B |
| Customers' cost of replacing the gas | Do not use the consultancy's range for the central value | It values every lost cargo at the market price of August 2022. Prices fell later, and not every cargo was replaced. | Use the middle of its range | +$1.51B |
| Customers' cost of replacing the gas | Half of the loss of the buyers is a loss to society | Other gas sellers gained from the high price. How much is not measured, so the rule for "partly" applies. | Count all of it, because every cargo bought was taken from another buyer *Disputed:* No other plant had spare capacity in 2022, so a share of 1 can be defended. | not worked out |
| Terminal owner's lost margin | Insurance paid for lost trade stands in for the lost margin | No figure from the owner was found. The insurance is a floor. | Lost volume times the liquefaction fee *Disputed:* A reviewer would keep insurance as evidence of the firm's own loss only. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 0 / 0 / 0 (low / central / high). None: no injuries or deaths (US Pipeline and Hazardous Materials Safety Administration, June 2022).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Most of the loss fell on customers who had to buy other gas. Two of the five buyers, Osaka Gas and JERA, published a full figure. It is scaled to all five by contract volume. Counting only what was published would take off $3.5 billion.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Reuters](https://www.reuters.com/business/energy/freeport-lng-settles-with-us-epa-over-safety-failures-june-2022-texas-blast-2023-12-14/) | direct_damage | USD 275,000,000 (2022) | Damage |
| [S&P Global Ratings](https://www.spglobal.com/ratings/en/regulatory/article/-/view/sourceId/12545168) | insured | USD 236,000,000 (2022) | Insurance received to date; 80M of it for property damage |
| [Osaka Gas forecast, via LNG Prime](https://lngprime.com/asia/japans-osaka-gas-expects-higher-freeport-lng-loss/73009) | business_interruption | JPY 149,500,000,000 (2022) | Effect on profit for the year to March 2023, one customer. |
| [JERA, via Reuters](https://finance.yahoo.com/news/rpt-1-japans-jera-raises-020057287.html) | business_interruption | JPY 110,000,000,000 (2022) | Effect on profit, one customer, mostly the extra cost of other fuel. |
