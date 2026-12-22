# Feared events and prevention spending

Amounts are in 2025 US dollars unless the text says otherwise. The cases were chosen because they are well known, so they cannot show how often forecasts fail.

## What was forecast, spent and lost

| Case | Forecast | Prevention spending | Loss that happened | Why it stayed small |
|---|---|---|---|---|
| Y2K, 2000 | Up to $3.2T | $620B to $890B worldwide | About $0.2B documented; nobody measured the total | Both. Large mainframe users probably avoided failures. Italy, Russia, South Korea and most small firms did far less without visibly worse results |
| Ozone depletion (Montreal Protocol, 1987) | $0.9T of damage to 2060, before any health effect | $470B worldwide to 2060 | No figure | Prevention. The mechanism is well understood |
| US acid rain programme, 1990 | $228B a year, nearly all of it priced deaths | $5.6B a year | No figure | Prevention. Benefits exceed costs even without the deaths |
| GPS week rollover, 2019 | None in dollars | Unknown | Under $0.01B | Prevention. New York's network failed for 11 days because an available update was not installed |
| Swine flu, 1976 | 1 million US deaths | $0.8B, the vaccination programme | $0.4B, mostly harm from the vaccine | Wrong forecast. The virus never spread beyond one army base |
| H5N1 bird flu in people, 2005 | 5 million deaths or more; $1.3T | $1.2B | No human pandemic so far | Forecast not borne out so far |
| Michelangelo virus, 1992 | Up to 5 million computers | Unknown | $0.02B, about 10,000 computers | Wrong forecast |
| Peak oil, 2005 | $6.8T | A $4.3T programme was proposed and not carried out | No figure | Wrong forecast. New supply arrived |
| Election deepfakes, 2024 | 79% of AI researchers surveyed were worried | Unknown | No measurable effect found | Forecast larger than the effect |
| Solar superstorm, 2012 | $2T to $3T if it had hit; a later peer-reviewed study gives $10B to $69B a day | Small | None; it missed Earth | Luck |

`data/incidents.csv` has 36 such records: 12 `overestimated_threat`, 11 `mitigated_nonevent` and 13 `near_miss`.

## Prevention spending against losses

As published, not adjusted to 2025 dollars. The losses are variously remaining, expected or avoided, so the rows cannot be ranked against each other.

| Field | Prevention | Loss | Quality of the comparison |
|---|---|---|---|
| Cyber | $213B a year worldwide (2025) | $20.9B reported to the FBI, US only (2025) | Weak: the scopes differ |
| US vehicle safety equipment | $26B a year (2012) | $340B a year in remaining crashes (2019) | Good: effects are measured |
| Japan, nuclear safety refits | 6.15T yen since 2011 | 23.4T yen for Fukushima | Fair: leaves out the cost of idle reactors |
| Money laundering controls | $206B to $304B a year | $3B a year recovered | Weak: deterrence is not measured |
| Ozone, worldwide | $235B | $459B avoided, before health | Modelled |
| Smallpox eradication | $298M, once | $1.4B a year avoided | Strong, but a selected success |
| US homeland security | $1.1T over 2001 to 2011 | Would have to stop about two $100B attacks a year to break even | No count of attacks prevented exists |
| AI safety | $0.6B (2025, range $0.2B to $1.0B) | $0.9B of AI-related fraud reported to the FBI (2025) | Weak: the spending is not aimed at fraud |

`data/mitigation_programs.csv` has the sources. It lists 26 programmes.

## What this suggests for AI forecasts

These are our inferences from a small set of chosen cases.

1. The largest forecasts had the least method behind them. The $1T Y2K litigation and $2T solar storm figures have no published model.
2. Many forecasts assumed that nobody would respond.
3. A forecast can be right about direction and wrong about timing. Fears about GPT-2 came to little in 2019; AI-related fraud reached $0.9B in 2025.
4. A low recorded loss can mean that nobody could see it. The Heartbleed flaw left no trace in logs.
