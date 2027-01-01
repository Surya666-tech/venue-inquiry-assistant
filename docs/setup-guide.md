# Setup guide

Use made-up data only until every item in [known limitations](known-limitations.md) that matters to you is fixed.

## 1. Documents
- Save `facts/harbor_room_facts.md` as a Google Doc and change it to your venue.
- Type the booking link as plain text. If Google turns it into a smart link, the address can disappear when Make reads the document.
- Save the live prompt as a second Google Doc.

## 2. Google Sheet
Create a sheet named **Inquiries** with these columns, in this order:

Inquiry ID, Time received, Source, Name, Email, Event date, Day of week, Guests, Budget, Occasion, Message, Risk, Risk reasons, Reply subject, Reply, Reply type, Time replied, Status, Follow-ups sent, Next follow-up, Notes, Guest replied at, Tour booked at, Thread ID

Keep formulas in a separate tab. Formulas in this one can push new rows to the wrong place.

## 3. Form
In Tally: Name, Email, Event Date and Number of Guests (all required), then Budget, Occasion and Message.

## 4. Gmail
- Pick one guest-facing address before you test, and do not change it.
- Create the labels **Inquiries** and **Assistant/Seen**, and filters that apply them.
- Block automatic mail from Google and Cal.com from becoming inquiries.

## 5. Groq
Create a key and store it only inside the Make connection. Never put it in a document or in this repository.

## 6. Make
Import the scenarios from `make/blueprints/` and reconnect them. Then:
- Set every time zone to your own.
- Turn on **Sequential processing** for S1, so two inquiries do not hit the Groq limit together.
- Keep the group limit on Route A in **both** S1 and S7, and match its number to your private room.
- Set max tokens to 3,500 in both AI steps. S1 uses temperature 0.2; S7 uses the default.
- In S2, send **both** follow-ups to the Email column. The second one still replies to the sender in this export.
- Fix the other items marked with a module number in [known limitations](known-limitations.md).

## 7. Test in this order
1. Send every reply to a draft. Submit five inquiries.
2. Check the Sheet, the guest's inbox and the owner's inbox. Do not trust the Sheet alone.
3. Run the tests in `tests/`.
4. Turn on automatic sending for low-risk replies.

## 8. When you change something
Change a copy first. Then run the same full set of tests on the live version. Use a new inquiry each time: running an old one again in Make uses the old version of the scenario.
