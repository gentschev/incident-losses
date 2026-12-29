# AZF fertiliser plant explosion

`toulouse-azf-2001` · industrial · started 2001-09-21 · confidence medium

Stored off-specification ammonium nitrate exploded, damaging much of south Toulouse.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.27B | $3.49B | $4.3B |
| Loss to society | $2.27B | $3.49B | $4.3B |
| Loss to those harmed, lives and injuries priced | $2.38B | $4.11B | $8.08B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage and lost trade paid for: other_loss | 2,267.8 | 3,486.3 | 4,298.7 | 1 | adjusted |
| 2 | Payments for injuries: death_injury_compensation (beside the loss, not added) | 162.5 | 406.2 | 1,015.4 | 0 | assumed |

### 1. Damage and lost trade paid for

The owner of the plant, Grande Paroisse, says that more than 2.3bn euros were paid to victims (Actu Toulouse, 2017). In 2009 the count was 1.954bn for 71,000 property files and 16,000 injury files (figures of the parent company Total, passed on by the court). We take off 0.24bn for the injury files at 15,000 euros each (our assumption). Low is the insurers' early estimate of 1.5bn less the same share for injuries. High adds the plant itself, Marsh's $430M of 2001, because it is not clear whether that figure also holds damage outside the plant. The payments include some lost trade of about 1,600 firms, not separated.

| | Formula | Gives | Stored, EUR of 2002 |
|---|---|---|---|
| low | `insurers_2002*(1-injury_files*pay_per_injury/paid_by_owner)` | 1,343,478,261 | 1,340,000,000 |
| central | `paid_by_owner-injury_files*pay_per_injury` | 2,060,000,000 | 2,060,000,000 |
| high | `paid_by_owner-injury_files*pay_per_injury+plant_marsh*fx("EUR",2001)` | 2,540,109,227 | 2,540,000,000 |

To 2025 US dollars: divide by 1.058 EUR for a dollar, then multiply by 1.7898 (US consumer prices).

### 2. Payments for injuries

16,000 injury files at 15,000 euros on average. The split of the payments was not published in what we read, so the average is our assumption, and low and high are the standard range for an assumption.

| | Formula | Gives | Stored, EUR of 2002 |
|---|---|---|---|
| low | `(injury_files*pay_per_injury)*range_allowance_low` | 96,000,000 | 96,000,000 |
| central | `injury_files*pay_per_injury` | 240,000,000 | 240,000,000 |
| high | `(injury_files*pay_per_injury)*range_allowance_high` | 600,000,000 | 600,000,000 |

To 2025 US dollars: divide by 1.058 EUR for a dollar, then multiply by 1.7898 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `injury_files` | 16,000 | files | [La Depeche du Midi, 3 February 2009, figures of Total passed on by the court](https://www.ladepeche.fr/article/2009/02/03/534618-azf-pres-2-milliards-euros-indemnisations-ont-ete-verses-total.html) “71.000 pour dommages matériels et 16.000 pour dommages corporels, concernant 20.800 personnes” Beside 71,000 property files. Figures of the owner, passed on by the court. |
| `pay_per_injury` | 15,000 | EUR | **Our judgement.** Average payment per injury file. Our assumption, because the split of the payments was not published in what was read. Most files were for hearing damage and shock. |
| `insurers_2002` | 1,500,000,000 | EUR | [INERIS, in IChemE Loss Prevention Bulletin 179](https://www.icheme.org/media/4729/lpb_179_pp3-111.pdf) “a cost estimated by insurers of 1.5 billion euro” |
| `plant_marsh` | 430,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “The actual property damage loss as quantified at the time of occurrence” Original loss value in US dollars of 2001. Covers property, debris removal and clean-up. Leaves out lost trade, injuries and liability. The quote is the definition of the column; the amount stands in the table entry for this accident. |
| `paid_by_owner` | 2,300,000,000 | EUR | [Grande Paroisse, owner of the plant, via Actu Toulouse, 2017](https://actu.fr/occitanie/toulouse_31555/16-ans-apres-catastrophe-toulouse-victimes-dazf-ne-sont-toujours-pas-indemnisees_13301376.html) “plus de 2,3 milliards d’euros d’indemnisation ont été versés” All payments, injuries included. More than this amount. |
| `paid_to_2009` | 1,954,000,000 | EUR | [La Depeche du Midi, 3 February 2009, figures of Total passed on by the court](https://www.ladepeche.fr/article/2009/02/03/534618-azf-pres-2-milliards-euros-indemnisations-ont-ete-verses-total.html) “s'élevait au 1er janvier 2009 à 1,954 milliard d'euros” Earlier count. Used only for the alternative. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage and lost trade paid for | Count the whole sum as a loss to society | It includes some lost trade of about 1,600 firms. The source does not separate it. | Give the lost trade its own row with a share below 1 | not worked out |
| Payments for injuries | Assume 15,000 euros for each injury file | The split between property and injury payments was not published in what was read. | Use a court or insurance average for minor injuries | not worked out |
| Damage and lost trade paid for | Use the owner's latest total of payments for the central value | They are payments made, counted in 2017. The insurers' figure is an early estimate and is used for the low value. | Use the count of January 2009 | −$586M |
| Damage and lost trade paid for | Leave the owner's own plant out of the central value | The payments went to other people. The Marsh figure may hold part of the same damage, so adding it could count it twice. | Add the plant to the central value | +$813M |
| Damage and lost trade paid for | Treat the payments as 2002 prices | 85 percent were made by January 2009, but the last ones ran for more than ten years. | Price them at 2005 | −$275M |

## Lives and injuries

Deaths: 30 / 30 / 31 (low / central / high). IChemE/INERIS

Serious injuries: 300 / 1170 / 2242 (low / central / high). 1,170 taken into hospital (Mappemonde, 2002). Low: 300 stayed more than six days (French accident database ARIA, record 21329). High is all 2,242 injured.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [INERIS via IChemE Loss Prevention Bulletin 179](https://www.icheme.org/media/4729/lpb_179_pp3-111.pdf) | insured | EUR 1,500,000,000 (2002) | Insurers' estimate |
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 943,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$430M; excludes business interruption, deaths, liability |
| [La Depeche du Midi, court figures](https://www.ladepeche.fr/article/2009/02/03/534618-azf-pres-2-milliards-euros-indemnisations-ont-ete-verses-total.html) | settlement_compensation | EUR 1,954,000,000 (2002) | Paid by the owner to 1 January 2009: 71,000 property files and 16,000 injury files. Price year is that of the event. |
