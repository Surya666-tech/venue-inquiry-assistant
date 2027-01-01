# Make scenarios

Each file in `blueprints/` is one scenario, exported from Make on December 31, 2026 and cleaned. Emails, connections, file IDs, label IDs and the booking link were replaced with placeholders. The modules and filters are unchanged.

**They show the system as it was frozen, faults included.** Read [known limitations](../docs/known-limitations.md) before you use them.

| File | What it does | Runs |
|---|---|---|
| `S1-web-form.json` | Web form to reply | On each form |
| `S2-follow-ups.json` | Two follow-ups | Daily, 10 am |
| `S3a-tours-and-replies.json` | Tours booked or cancelled, and replies to the booking inbox | Every 15 minutes |
| `S3c-replies-venue-inbox.json` | Guest replies, "no thanks" and bounced emails | Every 15 minutes |
| `S4-weekly-summary.json` | Weekly summary | Mondays, 9 am |
| `S7-email.json` | Email to reply | Every 5 minutes |
| `S8-sent-drafts.json` | Notices when the owner sends a draft | Every 5 minutes |
| `S9-stuck-rows.json` | Looks for stuck rows | Every 15 minutes |
| `not-in-use/` | An older tour route (S3b) and two test runners (S5, S6) | Switched off |

Schedules are not part of an export, so set them yourself.

## Import

1. In Make, create a new scenario. Click the three dots, then **Import blueprint**, and choose a file.
2. Open each module and choose your own connection.
3. Replace every `CHOOSE_YOUR_OWN`, `CHOOSE_YOUR_LABEL` and `REMOVED_ID` with your own Sheet, document or label.
4. Replace the addresses:
   - `venue@example.com`: the inbox guests write to
   - `bookings@example.com`: the inbox that gets Cal.com emails
   - `website-form@example.com`: the sender of your website form notices
   - `newsletter@example.com`: a sender to ignore
5. In each Parse JSON step, build the data structure from `prompts/sample_output.json`. Make does not include it in an export.
6. Some modules are empty placeholders left from editing. Delete them.

These cleaned files have not been test-imported. If Make rejects one, tell me in an issue.

## Export and clean your own

Save the export **outside** this repository, then:

```
python scripts/clean_blueprint.py my-export.json make/blueprints/S1-web-form.json --replace "yourname@gmail.com=venue@example.com"
python scripts/check_before_publish.py
```
