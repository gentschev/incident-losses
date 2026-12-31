# Eschede ICE derailment

`eschede-1998` · transport · started 1998-06-03 · confidence medium

A broken wheel rim derailed an ICE train into a bridge.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $90.9M | $138M | $210M |
| Loss to society | $75.8M | $105M | $160M |
| Loss to those harmed, lives and injuries priced | $311M | $683M | $1.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Train, bridge and track: property_damage | 59.3 | 69.6 | 87.0 | 1 | adjusted |
| 2 | Rescue, clearing and investigation: response_cleanup | 11.2 | 22.4 | 39.3 | 1 | adjusted |
| 3 | Margin on lost rail travel: business_interruption | 20.2 | 44.9 | 67.3 | 0.25 | calculated |
| 4 | Payments to victims: death_injury_compensation (beside the loss, not added) | 23.6 | 50.5 | 168.4 | 0 | adjusted |
| 5 | Lawyers and administration: legal_admin | 0.2 | 1.5 | 16.8 | 1 | calculated |

### 1. Train, bridge and track

Train: insurers gave DM 50 million to 60 million, central takes the middle. It was seven years old and the insured value stands for market value. Plus about DM 7 million for the road bridge and track (assumed). Low and high take the two values of the train and 0.4 and 2.5 times the bridge and track.

| | Formula | Gives | Stored, DEM of 1998 |
|---|---|---|---|
| low | `train_low + bridge_track * range_allowance_low` | 52,800,000 | 52,800,000 |
| central | `mean(train_low, train_high) + bridge_track` | 62,000,000 | 62,000,000 |
| high | `train_high + bridge_track * range_allowance_high` | 77,500,000 | 77,500,000 |

To 2025 US dollars: divide by 1.76 DEM for a dollar, then multiply by 1.9750 (US consumer prices).

### 2. Rescue, clearing and investigation

DM 10M set aside by the railway for special investigations, which is the low value, plus about DM 10M for three days of rescue by 1,889 people and clearing the line (judgement). High takes 2.5 times our part.

| | Formula | Gives | Stored, DEM of 1998 |
|---|---|---|---|
| low | `special_investigations` | 10,000,000 | 10,000,000 |
| central | `special_investigations + rescue_clearing` | 20,000,000 | 20,000,000 |
| high | `special_investigations + rescue_clearing * range_allowance_high` | 35,000,000 | 35,000,000 |

To 2025 US dollars: divide by 1.76 DEM for a dollar, then multiply by 1.9750 (US consumer prices).

### 3. Margin on lost rail travel

The railway reported DM 100 million of lost revenue (Der Spiegel). Margin 40 percent, the default. Low applies it to the DM 45 million lost in June 1998. High uses 60 percent. Travellers could use cars and planes, so the share is 0.25.

| | Formula | Gives | Stored, DEM of 1998 |
|---|---|---|---|
| low | `june_lost_revenue * margin_other` | 18,000,000 | 18,000,000 |
| central | `lost_revenue * margin_other` | 40,000,000 | 40,000,000 |
| high | `lost_revenue * margin_high_case` | 60,000,000 | 60,000,000 |

To 2025 US dollars: divide by 1.76 DEM for a dollar, then multiply by 1.9750 (US consumer prices).

### 4. Payments to victims

The railway expected claims of DM 40-50M in all and had paid DM 21M after a year and a half (Tagesspiegel). High is the liability insurers' first estimate of DM 150M in 1998, which was the old central value.

| | Formula | Gives | Stored, DEM of 1998 |
|---|---|---|---|
| low | `paid_so_far` | 21,000,000 | 21,000,000 |
| central | `mean(expected_low, expected_high)` | 45,000,000 | 45,000,000 |
| high | `liability_first` | 150,000,000 | 150,000,000 |

To 2025 US dollars: divide by 1.76 DEM for a dollar, then multiply by 1.9750 (US consumer prices).

### 5. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, DEM of 1998 |
|---|---|---|---|
| low | `(paid_so_far) * legal_other_low` | 210,000 | 210,000 |
| central | `(mean(expected_low, expected_high)) * legal_other_central` | 1,350,000 | 1,350,000 |
| high | `(liability_first) * legal_other_high` | 15,000,000 | 15,000,000 |

To 2025 US dollars: divide by 1.76 DEM for a dollar, then multiply by 1.9750 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `bridge_track` | 7,000,000 | DEM | **Our judgement.** Road bridge and track, assumed. |
| `special_investigations` | 10,000,000 | DEM | [GE Frankona, 1998](https://geinsurancesolutions.com/erccorporate/inst/ic/lc/9810_tran.htm) “has allocated a further DEM 10 million to cover special investigations” Set aside for special investigations. |
| `rescue_clearing` | 10,000,000 | DEM | **Our judgement.** Allowance. Three days of rescue by 1,889 people and clearing the line. |
| `june_lost_revenue` | 45,000,000 | DEM | [GE Frankona](https://geinsurancesolutions.com/erccorporate/inst/ic/lc/9810_tran.htm) “Loss of earnings from rail travel in June alone came to approx. DEM 45 million.” |
| `lost_revenue` | 100,000,000 | DEM | [Der Spiegel, Deutsche Bahn figure](https://www.spiegel.de/wirtschaft/eschede-millionenentschaedigung-fuer-opfer-a-20588.html) “100 Millionen davon seien Umsatzausfälle” |
| `margin_high_case` | 0.6 | share | **Our judgement.** Higher margin in the high case. |
| `paid_so_far` | 21,000,000 | DEM | [Tagesspiegel](https://www.tagesspiegel.de/gesellschaft/panorama/21-millionen-mark-fur-die-opfer-des-bahnunglucks-656158.html) After a year and a half. |
| `expected_low` | 40,000,000 | DEM | [Tagesspiegel,](https://www.tagesspiegel.de/gesellschaft/panorama/21-millionen-mark-fur-die-opfer-des-bahnunglucks-656158.html) “Insgesamt rechne das Unternehmen mit Ansprüchen in Höhe von 40 bis 50 Millionen Mark” Total claims expected by the railway's ombudsman; DM 21M paid so far. |
| `expected_high` | 50,000,000 | DEM | [Tagesspiegel,](https://www.tagesspiegel.de/gesellschaft/panorama/21-millionen-mark-fur-die-opfer-des-bahnunglucks-656158.html) “Insgesamt rechne das Unternehmen mit Ansprüchen in Höhe von 40 bis 50 Millionen Mark” Total claims expected by the railway's ombudsman; DM 21M paid so far. |
| `liability_first` | 150,000,000 | DEM | [taz (Gerling estimate), 1998](https://taz.de/ICE-Unglueck-kostet-ueber-200-Millionen-Mark/!1338269/) “rund 150 Millionen Mark” Liability insurers' expected cost; train damage of DM55M is extra. |
| `train_low` | 50,000,000 | DEM | Insurers in 1998, as given in the basis (no link kept) Lower value given by insurers. |
| `train_high` | 60,000,000 | DEM | Insurers in 1998, as given in the basis (no link kept) Higher value given by insurers. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `margin_other` = 0.4, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Payments to victims | The railway's own expectation of DM 40M to 50M is central, not the insurers' first DM 150M. | It is later and includes what had been paid. | The insurers' estimate. | +$3.54M |
| Margin on lost rail travel | A quarter is a loss to society. | Travellers could use cars and planes. |  |  |

## Lives and injuries

Deaths: 100 / 101 / 101 (low / central / high). GE Frankona reports about 100

Serious injuries: 70 / 88 / 105 (low / central / high). 88 survivors badly injured (Swiss broadcaster SRF, 2025). German Wikipedia gives 105 injured, 70 of them seriously

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [taz (Gerling estimate)](https://taz.de/ICE-Unglueck-kostet-ueber-200-Millionen-Mark/!1338269/) | insured | DEM 150,000,000 (1998) | Liability insurers' expected cost; train damage of DM55M is extra. |
| [GE Frankona](https://geinsurancesolutions.com/erccorporate/inst/ic/lc/9810_tran.htm) | business_interruption | DEM 45,000,000 (1998) | June revenue loss. |
| [GE Frankona](https://geinsurancesolutions.com/erccorporate/inst/ic/lc/9810_tran.htm) | mitigation_post | DEM 30,000,000 (1998) | Precautionary wheelset replacement. |
| [Der Spiegel (Deutsche Bahn)](https://www.spiegel.de/wirtschaft/eschede-millionenentschaedigung-fuer-opfer-a-20588.html) | total_economic | DEM 150,000,000 (1998) | Cost to the railway, of which DM 100M lost revenue. |
| [Tagesspiegel](https://www.tagesspiegel.de/gesellschaft/panorama/21-millionen-mark-fur-die-opfer-des-bahnunglucks-656158.html) | settlement_compensation | DEM 45,000,000 (1998) | Total claims expected by the railway's ombudsman; DM 21M paid so far. |
| [GE Frankona](https://geinsurancesolutions.com/erccorporate/inst/ic/lc/9810_tran.htm) | direct_damage | DEM 50,000,000 to 60,000,000 (1998) | Train only. |
| [GE Frankona](https://geinsurancesolutions.com/erccorporate/inst/ic/lc/9810_tran.htm) | response_cleanup | DEM 10,000,000 (1998) | Special investigations. |
