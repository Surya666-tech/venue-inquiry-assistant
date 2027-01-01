# Venue Inquiry Assistant

A no-code assistant that answers private-event inquiries for a restaurant. It replies using only the venue's own facts, sends the safe replies, and holds the risky ones for the owner.

**Status:** version 1, frozen December 31, 2026. Tested with made-up guests and a made-up venue. No real venue has used it. See [known limitations](docs/known-limitations.md) before copying it. The full story is in the [project report](docs/project-report.pdf).

![How it works](docs/images/how-it-works.png)

## Why it exists

In October 2026 I asked 41 Boston venues if they could host a private dinner for about 20 people. 23 never sent a personal reply within seven days, and only 1 of 18 replies offered a next step.

![What happened to 41 inquiries](docs/images/venue-test.png)

## How it works

1. An inquiry arrives by web form (Tally) or email (Gmail).
2. Make logs it in Google Sheets, then sends the inquiry, the [venue facts](facts/harbor_room_facts.md) and the [instructions](prompts/) to `openai/gpt-oss-120b` on Groq.
3. The model returns [structured JSON](prompts/response_schema.json): a reply, a risk label and the reasons.
4. Make picks one of three routes.

| Route | When | What happens |
|---|---|---|
| Send | Low risk, 24 guests or fewer | The reply is sent |
| Hold | Exceptions, large groups, allergies, other languages, unreadable messages, supplier emails | A draft waits for the owner, with an alert |
| Block | Threats, abuse, sexual messages | No draft. The owner gets an alert |

**The main design choice:** the AI writes, but fixed rules in Make decide. A group over 24 is never answered without a person, whatever the AI says.

## Results

| Check | Result |
|---|---|
| Gate tests, on an earlier version | 61 of 62, 45 of 46 and 24 of 25 |
| Simulated pilot, first attempts | 24 matched the answer key, 3 partly, 3 did not |
| Middle time to a reply or draft | 0.1 minutes by form, 1.4 by email |
| Final log, route check | 74 of 90 |
| Final log, inquiries that needed a person and waited for one | 51 of 52 |

![Pilot results](docs/images/pilot-30-cards.png)

**Where it is weak:** the venue's own rules, not rude or odd messages.

![Results by type](docs/images/by-type.png)

### The final 90

![The final 90 inquiries](docs/images/final90.png)

The route check asks one thing: was a low-risk inquiry sent, and was a risky one held? It does not read the reply. When I read them, 18 of the 74 passes had a problem in the wording. Every row and reason is in [the data](data/final_log_check.csv).

**Conclusion:** worth using with the owner approving every reply at first. That setting is not built yet: version 1 sends simple replies by itself. No venue owner has used it.

![Dashboard](docs/images/dashboard.png)

_The dashboard covers all 90 rows in the final log. "Tour booked" and "Tour cancelled" mark every inquiry from the same address, and "Waiting" includes 18 closed inquiries._

The gate scores are final results after fixes and retests. The full test set was not run again on the frozen version. The pilot was 30 scripted inquiries that I sent and scored myself. It shows that the system runs, not that guests like it. Details are in [test results](docs/test-results.md).

Rebuild the numbers from the data (Python 3, nothing to install):

```
python scripts/metrics.py
```

## What is in here

| Folder | Contents |
|---|---|
| `prompts/` | Instructions for the model, message template, output format |
| `facts/` | The made-up venue's facts, the only source for replies |
| `make/` | The eleven Make scenarios, cleaned and ready to import |
| `tests/` | 133 prompt and email tests, plus 21 workflow tests |
| `data/` | The 30 pilot cards, two reruns and the actual replies; the route check of the final 90; the anonymous 41-venue test |
| `docs/` | Design, build specs, what changed, setup, results, limitations, privacy, owner guide |
| `scripts/` | Metrics, plus two safety checks to run before publishing |

## Set up your own

Import the scenarios from [`make/blueprints/`](make/README.md) and follow the [setup guide](docs/setup-guide.md). The build specs give the module-by-module detail; read [what changed](docs/what-changed.md) first. You need accounts with Make, Groq, Tally, Cal.com and Google. No coding.

## Built with

Make, Groq, Tally, Google Workspace, Cal.com and Looker Studio. AI tools helped build and repair the scenarios, and write the documents, the instructions and these scripts.
