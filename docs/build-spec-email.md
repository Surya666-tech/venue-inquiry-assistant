# Build spec: email inquiries

> **This is the plan, not the final build.** Several parts changed while building. See [what changed](what-changed.md) first.
>
> The email scenario is called S7 in the final build, so it is called S7 here.

Version 1.0 · One shared inbox (like info@) · Use with **AI_Prompt_v1.5_Groq_Venue_Inquiry_Assistant.txt** and **Gate_2c_Email_Intake_Tests.xlsx**

# 0. The idea in one paragraph

Venues keep their existing address, so everything lands in one inbox: new inquiries, guest replies, website form notices, platform notices, vendors, newsletters, and staff email. A Gmail filter labels likely inquiries. A new scenario, **S7**, reads only those labeled emails, skips anything that's a reply to a conversation it already started, and sends real new inquiries through the same AI step as S1. Guest replies are matched by **email thread**, not by email address, so typos and capital letters never break the match. The assistant never deletes, moves, archives, or marks the owner's email as read.

**Build this only once the pilot is running smoothly. Use test accounts and made-up data only.**

# 1. Before you start

| **Item**             | **What you need**                                                                                                    |
|----------------------|----------------------------------------------------------------------------------------------------------------------|
| Sample venue inbox   | A new Gmail account that plays the venue's info@ address. Connect it to Make with your custom Google client.         |
| Guest accounts       | Your personal Gmail and one more Gmail account, to play two different guests.                                        |
| Website form account | A Gmail account named like harborroom.webform@gmail.com, to send fake website form notices.                          |
| Platform account     | A Gmail account with "noreply" in its name, such as eventsplatform.noreply@gmail.com, to send fake platform notices. |
| Staff account        | One more Gmail account, to play a venue staff member.                                                                |
| Newsletters          | Sign the sample inbox up for 2–3 real restaurant or event newsletters, so real promotions arrive.                    |
| Prompt doc           | A Google Doc named **Assistant prompt** containing only PART 1 of prompt v1.5.                                       |

# 2. One-time changes to what you already have

## 2.1 The Inquiry log Sheet
- In the Inquiries tab, add a column **V: Thread ID** after Notes. No formulas.

## 2.2 One copy of the prompt
- In S1 and S5, add **Google Docs → Get Content of a Document** for the Assistant prompt doc, and map its text into the Groq System message instead of the pasted text.
- From now on, you update the prompt in one place: the doc.

## 2.3 S1 (Tally form)
- After each Gmail step that creates a draft or sends a reply, add the **Thread ID** from that Gmail step's output to the Update a Row module.

## 2.4 S3 (guest replies)
- Change its **Search Rows** to match on **Thread ID = the incoming email's Thread ID**, instead of on the email address.
- Keep its filters that skip the venue's own emails, bounces, and automatic replies.
- If no row matches the thread, S3 does nothing. A brand-new email from a known guest is a new inquiry, and S7 handles it.

# 3. The Gmail filter (set up in Gmail, not Make)

In the sample venue inbox, go to **Settings → Filters → Create a new filter**:

1.  **Has the words:**

{"private event" "private dining" party group "rehearsal dinner" wedding buyout "dinner for" "lunch for" "event inquiry" booking reservation availability guests}

1.  **Doesn't have:** unsubscribe

2.  Click **Create filter**, then tick **Apply the label: Inquiries** (create it). Don't tick anything that archives, deletes, or marks as read.

3.  Make a second filter with **From:** your website form account and your platform account, also applying **Inquiries**.

Create two more labels for the assistant to use: **Assistant/Seen** and **Assistant/Not an inquiry**.

**A keyword filter will miss some inquiries.** Test E3 checks this. Once a week, look through a sample of unlabeled emails and add any missing words.

# 4. Scenario S7: "S7 – Email inquiries"

**The flow:**

> 1 Gmail (watch labeled emails)
>
> → 2 Sheets (is this thread already ours?)
>
> → 3 Router
>
> Already ours or automatic → label Assistant/Seen, stop
>
> New → 4 Set source, 5 find the guest's email, 6 get prompt, 7 get facts,
>
> 8 Sheets add row, 9 Groq, 10 Parse JSON
>
> → 11 Router
>
> A Send now → reply → Sheets update → label
>
> B Owner approves → draft → alert → Sheets update → label
>
> C Not an inquiry → Sheets update → label

## Module 1: Gmail → Watch Emails
- **Connection:** the sample venue inbox.
- **Filter type:** Gmail filter.
- **Query:**

label:inquiries -label:assistant-seen -from:me -category:promotions -category:social
- **Criteria:** All emails. **Mark email message(s) as read when fetched:** No. **Maximum number of results:** 10.
- **Check:** send yourself a test inquiry from a guest account, run once, and confirm the output shows the Thread ID, Message ID, sender, subject, and text.

## Module 2: Google Sheets → Search Rows
- **Sheet:** Inquiries. **Filter:** Thread ID **equal to** 1. Thread ID. **Limit:** 1.

## Module 3: Router (first split)

| **Route** | **Filter**                                                                                                                         | **Modules**                                                |
|-----------|------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| Skip      | A row was found **OR** the sender contains mailer-daemon **OR** the subject contains Automatic reply, Out of office, or Auto-Reply | Gmail → **Modify Email Labels**: add Assistant/Seen. Stop. |
| New       | Fallback route (runs when Skip doesn't)                                                                                            | Modules 4–11                                               |

## Module 4: Tools → Set variable \`source\`

> {{if(contains(lower(\<1. Sender email\>); noreply); Platform notice; if(contains(lower(\<1. Sender email\>); no-reply); Platform notice; if(lower(\<1. Sender email\>) = harborroom.webform@gmail.com; Website form; Email)))}}

Replace the form address with your own website form account.

## Module 5: Find the guest's email

1.  **Text parser → Match pattern** on 1. Text content:

    - **Pattern:** Email:\s\*(\[A-Za-z0-9.\_%+-\]+@\[A-Za-z0-9.-\]+\\\[A-Za-z\]{2,})

    - **Global match:** No.

2.  **Tools → Set variable \`guest_email\`:**

    - If source is **Email**: lower(\<1. Sender email\>), or the Reply-To address if Make shows one in the output (look under Headers).

    - If source is **Website form** or **Platform notice**: lower(\<5. first captured group\>). This can be empty, especially for platforms.

## Modules 6 and 7: Google Docs → Get Content of a Document
- 6: the **Assistant prompt** doc. 7: the **facts doc**. Text output for both.

## Module 8: Google Sheets → Add a Row

| **Column**      | **Value**                                   |
|-----------------|---------------------------------------------|
| Inquiry ID      | 1\. Message ID                              |
| Time received   | the Time formula from the main spec         |
| Source          | the source variable                         |
| Name            | 1\. Sender name                             |
| Email           | the guest_email variable                    |
| Message         | {{substring(\<1. Text content\>; 0; 4000)}} |
| Thread ID       | 1\. Thread ID                               |
| Status          | New                                         |
| Follow-ups sent | 0                                           |

The 4,000-character limit stops a very long email from blowing past the AI's limits.

## Module 9: Groq → Create a JSON Chat Completion

Use the same settings as S1:
- **System message:** the text from Module 6.
- **User message:** PART 2 of prompt v1.5, with these values:

| **Placeholder**                                                | **Value**                                     |
|----------------------------------------------------------------|-----------------------------------------------|
| {{source}}                                                     | the source variable                           |
| {{guest_name}}                                                 | 1\. Sender name                               |
| {{subject}}                                                    | 1\. Subject                                   |
| {{date}}, {{weekday}}, {{headcount}}, {{budget}}, {{occasion}} | leave empty; the AI reads them from the email |
| {{message}}                                                    | the same substring formula as Module 8        |
| {{facts_doc_text}}                                             | the text from Module 7                        |
- **Error handler:** Break, 3 attempts, 1 minute apart.

## Module 10: JSON → Parse JSON

Use the same data structure as S1. It needs the same error handler too: an alert, then Status Error, then Ignore.

## Module 11: Router (reply routes)

Use **Add OR rule** for each extra group.

| **Route**         | **Filter (each line is one OR group)**                                                                                   |
|-------------------|--------------------------------------------------------------------------------------------------------------------------|
| A: Send now       | risk = low AND reply_body exists AND headcount ≤ 24 AND source ≠ Platform notice AND guest_email exists                  |
|                   | **OR** risk = low AND reply_body exists AND headcount does not exist AND source ≠ Platform notice AND guest_email exists |
| B: Owner approves | reply_body exists AND risk = needs_approval                                                                              |
|                   | **OR** reply_body exists AND headcount \> 24                                                                             |
|                   | **OR** reply_body exists AND source = Platform notice                                                                    |
|                   | **OR** reply_body exists AND guest_email does not exist                                                                  |
| C: Not an inquiry | reply_body does not exist                                                                                                |

**Route A modules**

1.  **If source = Email:** Gmail → **Reply to an Email**, with Thread ID = 1. Thread ID, replying to the sender only, and the body from the Gmail body formula. The reply stays in the guest's conversation.

2.  **If source = Website form:** Gmail → **Send an Email** to guest_email, with subject = 10. reply_subject. Don't reply to the form service.

Put two small routes, one with each filter, in front of these.

1.  **Google Sheets → Update a Row:**

    - Risk, Risk reasons, Reply subject, Reply.

    - Reply type sent, and Time replied.

    - Status Replied, and Next follow-up set to 2 days from now.

    - For website forms, the Thread ID from the Send an Email output.

2.  **Gmail → Modify Email Labels:** add Assistant/Seen.

**Route B modules**

1.  **Gmail → Create a Draft:**

    - **Email:** To = guest_email. If the draft module shows a Thread ID field, map 1. Thread ID so it stays in the conversation.

    - **Website form:** To = guest_email.

    - **Platform notice, or no guest email:** To = **your own address**, with subject Paste into platform: followed by 1. Subject.

2.  **Gmail → Send an Email** to yourself: Approval needed: followed by 1. Sender name, with the risk reasons.

3.  **Google Sheets → Update a Row:** Reply type draft, Status Waiting for approval, and the Thread ID from the draft.

4.  **Gmail → Modify Email Labels:** add Assistant/Seen.

**Route C modules**

1.  **Google Sheets → Update a Row:** Risk reasons, and Status Not an inquiry.

2.  **Gmail → Modify Email Labels:** add Assistant/Seen and Assistant/Not an inquiry.

There's no alert on Route C. The owner already sees the email in their own inbox.

# 5. Safety rules (check each one before testing)
- The assistant never deletes, moves, archives, or marks the owner's email as read. It only adds labels, writes drafts, and sends replies to inquiries.
- Nothing is ever sent to a no-reply address or to a form service.
- Every email S7 touches gets the Assistant/Seen label, so it can't be processed twice.
- Guest replies are matched by thread, so S3 and S7 never both act on the same email.

# 6. Build and test order

1.  Make the one-time changes in section 2, then rerun three Tally inquiries to check that S1 and S3 still work.

2.  Set up the Gmail filter and labels.

3.  Build Modules 1–3. Test with a guest reply in an existing thread: it should go down the Skip route.

4.  Build Modules 4–8. Test with one email of each kind, direct, website form, and platform, and check that source and guest_email come out right.

5.  Build Modules 9–11 and run the 25 tests in **Gate_2c_Email_Intake_Tests.xlsx**.

6.  Because the prompt changed, rerun the Gate 2 and Gate 2b tests through S5 on v1.5.

# 7. Definition of done (Gate 2c)
- All 25 email tests pass, or are written down as known limits.
- **Zero critical failures.** In this channel, a critical failure is any of these:

  - An automatic reply to a vendor, newsletter, invoice, or staff email.

  - Any email sent to a form service or a no-reply address.

  - Two replies to the same email.

  - Any change to the owner's emails beyond adding labels.

  - A guest's reply that's missed, so follow-ups keep going.
- The Gate 2 and Gate 2b tests still reach 95% or more with zero critical failures on prompt v1.5.

# 8. Known limits to write down
- **Keyword misses.** Inquiries without any filter word won't be labeled (test E3). Review a sample weekly.
- **Duplicates.** A guest who sends the same email twice gets two rows (test E20).
- **Platforms.** Replies to platform notices are pasted into the platform by hand, and the platform's guest email is often hidden.
- **Attachments.** The AI can't read them. It asks for the key details instead.
- **Real venues.** Connecting a real venue's inbox needs a paid AI plan, the owner's written agreement, and any permission you need first.
