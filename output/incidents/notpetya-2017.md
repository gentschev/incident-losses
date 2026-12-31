# NotPetya

`notpetya-2017` · cyber · started 2017-06-27 · confidence medium

Russian military malware spread through a Ukrainian tax program and permanently scrambled computers. It escaped to Merck, Maersk, FedEx, Saint-Gobain, Mondelez and others within hours.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.14B | $12.3B | $22.4B |
| Loss to society | $1.79B | $4.33B | $7.34B |
| Loss to those harmed, lives and injuries priced | $3.14B | $12.3B | $22.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Profit lost at eight named companies: business_interruption | 1,312.1 | 1,602.4 | 2,640.0 | 0.5 | calculated |
| 2 | Repair and rebuilding at named companies: response_cleanup | 575.3 | 575.3 | 719.7 | 1 | calculated |
| 3 | Ukraine's lost output: output_loss | 331.0 | 551.6 | 735.5 | 1 | adjusted |
| 4 | Other direct victims: other_loss | not measured | not measured | not measured | not known |  |
| 5 | Customers' lost profit: business_interruption | 919.4 | 9,587.9 | 18,256.4 | 0.25 | adjusted |

### 1. Profit lost at eight named companies

Profit lost at eight companies that gave a figure. Effect on operating profit as stated by the company, repairs included: FedEx $400 million, Maersk $275 million (middle of $250 to $300 million), Saint-Gobain 80 million euros or $90 million, WPP $15 million. Lost sales times gross margin: Merck $410 million at 68 percent or $280 million, Reckitt $117 million at 60 percent or $70 million, Mondelez $104 million at 39 percent or $40 million. Nuance: effect on earnings of $0.25 a share, $73 million, less $24 million of repair in the next row. The New York Fed table has $43 million for Beiersdorf. It is not counted, because the text beside it names only 35 million euros of sales that moved to the next quarter, about the same amount. Low takes half of the amounts of Merck, Reckitt, Nuance and Mondelez as made up later. High replaces the lost profit of Merck by its $1.4 billion insurance claim less the $330 million of repair in the next row. Rivals and stocks could replace part, so the share is 0.5.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `stated_effects + 0.5 * (merck_sales * gm_merck + reckitt_sales * gm_reckitt + nuance_lost_profit + mondelez_sales * gm_mondelez)` | 999,319,659 | 999,000,000 |
| central | `stated_effects + merck_sales * gm_merck + reckitt_sales * gm_reckitt + nuance_lost_profit + mondelez_sales * gm_mondelez` | 1,218,264,824 | 1,220,000,000 |
| high | `stated_effects + merck_sales * gm_merck + reckitt_sales * gm_reckitt + nuance_lost_profit + mondelez_sales * gm_mondelez - merck_sales * gm_merck + merck_claim - merck_repair` | 2,009,464,824 | 2,010,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 2. Repair and rebuilding at named companies

Repair and rebuilding at companies that stated it apart: Merck $330 million before insurance, Mondelez $84 million, Nuance $24 million. Repair at FedEx, Maersk and Saint-Gobain is inside the line above. The costs were booked, so low equals central. High adds a quarter, the standard for booked costs.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `merck_repair + mondelez_repair + nuance_repair` | 438,000,000 | 438,000,000 |
| central | `merck_repair + mondelez_repair + nuance_repair` | 438,000,000 | 438,000,000 |
| high | `(merck_repair + mondelez_repair + nuance_repair) * range_reported_high` | 547,500,000 | 548,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 3. Ukraine's lost output

Ukraine. The finance minister claimed 0.5 percent of national output, about $560 million (high). Central takes a quarter off, because it was an early political statement, a police chief called such calculations arbitrary, and some output was made up later. Low is the standard for an estimate, 0.6 times central.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `ukraine_claim * claim_share * range_estimate_low` | 252,000,000 | 252,000,000 |
| central | `ukraine_claim * claim_share` | 420,000,000 | 420,000,000 |
| high | `ukraine_claim` | 560,000,000 | 560,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 4. Other direct victims

Other direct victims that never published a figure, such as law firms, hospitals, Rosneft, Russian Railways and smaller subsidiaries. The earlier $500 million was assumed as a share of the named companies.

### 5. Customers' lost profit

Customers of the companies hit. Crosignani, Macchiavelli and Silva (New York Fed Staff Report 937; Journal of Financial Economics, 2023) find that 233 customers lost 1.3 percent of assets in operating profit, against others in the same industry, or $7.3 billion. The standard error is 0.6 points, so the 95 percent range is about $0.7 billion to $13.9 billion. Customers with five or more suppliers lost nothing, which means rivals and other suppliers filled much of the gap. The share is therefore 0.25.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `customer_loss * (coef - 1.96 * se) / coef` | 696,307,692 | 700,000,000 |
| central | `customer_loss` | 7,300,000,000 | 7,300,000,000 |
| high | `customer_loss * (coef + 1.96 * se) / coef` | 13,903,692,308 | 13,900,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `fedex` | 400,000,000 | USD | [FedEx 10-K, fiscal 2018](https://www.sec.gov/Archives/edgar/data/1048911/000156459018016877/fdx-10k_20180531.htm) “Our results for 2018 were negatively impacted by the NotPetya cyberattack by an estimated $400 million” Effect on operating profit, repairs included. |
| `maersk` | 275,000,000 | USD | [Wired, on Maersk chairman Snabe](https://www.wired.com/story/notpetya-cyberattack-ukraine-russia-code-crashed-the-world/) “NotPetya cost Maersk between $250 million and $300 million” Middle of the range. |
| `sg_eur` | 80,000,000 | EUR | [Saint-Gobain half-year report 2017](https://www.saint-gobain.com/sites/saint-gobain.com/files/rapport_financier_semestriel_2017.pdf) “-80 millions d’euros sur le résultat d’exploitation” Full-year effect on operating income. |
| `wpp` | 15,000,000 | USD | [New York Fed Staff Report 937, table of firms directly affected](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) About $15 million before insurance. |
| `merck_sales` | 410,000,000 | USD | [Merck 10-K, fiscal 2018](https://www.sec.gov/Archives/edgar/data/310158/000031015819000014/mrk1231201810k.htm) Sales lost in 2017 ($260 million) and 2018 ($150 million). |
| `gm_merck` | 0.68 | share | [Merck results for 2017 (8-K, February 2018)](https://www.sec.gov/Archives/edgar/data/310158/000110465918006007/a18-5152_1ex99d1.htm) “The gross margin was 68.2 percent for the full year of 2017” |
| `reckitt_sales` | 117,000,000 | USD | [New York Fed Staff Report 937, table of firms directly affected](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) The table calls it losses. The company spoke of about £100 million of lost revenue. |
| `gm_reckitt` | 0.6 | share | [Reckitt Benckiser annual report 2017](https://www.reckitt.com/media/3355/rb-annual-report-2017.pdf) “Reported Gross Margin 59.7%” |
| `mondelez_sales` | 103,584,000 | USD | [Mondelez 10-K, fiscal 2017](https://www.sec.gov/Archives/edgar/data/1103982/000119312518037332/d466496d10k.htm) Lost revenue of 0.4 percent of net revenue of $25,896 million. |
| `gm_mondelez` | 0.389 | share | [Mondelez 2017 results](https://ir.mondelezinternational.com/news-releases/news-release-details/mondelez-international-reports-2017-results) “Gross Profit Margin 38.9%” |
| `merck_repair` | 330,000,000 | USD | [New York Fed Staff Report 937, table of firms directly affected](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) Remediation before insurance, as given in the basis. The Merck 10-K gives $285 million net and $45 million insurance. |
| `mondelez_repair` | 84,000,000 | USD | [New York Fed Staff Report 937, table of firms directly affected](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) “The forensic analysis and restoration of all IT networks cost $84 million.” Forensics and restoration. |
| `nuance_repair` | 24,000,000 | USD | [New York Fed Staff Report 937, table of firms directly affected](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) Restoration costs. |
| `ukraine_claim` | 560,000,000 | USD | [Ukraine finance minister, 0.5 percent of GDP, as cited in an academic review](https://cdn.governance.ai/Report_Assessing_the_Risk_of_AI_Enabled_Computer_Worms.pdf) Converted to dollars by the citing author. |
| `customer_loss` | 7,300,000,000 | USD | [Crosignani, Macchiavelli and Silva, New York Fed Staff Report 937](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) “A conservative estimate implies a $7.3 billion loss by the affected customers” 233 customers against others in the same industry. |
| `coef` | 1.3 | percent of assets | [Crosignani, Macchiavelli and Silva, New York Fed Staff Report 937](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) Lost operating profit of customers. |
| `se` | 0.6 | percent of assets | [Crosignani, Macchiavelli and Silva, New York Fed Staff Report 937](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) Standard error. |
| `nuance_eps` | 0.25 | USD a share | [Nuance, results for fiscal 2017](https://www.globenewswire.com/news-release/2017/11/28/1207119/0/en/Nuance-Announces-Fourth-Quarter-and-Fiscal-Year-2017-Results.html) “the effect of the incident on fiscal 2017 GAAP earnings per share was approximately $(0.25)” Lost profit and repair together. |
| `nuance_net_loss` | 151,000,000 | USD | [Nuance, results for fiscal 2017](https://www.globenewswire.com/news-release/2017/11/28/1207119/0/en/Nuance-Announces-Fourth-Quarter-and-Fiscal-Year-2017-Results.html) “GAAP net loss of $(151.0) million, or $(0.52) per share” |
| `nuance_net_loss_share` | 0.52 | USD a share | [Nuance, results for fiscal 2017](https://www.globenewswire.com/news-release/2017/11/28/1207119/0/en/Nuance-Announces-Fourth-Quarter-and-Fiscal-Year-2017-Results.html) “GAAP net loss of $(151.0) million, or $(0.52) per share” |
| `merck_claim` | 1,400,000,000 | USD | Merck claim against its property insurers, as in the record summary (no link kept) Lost sales and repair together. |
| `claim_share` | 0.75 | share | **Our judgement.** A quarter is taken off. The claim was an early political statement, a police chief called such calculations arbitrary, and output lost in a stop of a few days is partly made up later. |
| `beiersdorf_sales_eur` | 35,000,000 | EUR | [New York Fed Staff Report 937, table of firms directly affected](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) “35 million euros worth of second quarter sales were delayed to the third quarter” Sales that came back. Not counted. |
| `nuance_lost_profit` | 48,596,154 | USD | `nuance_eps * nuance_net_loss / nuance_net_loss_share - nuance_repair` Effect on profit less the repair, which is in the next row. |
| `stated_effects` | 780,374,494 | USD | `fedex + maersk + sg_eur / fx("EUR", 2017) + wpp` Effect on profit as stated, repairs included. |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Customers' lost profit | The whole estimated loss of customers is counted. | It is from a study published in a journal that compares them with others in the same industry. | Count only the named companies. *Disputed:* A reviewer would say the claim that cyber losses reach this size rests on one estimate of downstream effects. | −$9.59B |
| Customers' lost profit | A quarter is a loss to society. | Customers with five or more suppliers lost nothing, so rivals and other suppliers filled much of the gap. | *Disputed:* A reviewer would say this shows resilience among exposed firms but does not measure what rivals gained, so the 25 percent share is an assumption. | not worked out |
| Profit lost at eight named companies | Company effects on operating profit are used where stated, otherwise lost sales times gross margin. | Lost sales are revenue, so lost profit is smaller. | Take half of the sales figures as made up later, as in the low case. *Disputed:* A reviewer would want a firm by firm reconciliation, because repair costs inside this row get a 50 percent society share and separately stated repairs get 100 percent. | −$288M |
| Ukraine's lost output | The finance minister's figure is discounted. | It was an early political statement and some output was recovered. | Use the claim. | +$184M |
| Other direct victims | Left unmeasured. | No figure was found for victims beyond the named companies, their customers and Ukraine. |  |  |
| Profit lost at eight named companies | Beiersdorf is not counted. | The New York Fed table has $43 million of costs, but its text names only 35 million euros of sales that moved to the next quarter. | Count the delayed sales as a loss. | +$51.9M |

This record is also in `data/scope_tests.csv`: NotPetya with a quarter less lost by customers of the victims. Well inside the error range of the one study

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

More than half of the total is the profit lost by customers of the companies hit, from one econometric study with a wide error range, so the class above $10 billion is uncertain. The loss to society is about $4 billion. Wired's list overstates some firms: it gives Saint-Gobain $384 million, while the company put the full-year effect at under 250 million euros of sales and 80 million euros of operating income. The Merck court case confirms more than 40,000 Merck computers in 64 countries.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [White House assessment, via Wired](https://www.wired.com/story/notpetya-cyberattack-ukraine-russia-code-crashed-the-world/) | total_economic | USD 10,000,000,000 (2017) | No calculation has ever been published. The figure was confirmed verbally by a former official. |
| [Crosignani, Macchiavelli and Silva, New York Fed Staff Report 937](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr937.pdf) | total_economic | USD 9,100,000,000 (2017) | $1.8 billion reported by eight listed victims plus an estimated $7.3 billion fall in profits at their customers. The second part is a statistical estimate that does not net off gains at rivals or sales made later. |
| [Centre for the Governance of AI (GovAI), Halstead and Righetti 2026](https://cdn.governance.ai/Report_Assessing_the_Risk_of_AI_Enabled_Computer_Worms.pdf) | total_economic | USD 10,000,000,000 (2026) | Plausible range $3 billion to $10 billion. Ukraine-based methods give about $2.6 billion; the New York Fed method adjusted upward gives about $17 billion. |
| [PCS (Verisk) insured loss, via Reinsurance News](https://www.reinsurancene.ws/petya-cyber-industry-loss-passes-3bn-driven-by-merck-silent-cyber-pcs/) | insured | USD 3,000,000,000 (2018) | Insurance claims, about $2 billion of it Merck. The Merck part is well above the loss Merck itself reported and was partly in dispute. |
| [Merck 10-K, fiscal 2018](https://www.sec.gov/Archives/edgar/data/310158/000031015819000014/mrk1231201810k.htm) | other | USD 740,000,000 (2017) | Our sum: $410 million of lost sales over two years, $285 million of net costs and $45 million of insurance already received. Lost sales are revenue, so lost profit was smaller. |
| [FedEx 10-K, fiscal 2018](https://www.sec.gov/Archives/edgar/data/1048911/000156459018016877/fdx-10k_20180531.htm) | business_interruption | USD 400,000,000 (2018) | Effect on operating profit at the TNT Express unit, including repair costs. |
