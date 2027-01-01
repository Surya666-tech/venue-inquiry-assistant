"""Remove private details from an exported Make blueprint.

Usage:
  python scripts/clean_blueprint.py original.json make/blueprints/clean.json
  python scripts/clean_blueprint.py original.json clean.json --replace "my.inbox@gmail.com=venue@example.com"

--replace can be used more than once. Use it for names, and to give each of your
addresses its own placeholder. Always read the cleaned file before you publish it.
"""
import json
import re
import sys

# Public service addresses that the filters need. They are kept.
KEEP = {"no-reply@accounts.google.com", "forwarding-noreply@google.com"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\\*\.[\w-]+)+")
PATTERNS = [
    (r"gsk_[A-Za-z0-9]{10,}", "REMOVED_KEY"),
    (r"AIza[\w-]{30,}", "REMOVED_KEY"),
    (r"(?i)bearer\s+[\w.\-]{8,}", "Bearer REMOVED_KEY"),
    (r"https://hook\.[\w.]*make\.com/\w+", "https://hook.make.com/REMOVED"),
    (r"https?://(?:www\.)?cal\.com/[\w/.-]*[\w/-]", "https://cal.com/your-link"),
    (r"(?<![\w-])[\w-]{40,}(?![\w-])", "REMOVED_ID"),
    (r"Label_\d{6,}", "CHOOSE_YOUR_LABEL"),
]
SECRET_KEYS = re.compile(r"(?i)^(api_?key|token|password|secret|teamId|organizationId|accountId)$")
NUMBER_KEYS = {"__IMTCONN__", "__IMTHOOK__", "hook"}
FILE_KEYS = {"spreadsheetId", "documentId", "document", "fileId", "formId", "folderId"}


def clean_email(match):
    found = match.group()
    plain = found.replace("\\", "")
    return found if plain in KEEP or plain.endswith("@example.com") else "you@example.com"


def clean(value, key="", swaps=()):
    if isinstance(value, dict):
        out = {k: clean(v, k, swaps) for k, v in value.items()}
        if key in NUMBER_KEYS and "label" in out:
            out["label"] = "Choose your own connection"
        return out
    if isinstance(value, list):
        return [clean(v, key, swaps) for v in value]
    if key in NUMBER_KEYS and isinstance(value, (int, str)) and str(value).isdigit():
        return None
    if SECRET_KEYS.match(key) and value not in (None, ""):
        return "REMOVED"
    if isinstance(value, str):
        if key in FILE_KEYS and value and "{{" not in value:
            return "CHOOSE_YOUR_OWN"
        for old, new in swaps:
            value = value.replace(old, new)
        for pattern, new in PATTERNS:
            value = re.sub(pattern, new, value)
        value = EMAIL.sub(clean_email, value)
    return value


def read_swaps(args):
    swaps = []
    for i, word in enumerate(args):
        if word == "--replace":
            old, new = args[i + 1].split("=", 1)
            swaps.append((old, new))
            if "@" in old:  # the same address written inside a search pattern
                swaps.append((old.replace(".", "\\."), new.replace(".", "\\.")))
    return sorted(swaps, key=lambda pair: -len(pair[0]))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        json.dump(clean(data, swaps=read_swaps(sys.argv[3:])), f, indent=1, ensure_ascii=False)
    print("Saved", sys.argv[2], "- now open it and read it.")
