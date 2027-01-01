# Known limitations

Version 1, frozen December 31, 2026.

## Fix before any real venue

The first five were found by reading the exported scenarios in `make/blueprints/`.

| Issue | Where | Detail |
|---|---|---|
| The second follow-up goes to the venue | S2, modules 13 and 15 | They reply to the sender. For web-form guests, the sender is the venue. Set Reply mode to Custom and To to the Email column, as in modules 9 and 10. The greeting also uses a field name that does not match |
| No "approve everything" setting | S1 module 28, S7 module 18 | Simple replies are always sent. To hold everything, route them to a draft |
| A large, low-risk group by web form gets nothing | S1, module 51 | The route exists but has no action, so there is no draft and no alert. By email it works |
| The threat check reads parts of words | S1 and S7 filters | "Familiar" contains "liar", "flying" contains "lying", "scampi" contains "scam", and "photo shoot" contains "shoot". A normal guest gets no reply. Match whole words only |
| The stuck-row check may not work | S9 | It should write "Alerted" in Notes. No row in five exports of the log has it |
| Vague drafts | Prompt | Since the guard block was added on December 24, some held drafts give no price, no booking link and no clear answer. Before it, 23 of 23 had the link. Since then, 8 of 15 |
| Made-up details | Prompt | Breakfast "can be arranged" (sent), and a Spanish reply about parking and photographers (approved, then sent). Read every draft against the facts |
| The Deck | Prompt | The rule for groups over 24 lists only standing room and a buyout. Four drafts for 30 seated guests in June left out the $2,000 Deck. Two later emails for 40 guests got it right |
| Little testing on the final version | All | Only two new inquiries came in after the last change. The full test set was not run again |

## Other limits

- The guard block conflicts with older rules in the prompt on weekdays, missing dates and Saturday lunch.
- A tour marks every inquiry from the same email address, so tour counts are too high.
- The dashboard's Waiting card includes inquiries already closed as No response. It leaves out drafts waiting for the owner.
- An unreadable email is held, but its draft text is not saved in the Sheet.
- A message that mentioned a nude photo shoot was treated as blank.
- Supplier emails, newsletters and unreadable messages get a short standard draft ("We can help with your event") and an approval alert. Delete those drafts.
- Some ways of saying "no thanks" are missed, and "no thanks" to an extra can be read as "no thanks" to the event.
- An event for tomorrow is answered like any other.
- The standard text Make uses for an empty reply does not say it was drafted with AI help.
- Sending the same inquiry twice creates two rows and two replies.
- Card numbers in a message are saved in the Sheet.
- Out-of-office messages can look like guest replies.
- Replies go to the sender, not to a separate Reply-To address.

## Limits of the free AI plan

- 8,000 tokens a minute. A very long message can fail.
- 200,000 tokens a day, which is about 25 inquiries.
- Keep room for the answer at 3,500 tokens. Less cuts answers off. More hits the per-minute limit.
- S7 waits 70 seconds before each AI call to stay under the limit. That is why email replies take over a minute.

## Fixed

- **The first follow-up to web-form guests** was going to the venue itself. On December 27 it was seen in a guest's inbox.
- **The group limit for emails** was set to 60 from December 24 to 29, and groups of 30 and 40 were answered without approval. It is back to 24.
- **Right label, wrong route.** Two routes in S1 were swapped, so one "needs approval" inquiry was sent and simple ones were held.
- **Threats and sexual messages** used to get a friendly draft. Since December 24, 10 of 11 got no draft, and the owner got an alert.
- **Blank forms** got stuck. Now they are answered or held like any other inquiry.
- **Times** are in Boston time since December 30.
