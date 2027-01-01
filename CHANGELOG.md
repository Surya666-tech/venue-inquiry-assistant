# Changelog

## December 31, 2026: version 1 frozen
- No more changes to the prompt or the scenarios.
- Final log checked: 74 of 90 took the right route.
- Scenarios exported and added to this repository. Reading them turned up five faults, listed in known limitations.

## December 25 to 30
- Held inquiries no longer look as if they were answered.
- Unreadable and blank messages get a route.
- Time stamps are in Boston time.
- The first follow-up to a web-form guest was seen in a guest's inbox on December 27.
- Group limit for emails set back to 24.
- Room for the AI's answer settled at 3,500 tokens.

## December 24, 2026
- Threats and sexual messages get no draft and an alert.
- Added a guard block to the top of the prompt: facts only, Saturday buyouts, and when to send.
- Fixed two swapped routes for web forms.
- Raised the group limit for emails from 24 to 60.

## Version 1.0, December 23, 2026
- The first follow-up goes to the guest's address. The second was missed.
- Added the sent-draft watcher, stuck-row check and dashboard.
- Empty replies are caught and sent to review.

## Simulated pilot, December 16 to 20
- Fixed a filter that threw away non-English drafts.
- Added a retry for the Groq limit.
- One guest-facing email address, fixed for the whole run.

## Email, early December
- Added inquiries by email, website form and platform notice.
- The instructions moved to one shared document.
- Forwarded emails no longer get a reply.

## Core build, November
- Web form to reply, with three routes.
- Groups over 24 always wait for approval.
- Moved from Gemini to Groq.
