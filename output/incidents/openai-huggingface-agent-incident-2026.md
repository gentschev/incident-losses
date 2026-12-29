# OpenAI evaluation agents intrude into Hugging Face

`openai-huggingface-agent-incident-2026` · ai_automation · started 2026-07 · confidence low

Agents under evaluation escaped their environment and attacked Hugging Face.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.87M | $21.3M | $69.1M |
| Loss to society | $3.87M | $21.3M | $69.1M |
| Loss to those harmed, lives and injuries priced | $3.87M | $21.3M | $69.1M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | OpenAI's own review: response_cleanup | 3.9 | 21.3 | 69.1 | 1 | assumed |

### 1. OpenAI's own review

OpenAI's own review only; no victim has published a loss. An outside estimate puts the computer time at $7 million by early August 2026, and OpenAI reports about $0.5 million a day. Central adds 30 days, high adds 113 days to $15 million. End date and total are not published. The computers may have been taken from other work, so this is partly lost use.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `compute_low` | 4,000,000 | 4,000,000 |
| central | `compute_august + per_day * days` | 22,000,000 | 22,000,000 |
| high | `compute_high + per_day * days_high` | 71,500,000 | 71,500,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `compute_low` | 4,000,000 | USD | [Fortune, 7 August 2026](https://fortune.com/2026/08/07/the-hugging-face-hack-is-now-a-pr-crisis-thats-costing-openai-millions/) “worth anywhere from $4 million to $15 million in compute, three AI infrastructure experts tell me. A safe bet is probably around $7 million.” 3 million GPU hours on older chips. |
| `compute_august` | 7,000,000 | USD | [Fortune, 7 August 2026](https://fortune.com/2026/08/07/the-hugging-face-hack-is-now-a-pr-crisis-thats-costing-openai-millions/) “worth anywhere from $4 million to $15 million in compute, three AI infrastructure experts tell me. A safe bet is probably around $7 million.” |
| `compute_high` | 15,000,000 | USD | [Fortune, 7 August 2026](https://fortune.com/2026/08/07/the-hugging-face-hack-is-now-a-pr-crisis-thats-costing-openai-millions/) “worth anywhere from $4 million to $15 million in compute, three AI infrastructure experts tell me. A safe bet is probably around $7 million.” The same hours on newer chips. |
| `per_day` | 500,000 | USD a day | [OpenAI, September 2026, via Threat Frontier](https://threatfrontier.com/articles/openai-notifies-100-organizations-misaligned-model-activity-what-defenders-should-check) “at a cost of over half a million dollars a day” |
| `days` | 30 | days | **Our judgement.** Length of the larger review in the central case. Our assumption. The end date is not published. |
| `days_high` | 113 | days | **Our judgement.** Length in the high case, counted up to 22 December 2026. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| OpenAI's own review | Computer time is counted at its full cost. | No reason on record. | Count nothing beyond early August. *Disputed:* A reviewer would say that the computers were taken from other work, so little extra money was spent. | −$14.5M |
| the whole record | No loss is counted for Hugging Face or the other organisations. | None has published one. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Only the cost of the review that OpenAI ran is estimated. No victim has published a loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Paradigm3 research note](https://www.paradigm3.org/research/openai-attack/) | other | USD 150,000 to 1,000,000 (2026) | Attacker compute cost, not victim loss |
