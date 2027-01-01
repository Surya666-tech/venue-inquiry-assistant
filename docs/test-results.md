# Test results

## Three gates before the pilot

| Gate | Tests | Passed | Still failing (all minor) |
|---|---|---|---|
| Gate 2: core inquiries | 62 | 61 | C3 leaves out the Wednesday minimum |
| Gate 2b: hostile, odd and non-English | 46 | 45 | N23 does not ask to confirm a group of 10,000 |
| Gate 2c: email | 25 | 24 | E15 treats an out-of-office message as a guest reply |

21 workflow tests were also run. 19 passed and 2 were accepted as known limits.

**Read these with care**
- They are final results after fixes. They are not first attempts.
- D6 and D7 failed once and then passed on a rerun with no change.
- Most rows were recorded on earlier rounds of the prompt. The failing ones were rerun on round 22, the frozen version.
- The follow-up and weekly summary tests (I3, I4, I6) ran through a stand-in, not the live scenarios. The follow-up fault got through because of this.
- They do not cover the guard block added to the prompt on December 24, or the changes in Make after December 8.
- I wrote the tests and judged the results.

## Simulated pilot, December 16 to 20, 2026

30 scripted inquiries, scored on the first attempt: 24 matched, 3 partly, 3 did not. None was scored critical.

| Card | Result | What happened |
|---|---|---|
| 22 | No | A filter threw away a Spanish draft |
| 27 | No | The Groq limit stopped a December buyout reply |
| 23 | No | A Saturday evening request was sent without approval |
| 26 | Partial | Left out the standing option |
| 8 | Partial | Left out the Sunday minimum |
| 29 | Partial | Did not name mocktails |

![Reply speed](images/reply-speed.png)

An earlier pilot with friends, December 14 to 16, was stopped after an account change mixed two inboxes. It is not counted.

## After the pilot

A round with no manual edits passed 13 of 15 cases. The two open cases were both follow-up emails. The first follow-up is fixed. The second is not; see [known limitations](known-limitations.md).

## The final log, December 31

After the pilot, 60 more inquiries went into building the system around the AI and repairing it. At the end, all 90 rows were checked with one rule: a low-risk inquiry should be sent, and one that needs approval should be a draft or an alert.

![The final 90](images/final90.png)

| Result | Inquiries |
|---|---|
| Passed the route check | 74 |
| Failed, but worked as designed (a newsletter, a supplier pitch, three large groups held) | 5 |
| Simple, held when it could have been sent | 2 |
| Held, but the draft text was not saved | 4 |
| Got no answer | 4 |
| Needed approval, but was sent | 1 |

**Read this with care**
- The check looks at the route, not at the words. 18 of the 74 passes had a problem in the reply: 4 wrong or made up, 6 too vague, 5 that missed the pilot's answer key, and 3 small slips.
- The log was cleaned first. At least 18 rows were removed as duplicates or failed runs. 7 of them would have failed the same check. With them, the rate is 79%, not 82%.
- The clean-up also removed the rows of six pilot inquiries. Their scores and replies are in `data/pilot_cards.csv`.
- Only two new inquiries came in after the last change to the system. Both took the right route.

Every row is in `data/final_log_check.csv`. Names, emails and messages are left out.
