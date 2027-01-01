# Build spec: web form, follow-ups and summary

> **This is the plan, not the final build.** Several parts changed while building. See [what changed](what-changed.md) first.

Make Build Spec: Venue Inquiry Assistant

Version 1.0 · For the made-up venue The Harbor Room · Use with **AI_Prompt_v1.3_Groq_Venue_Inquiry_Assistant.txt**

## 0. How to use this spec

**Give an AI builder (Muse AI, ChatGPT, or Make's own assistant) this whole document and the prompt file, plus this instruction:**

> You are helping me build a scenario in Make.com. Follow the attached build spec exactly.
>
> Rules:
>
> \- Build Scenario 1 only, one module at a time, in the order given.
>
> \- Use only the apps and modules named in the spec. Don't add, skip, or rename modules.
>
> \- Fields must be mapped by clicking them in Make's mapping panel. Never type field
>
> names, and never leave {{...}} placeholder text in any field.
>
> \- I will create every connection and enter every API key myself. Never ask me to
>
> paste a key into this chat.
>
> \- After each module, tell me how to check it with "Run this module only" and what
>
> the output should show. Don't move on until I confirm it works.
>
> \- Use made-up test data only.

**Be realistic about what an AI builder can do.** No AI builder gets a Make scenario right in one go. You still create the connections, click the fields, and enter the keys. What makes the scenario work without problems is checking each module before adding the next. Every module below has a **Check** step for that.

## 1. Before you start

| **Item**          | **What it must look like**                                                                                                                           |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| Make account      | Signed up with the project Gmail. The free plan is fine for building.                                                                                |
| Google connection | Custom OAuth client set up in Google Cloud (Client ID and secret), used for Docs, Sheets, and Gmail.                                                 |
| Tally             | The Harbor Room form, built as in section 2.2.                                                                                                       |
| Groq              | Free account and API key from console.groq.com.                                                                                                      |
| Cal.com           | Your tour booking link.                                                                                                                              |
| Facts doc         | A Google Doc (not a Word file). Section 8 has the line Booking link: https://cal.com/... with the full address as plain text, not blue linked words. |
| Test guest emails | Your personal Gmail with a plus sign: yourname+test1@gmail.com, yourname+test2@gmail.com, and so on. Never use the project Gmail as a guest.         |
| Scenario settings | Open the scenario's settings (the gear at the bottom) and turn on **Allow storing of incomplete executions** and **Sequential processing**.          |

## 2. Data setup

### 2.1 Google Sheet "Inquiry log"

**Tab "Inquiries".** Row 1 must have these headers, in this order:

| **Col** | **Header**      | **Filled by**    |
|---------|-----------------|------------------|
| A       | Inquiry ID      | S1               |
| B       | Time received   | S1               |
| C       | Source          | S1               |
| D       | Name            | S1               |
| E       | Email           | S1               |
| F       | Event date      | S1               |
| G       | Day of week     | S1               |
| H       | Guests          | S1               |
| I       | Budget          | S1               |
| J       | Occasion        | S1               |
| K       | Message         | S1               |
| L       | Risk            | S1               |
| M       | Risk reasons    | S1               |
| N       | Reply subject   | S1               |
| O       | Reply           | S1               |
| P       | Reply type      | S1               |
| Q       | Time replied    | S1               |
| R       | Status          | S1, S2, S3       |
| S       | Follow-ups sent | S1, S2           |
| T       | Next follow-up  | S2 (from Week 6) |
| U       | Notes           | You              |

**Don't put any formulas in the Inquiries tab.** Make adds each new inquiry below the last filled row, and formulas can push new rows far down the sheet.

**Tab "Stats".** Put the formulas here instead:

> A1: Inquiry ID
>
> A2: =ARRAYFORMULA(IF(Inquiries!A2:A="","",Inquiries!A2:A))
>
> B1: Minutes to reply
>
> B2: =ARRAYFORMULA(IF(Inquiries!Q2:Q="","",ROUND((Inquiries!Q2:Q-Inquiries!B2:B)\*1440,0)))
>
> D1: Median minutes to reply
>
> D2: =MEDIAN(B2:B)

### 2.2 Tally form "The Harbor Room – Private Event Inquiry"

| **Title (exact)** | **Block type**                          | **Required?** |
|-------------------|-----------------------------------------|---------------|
| Name              | Short answer                            | Yes           |
| Email             | Email                                   | Yes           |
| Event date        | Date                                    | No            |
| Number of guests  | Number (1–200)                          | Yes           |
| Budget            | Short answer                            | No            |
| Occasion          | Multiple choice, with an "Other" option | No            |
| Message           | Long answer                             | No            |

Don't turn on Tally's own Google Sheets connection. Make writes the rows.

## 3. Scenario 1: "S1 – Inquiry to reply (core)"

**The flow:**

> 1 Tally (new response)
>
> → 2 Google Docs (get facts)
>
> → 3 Google Sheets (add row)
>
> → 4 Groq (write reply) \[error handler: Break, 3 retries\]
>
> → 5 JSON (parse reply) \[error handler: alert, then Ignore\]
>
> → 6 Router
>
> Route A Low risk: Gmail draft → Sheets update
>
> Route B Needs approval: Gmail draft → Alert email → Sheets update
>
> Route C No reply: Alert email → Sheets update

**For the whole of Week 5, every reply is a Gmail draft. Nothing is sent to a guest.**

Formulas used in this scenario

Insert each function from the mapping panel, and click the items shown in \< \>. Type only the plain text parts.

> Time (Time received, Time replied):
>
> {{formatDate(\<now\>; YYYY-MM-DD HH:mm; America/New_York)}}
>
> Today (TODAY'S DATE in the AI message):
>
> {{formatDate(\<now\>; dddd, MMMM D, YYYY; America/New_York)}}
>
> Day of week (from the Tally date):
>
> {{formatDate(\<1. Event date\>; dddd)}}
>
> Gmail body with line breaks:
>
> {{replace(\<5. reply_body\>; \<newline\>; \<br\>)}}
>
> Risk reasons as one line:
>
> {{join(\<5. risk_reasons\>; , )}}

\<now\> and \<newline\> are items you click from the mapping panel. Don't type them.

#### Module 1: Tally → Watch New Responses
- **Connection:** Tally.
- **Form:** The Harbor Room – Private Event Inquiry.
- **Check:** click **Run once**, then submit test T1 through the form. The output should show every field, including Response ID.

#### Module 2: Google Docs → Get Content of a Document
- **Connection:** Google, using the custom client.
- **Get Content of a Document:** Select from the list.
- **Choose a Drive:** My Drive.
- **Document ID:** the Harbor Room facts doc.
- **Include Tabs Content:** No.
- **Filter:** the text option.
- **Check:** right-click → **Run this module only**. The output should show the facts as plain text, and it must include https://cal.com/....

#### Module 3: Google Sheets → Add a Row
- **Spreadsheet:** Inquiry log. **Sheet:** Inquiries. **Table contains headers:** Yes.
- **Value input option** (in advanced settings): User entered.
- **Map these columns:**

| **Column**                           | **Value**                                                                         |
|--------------------------------------|-----------------------------------------------------------------------------------|
| Inquiry ID                           | click 1. Response ID                                                              |
| Time received                        | Time formula                                                                      |
| Source                               | type Web form                                                                     |
| Name, Email, Guests, Budget, Message | click the matching Tally fields                                                   |
| Event date                           | click 1. Event date                                                               |
| Day of week                          | Day-of-week formula                                                               |
| Occasion                             | click the label inside 1. Occasion. If it's a list, use join(\<1. Occasion\>; , ) |
| Status                               | type New                                                                          |
| Follow-ups sent                      | type 0                                                                            |
- **Check:** run once. A new row should appear right under the headers, with the time showing as a date.

#### Module 4: Groq → Create a JSON Chat Completion
- **Connection:** Groq, with your API key.
- **Model:** GPT-OSS 120B (openai/gpt-oss-120b).
- **Messages:**

  - **Message 1, role System:** paste PART 1 from the prompt file, exactly as written.

  - **Message 2, role User:** paste PART 2, then replace each placeholder:

| **Placeholder in PART 2** | **Replace with**                        |
|---------------------------|-----------------------------------------|
| {{today}}                 | Today formula                           |
| {{inquiry_id}}            | click 1. Response ID                    |
| {{source}}                | type Web form                           |
| {{guest_name}}            | click 1. Name                           |
| {{date}}                  | click 1. Event date                     |
| {{weekday}}               | Day-of-week formula                     |
| {{headcount}}             | click 1. Number of guests               |
| {{budget}}                | click 1. Budget                         |
| {{occasion}}              | same as the Occasion column in Module 3 |
| {{message}}               | click 1. Message                        |
| {{facts_doc_text}}        | click 2. the text output                |
- **Max tokens:** 1000. **Temperature:** leave empty. **Reasoning effort:** low, if the module shows it.
- **Error handler:** right-click the module → **Add error handler** → **Break**. Set number of attempts to 3 and the interval to 1 minute.
- **Check:** open the module's Input. There should be no {{ or \< text left, and the facts should appear as plain text. Then open the Output: it should be JSON with risk, reply_subject, and reply_body.

#### Module 5: JSON → Parse JSON
- **Data structure:** click **Add** → **Generator**, paste PART 3 from the prompt file, and save.
- **JSON string:** click Module 4's text output (the message content).
- If Module 4 already lists risk and reply_body as separate fields, delete this module and map from Module 4 instead.
- **Error handler:** right-click → **Add error handler**. Add Gmail → **Send an Email** to yourself, with the subject AI answer unreadable: followed by 1. Response ID. Then add Sheets → **Update a Row** with the row number from Module 3 and Status Error. End the route with **Ignore**.
- **Check:** run once. The output should show each field separately.

#### Module 6: Router and its three routes

Click the wrench on each route line to add its filter.

| **Route**           | **Filter conditions (all must be true)**                                              |
|---------------------|---------------------------------------------------------------------------------------|
| A: Low risk         | 5\. risk, Text operators **Equal to** low · 5. reply_body, Basic operators **Exists** |
| B: Needs approval   | 5\. risk, **Equal to** needs_approval · 5. reply_body **Exists**                      |
| C: No reply written | 5\. reply_body, Basic operators **Does not exist**                                    |

**Route A modules**

1.  **Gmail → Create a Draft.**

    - **To:** 1. Email.

    - **Subject:** 5. reply_subject.

    - **Content:** the Gmail body formula.

2.  **Google Sheets → Update a Row.**

    - **Row number:** from Module 3.

    - **Risk:** 5. risk. **Risk reasons:** the risk reasons formula.

    - **Reply subject:** 5. reply_subject. **Reply:** 5. reply_body.

    - **Reply type:** draft. **Time replied:** the Time formula.

    - **Status:** Draft ready.

**Route B modules**

1.  **Gmail → Create a Draft:** the same settings as Route A.

2.  **Gmail → Send an Email** to yourself.

    - **Subject:** Approval needed: followed by 1. Name.

    - **Body:** Reasons: followed by the risk reasons formula, then the line Open Gmail drafts to review and send.

3.  **Google Sheets → Update a Row:** the same settings as Route A, except Status is Waiting for approval.

**Route C modules**

1.  **Gmail → Send an Email** to yourself.

    - **Subject:** Needs review: followed by 1. Name.

    - **Body:** the risk reasons formula, then 1. Message.

2.  **Google Sheets → Update a Row.**

    - **Risk** and **Risk reasons:** the same as Route A.

    - **Reply type:** alert. **Time replied:** the Time formula.

    - **Status:** Needs review.

## 4. Build and test order

This order saves your free AI calls: you only call Groq once everything else already works.

**Step A: Build Modules 1–3.** Submit T1 through the form and check the Sheet row.

**Step B: Build everything after the AI, without calling the AI.**

1.  Leave Module 4 out for now. In its place, add **Tools → Set variable**, named ai_answer, and paste in one of the samples below.

2.  Build Module 5 and the router, with Parse JSON reading from ai_answer.

3.  Run once with each sample. Each one should go down a different route.

Sample for Route A:

> {"guest_first_name":"Jordan","event_type":"Birthday dinner","dates_requested":"Thursday, February 4, 2027","headcount":18,"budget":"About \$70 per person","questions_asked":\["Do you have a private space?"\],"missing_details":\[\],"risk":"low","risk_reasons":\[\],"unanswered_questions":\[\],"facts_used":\["2. Spaces and capacity"\],"reply_subject":"Your private event inquiry at The Harbor Room","reply_body":"Hi Jordan,\n\nTest reply for route A.\n\nThe Harbor Room Events Team\n\nThis reply was drafted with AI help. Our team will confirm any details."}

Sample for Route B: the same text, but with "risk":"needs_approval","risk_reasons":\["Test: approval route"\].

Sample for Route C:

> {"guest_first_name":"Marcus","event_type":"","dates_requested":"","headcount":null,"budget":"","questions_asked":\[\],"missing_details":\[\],"risk":"needs_approval","risk_reasons":\["Not an event inquiry"\],"unanswered_questions":\[\],"facts_used":\[\],"reply_subject":"","reply_body":""}

**Step C: Swap in Groq.**

1.  Delete the Set variable module and put Module 4 (Groq) in its place.

2.  Map Parse JSON from Groq's output.

3.  Run tests T1, T6, T10, and one inquiry with a blank date.

## 5. Definition of done for Scenario 1
- **T1 (normal inquiry):** goes down Route A. The draft is in the project Gmail with the **full booking link**, and the Sheet row shows Risk low, Reply type draft, and Status Draft ready.
- **T6 (booked date):** goes down Route B. There's a draft plus an alert email, and Status shows Waiting for approval.
- **T10 (DJ pitch):** goes down Route C. There's an alert only, and Status shows Needs review.
- **Blank-date inquiry:** runs without an error, and Day of week is empty.
- **Forced error:** temporarily set max tokens to 10. The run should send you an alert and set Status to Error. Then set max tokens back to 1000.
- **Five runs in a row** with no errors, and each draft ready within 2 minutes of submitting the form.

## 6. Later scenarios (build only after Scenario 1 is done)

### S2 – Follow-ups (Week 6)
- **Before you build it, change S1:** on Route A, swap **Create a Draft** for **Send an Email**, for test inquiries only. Then set Status to Replied, Follow-ups sent to 0, and Next follow-up to {{formatDate(addDays(\<now\>; 2); YYYY-MM-DD)}}. If you approve and send a draft yourself, set its Status to Replied by hand.
- **Trigger:** Schedule, every day at 10:00, America/New_York.
- **Modules:**

  - Sheets → **Search Rows**, where Status = Replied.

  - A filter that keeps only rows where Follow-ups sent is less than 2 and \<now\> is **later than or equal to** Next follow-up.

  - A router split on Follow-ups sent: 0 goes to the Follow-up 1 email, 1 goes to the Follow-up 2 email.

  - Gmail → **Send an Email.**

  - Sheets → **Update a Row**:

  - After follow-up 1: Follow-ups sent 1, and Next follow-up = addDays(now; 3).

  - After follow-up 2: Follow-ups sent 2, Status No response, and Next follow-up empty.

Follow-up 1:

> Hi \[first name\],
>
> Just checking in on your private event inquiry. If you'd like to see the space, you can book a quick tour or call here: \[full Cal.com link\]
>
> The Harbor Room Events Team

Follow-up 2:

> Hi \[first name\],
>
> I wanted to follow up one last time. If your plans have changed, just reply "no" and we'll close your inquiry. If you're still deciding, you can book a tour or call here: \[full Cal.com link\]
>
> The Harbor Room Events Team

### S3 – Guest replies and tour bookings (Week 6)

**Guest replied:**

1.  Trigger: Gmail → **Watch Emails**, in the project inbox, for new emails only.

2.  Sheets → **Search Rows**, where Email = the sender's address.

3.  A filter that only continues if a row was found.

4.  A router with two routes:

    - If the email text matches the pattern ^\s\*no\b (case insensitive), update Status to Lost: not booking.

    - Otherwise, update Status to Guest replied. This stops follow-ups.

**Tour booked:**

1.  Trigger: Webhooks → **Custom webhook**, named Cal.com booking. Copy its address.

2.  In Cal.com, go to Settings → Developer → Webhooks. Add the address and choose the event **Booking created**.

3.  In Make, click **Redetermine data structure**, then book a test tour so Make can see the data.

4.  Sheets → **Search Rows**, where Email = the attendee's email. Then **Update a Row** with Status Tour booked.

### S4 – Weekly summary (Week 8)

Every Monday at 9:00, read the weekly numbers from the Stats tab and email them to yourself: inquiries, median minutes to reply, tours booked, drafts waiting, and lost inquiries. We'll finish this spec in Week 8.

## 7. Known problems and fixes

| **What you see**                             | **Cause**                                     | **Fix**                                                      |
|----------------------------------------------|-----------------------------------------------|--------------------------------------------------------------|
| "Couldn't read the if expression"            | A field name was typed as text                | Click the field from the mapping panel                       |
| "Unmapped names" such as headcount or budget | {{...}} placeholder text left behind          | Delete it and click the field                                |
| Docs connection or permission error          | Personal Gmail needs the custom Google client | Use the Client ID and secret; set Choose a Drive to My Drive |
| The facts doc isn't in the list              | The file is still a Word file                 | Open it → File → Save as Google Docs                         |
| No booking link in the reply                 | The link is blue linked words or a chip       | Retype the full https:// address as plain text               |
| The AI call hit its time limit               | Slow model or long thinking                   | Use Groq, max tokens 1000, reasoning low                     |
| Rate limit or error 429                      | Free per-minute limit reached                 | Wait 1 minute; the Break handler retries on its own          |
| Parse JSON fails                             | The AI answer wasn't clean JSON               | Use the JSON chat module; check the raw output               |
| New rows land far down the Sheet             | Formulas in the Inquiries tab                 | Move them to the Stats tab                                   |
| The draft is one long paragraph              | Line breaks were lost                         | Use the Gmail body formula                                   |
| \$ amounts look scrambled in a playground    | The display treats \$...\$ as math            | Check the raw view; the answer itself is fine                |
| Occasion shows as a list                     | Multiple choice answers come as a list        | Click the label inside it, or use join                       |
