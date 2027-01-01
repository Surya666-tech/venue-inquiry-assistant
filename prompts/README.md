# Prompts

| File | What it is |
|---|---|
| `system_prompt_current.md` | The live instructions: round 22, the version used in the pilot, plus a guard block added December 24, 2026. Frozen December 31. The guard did not go through the full test set |
| `system_prompt_v1.5.md` | Late November 2026, when email was added |
| `system_prompt_v1.md` | The first version, November 3, 2026 |
| `user_message_template.md` | What Make sends with each inquiry |
| `response_schema.json` | The JSON the model must return |
| `sample_output.json` | A good answer. Paste it into Make's Parse JSON step to create the data structure |

**Model settings:** `openai/gpt-oss-120b` on Groq, 3,500 max tokens, JSON output. Temperature 0.2 for the web form, default for email.

**One copy only.** In the live system the instructions sit in one Google Doc that every scenario reads. Pasted copies drift apart.

**Any change means a full retest.** Fixing one answer has broken others.

## What changed after version 1

- Fixed the rules for groups that need a full buyout
- Added rules for gibberish, insults, fake names, impossible dates and card numbers
- Added rules for email: signatures, forwarded mail, platform notices and attachments
- Stopped the model from working out weekdays by itself
- Trimmed when it hit Groq's free limit of 8,000 tokens a minute

**It kept growing.** Version 1 was roughly 5,000 characters, version 1.5 about 10,300, round 22 about 24,500, and the final version about 26,500.
