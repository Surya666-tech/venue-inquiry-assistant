# Design

![How it works](images/how-it-works.png)

## Choices that matter

**The AI writes, Make decides.** The same question can get a different answer twice. Rules that protect the owner, such as the group limit, sit in Make. Use the same number on every route.

**One source of facts.** The model may only use the venue facts document. The owner edits a document, not the automation.

**No reply is a valid answer.** For pitches, newsletters and nonsense, the AI returns an empty reply. In the final version, Make turns that into a short standard draft and asks the owner.

**Match by conversation, not by address.** Guest replies are matched by Gmail Thread ID, so a returning guest with a new event gets a new row. Tours still match by email address, which is a known fault.

**The model does not work out weekdays from form dates.** Make does, because a wrong weekday means a wrong price. For emails there is no date field, so the AI fills in the weekday for the log.

## Status values

New, Replied, Waiting for approval, Guest replied, Tour booked, Tour cancelled, Lost: not booking, No response, Not an inquiry, Needs review, Bad email, Error
