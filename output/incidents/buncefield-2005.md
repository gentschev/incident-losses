# Buncefield fuel depot explosion

`buncefield-2005` · industrial · started 2005-12-11 · confidence medium

A tank overfilled after a level gauge and independent high-level switch failed, and the vapour cloud exploded.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.5B | $2.46B | $3.09B |
| Loss to society | $1.24B | $2.03B | $2.58B |
| Loss to those harmed, lives and injuries priced | $1.5B | $2.46B | $3.16B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Claims of firms, residents and councils: other_loss | 1,030.8 | 1,718.1 | 2,061.7 | 0.75 | adjusted |
| 2 | Extra cost to airlines: business_interruption | 404.1 | 673.5 | 964.9 | 1 | adopted |
| 3 | Emergency response, regulators and water: response_cleanup | 66.0 | 66.0 | 66.0 | 1 | adopted |

### 1. Claims of firms, residents and councils

Claims of 625M pounds against the operators of the site, from firms on and off the site, residents and local authorities (Major Incident Investigation Board, final report, 2008). High is the total of more than 750M that the High Court heard in March 2009. These are amounts claimed; low assumes that 60 percent was accepted. They mix property and lost trade, and a small part is for 43 mostly minor injuries. The cost of rebuilding the site, about 70M, is only partly inside. Share 0.75: half is taken as property at 1 and half as lost trade at 0.5 (our assumption).

| | Formula | Gives | Stored, GBP of 2008 |
|---|---|---|---|
| low | `claims*accepted_share` | 375,000,000 | 375,000,000 |
| central | `claims` | 625,000,000 | 625,000,000 |
| high | `claims_court` | 750,000,000 | 750,000,000 |

To 2025 US dollars: divide by 0.544 GBP for a dollar, then multiply by 1.4953 (US consumer prices).

### 2. Extra cost to airlines

Extra cost to airlines of 245M pounds, mainly from fuel rationing at Heathrow and extra fuel stops (same report). The report says that this figure rests on less robust data. Low is the standard range for an estimate. High is what is left for airlines if the total was 1bn pounds, the figure that the report says it comes close to. Share 1: extra spending.

| | Formula | Gives | Stored, GBP of 2008 |
|---|---|---|---|
| low | `aviation*range_estimate_low` | 147,000,000 | 147,000,000 |
| central | `aviation` | 245,000,000 | 245,000,000 |
| high | `report_total-claims-emergency-regulators-water` | 351,000,000 | 351,000,000 |

To 2025 US dollars: divide by 0.544 GBP for a dollar, then multiply by 1.4953 (US consumer prices).

### 3. Emergency response, regulators and water

Emergency response 7M, regulators and government 15M and drinking water 2M pounds (same report).

| | Formula | Gives | Stored, GBP of 2008 |
|---|---|---|---|
| low | `emergency+regulators+water` | 24,000,000 | 24,000,000 |
| central | `emergency+regulators+water` | 24,000,000 | 24,000,000 |
| high | `emergency+regulators+water` | 24,000,000 | 24,000,000 |

To 2025 US dollars: divide by 0.544 GBP for a dollar, then multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `claims` | 625,000,000 | GBP | [Buncefield Major Incident Investigation Board, final report volume 1, 2008](https://www.icheme.org/media/13707/buncefield-miib-final-report-volume-1.pdf) “Site operators (compensation claims) £625” Amounts claimed: £103 million by firms on the site, £488 million by other firms, £30 million by residents and £4 million by local authorities. |
| `accepted_share` | 0.6 | share | **Our judgement.** These are amounts claimed before the civil case. Low assumes that 60 percent was accepted. |
| `aviation` | 245,000,000 | GBP | [Buncefield Major Incident Investigation Board, final report volume 1, 2008](https://www.icheme.org/media/13707/buncefield-miib-final-report-volume-1.pdf) “Aviation £245” Table 1 of the report. Mainly fuel rationing at Heathrow and extra fuel stops. The report says this rests on less robust data. |
| `emergency` | 7,000,000 | GBP | [Buncefield Major Incident Investigation Board, final report volume 1, 2008](https://www.icheme.org/media/13707/buncefield-miib-final-report-volume-1.pdf) “Emergency response £7” |
| `regulators` | 15,000,000 | GBP | [Buncefield Major Incident Investigation Board, final report volume 1, 2008](https://www.icheme.org/media/13707/buncefield-miib-final-report-volume-1.pdf) “Competent Authority and Government response £15” Table 1 of the report. |
| `water` | 2,000,000 | GBP | [Buncefield Major Incident Investigation Board, final report volume 1, 2008](https://www.icheme.org/media/13707/buncefield-miib-final-report-volume-1.pdf) “Environmental impact (drinking water) £2” |
| `claims_court` | 750,000,000 | GBP | [The Independent, 21 March 2009, on the High Court ruling](https://www.independent.co.uk/news/uk/home-news/total-must-pay-for-buncefield-damage-1650602.html) “totalled more than £750m” Claims as put to the High Court. The New Law Journal gives the same figure. Other papers wrote £700 million. |
| `report_total` | 1,000,000,000 | GBP | [Buncefield Major Incident Investigation Board, final report volume 1, 2008](https://www.icheme.org/media/13707/buncefield-miib-final-report-volume-1.pdf) “The estimate of total quantifiable costs arising from the Buncefield incident comes close to £1 billion” Used for the high value of the cost to airlines. |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Claims of firms, residents and councils | Use the amounts claimed for the central value | They are the only figures in the report, which was written before the civil case ended. No accepted amounts were read. | Assume 60 percent was accepted | −$687M |
| Claims of firms, residents and councils | Count three quarters as a loss to society | Half is taken as property at 1 and half as lost trade at 0.5. The split is our assumption. | Use a split by kind of claim, if the court papers give one | not worked out |
| Claims of firms, residents and councils | Do not add the cost of rebuilding the site | The report puts it at about £70 million, partly covered by the claims of firms on the site, and leaves it out to avoid counting twice. | Add the part that the claims do not cover | not worked out |
| Claims of firms, residents and councils | Do not use the property loss in Marsh, $164 million | It covers the site only, and the claims already include firms on the site. |  |  |
| Extra cost to airlines | Count all of it as a loss to society | It is extra spending on fuel stops and rationing. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: not known / not known / 43 (low / central / high). 43 injured, mostly minor

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Buncefield Major Incident Investigation Board final report](https://www.icheme.org/media/13707/buncefield-miib-final-report-volume-1.pdf) | total_economic | GBP 894,000,000 (2008) | Claims (625M), aviation (245M), government and emergency; claims are amounts claimed |
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 248,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$164M; excludes business interruption, deaths, liability |
