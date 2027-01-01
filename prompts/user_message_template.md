# User message template

Replace each `{{...}}` with the matching field in Make. The guest's email address is left out on purpose.

```text
TODAY'S DATE: {{today}}
INQUIRY ID: {{inquiry_id}}
SOURCE: {{source}}

GUEST INQUIRY
----------
Name: {{guest_name}}
Subject: {{subject}}
Requested date: {{date}}
Day of week (worked out by the workflow): {{weekday}}
Number of guests: {{headcount}}
Budget: {{budget}}
Occasion: {{occasion}}
Message:
{{message}}
----------

VENUE FACTS
----------
{{facts_doc_text}}
----------

Return the JSON now.
```

`source` is one of: Web form, Email, Website form, Platform notice.

For email, only the first 1,500 characters of the message are sent. Text the guest typed into the email, including a signature, is part of the message.
