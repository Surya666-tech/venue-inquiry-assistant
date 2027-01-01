"""Look for private details in the repository. Run before every upload.

Usage: python scripts/check_before_publish.py [name or word to look for] ...
"""
import pathlib
import re
import sys

CHECKS = {
    "possible API key": r"gsk_[A-Za-z0-9]{10,}|AIza[\w-]{30,}|(?i:bearer)\s+(?!REMOVED)[\w.\-]{12,}",
    "webhook address": r"hook\.[\w.]*make\.com/(?!REMOVED)\w+",
    "real booking link": r"cal\.com/(?!your-link|\[)\w+",
    "email address": r"[\w.+-]+@(?!example|guest\.example)[\w-]+\\*\.(?!invalid)[\w.\\-]*\w",
    "Google file ID": r"/d/[\w-]{25,}",
}
SAFE_EMAILS = {"yourname@gmail.com", "yourname+test9@gmail.com", "yourname+test1@gmail.com", "yourname+test2@gmail.com",
               "harborroom.webform@gmail.com", "eventsplatform.noreply@gmail.com",
               "no-reply@accounts.google.com", "forwarding-noreply@google.com"}
CONNECTION = re.compile(r'"(?:__IMTCONN__|__IMTHOOK__|hook)": *\d+|"(?:spreadsheetId|document)": *"(?!CHOOSE|\{\{)[^"]+"')
root = pathlib.Path(__file__).resolve().parent.parent
problems = []
for path in root.rglob("*"):
    if ".git" in path.parts or not path.is_file() or path.suffix in {".png", ".pyc"} or path.parent.name == "scripts":
        continue
    if path.name == "project-report.pdf":
        continue
    if path.suffix in {".xlsx", ".docx", ".pdf"}:
        problems.append((path, 0, "original file, should not be here", path.name))
        continue
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        for label, pattern in CHECKS.items():
            for hit in re.finditer(pattern, line):
                if hit.group() not in SAFE_EMAILS:
                    problems.append((path, n, label, hit.group()))
        for word in sys.argv[1:]:
            if re.search(rf"\b{re.escape(word)}\b", line, re.I):
                problems.append((path, n, "word you asked for", word))
if "PASTE THE LIVE PROMPT HERE" in (root / "prompts/system_prompt_current.md").read_text(encoding="utf-8"):
    problems.append((root / "prompts/system_prompt_current.md", 1, "not filled in", "paste the live prompt"))
for path in (root / "make/blueprints").rglob("*.json"):
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if CONNECTION.search(line):
            problems.append((path, n, "connection number or file ID", "clean this export again"))
if not list((root / "make/blueprints").glob("*.json")):
    problems.append((root / "make/blueprints", 0, "empty", "add the cleaned Make exports"))

for path, n, label, text in problems:
    print(f"{path.relative_to(root)}:{n}  {label}: {text}")
print(f"\n{len(problems)} thing(s) to fix." if problems else "Nothing found. Read the files yourself once more, then publish.")
sys.exit(bool(problems))
