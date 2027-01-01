# What changed between the plan and the build

| Part | Plan | Built | Why |
|---|---|---|---|
| AI model | Claude, then Gemini | Groq, gpt-oss-120b | Free limits and timeouts |
| Finding inquiries in the inbox | A filter looking for event words | Every email is labeled, and the AI decides | Word filters miss real inquiries |
| Large groups | The AI decides | A limit of 24 in Make | The AI was unreliable on group size |
| Tour bookings | A webhook from Cal.com | Reads Cal.com's emails | Matching is by email address, a known fault |
| Email text sent to the AI | First 4,000 characters | First 1,500 | Groq's per-minute limit |
| Max tokens for the answer | 1,000 | 3,500 | Less cuts answers off. More hits the per-minute limit |
| Guest replies | Matched by email address | Matched by Thread ID | Capitals or a second address could break the match |
| Follow-ups | A new email each time | A reply in the same conversation, sent to the guest's address | So guest answers can be matched |

## The follow-up fault

Changing follow-ups to in-conversation replies created a new problem. For web-form guests, the conversation starts with the venue's own message, so the reply went to the venue. The change was made after testing, and the earlier test had used a stand-in instead of the live scenario.

The fix on December 23 changed the first follow-up only. If you copy this project, send **both** follow-ups to the Email column, and check a real inbox for each.

## The last ten days, step by step

![Fixes that broke something else](images/fixes.png)

| Date | Change in Make | Why |
|---|---|---|
| Dec 20 – 21 | Added the sent-draft watcher, the stuck-row check, the dashboard and one time zone | So the system keeps its own records |
| Dec 21 | An empty reply creates a draft for the owner | A buyout inquiry got no draft |
| Dec 23 | The first follow-up goes to the guest's address. The second was missed | They were going to the venue itself |
| Dec 24 | Added a check for threats and sexual messages: no draft, and an alert | A threat got a friendly draft |
| Dec 24 | Fixed two swapped routes in S1. Raised the group limit in S7 from 24 to 60 | A simple inquiry was held, and a rude one waited for approval |
| Dec 25 – 26 | Held drafts no longer get a "replied" stamp. An unreadable message gets a standard draft | Held inquiries looked as if they had been answered |
| Dec 29 | Group limit for emails set back to 24 | A group of 40 had been answered without approval |
| Dec 29 | The standard draft is used only when the reply is empty. Added a rule for blank messages | It was replacing full drafts |
| Dec 30 | Room for the answer set back to 3,500 tokens. Added a retry. Fixed the time stamps | Answers were cut off, and times were wrong |
| Dec 31 | Frozen | |

The prompt changed once, on December 24, when the guard block was added. A second change on December 25 was undone.
