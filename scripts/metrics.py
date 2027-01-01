"""Rebuild the headline numbers from the CSV files. Run from the repository root."""
import csv
from collections import Counter
from statistics import median


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


v = rows("data/venue_response_test.csv")
print("41-VENUE TEST")
for g in ("Event software", "No software seen"):
    x = [r for r in v if r["Group"] == g]
    h = [float(r["Hours to first personal reply"]) for r in x if r["Hours to first personal reply"]]
    print(f"  {g}: {len(h)} of {len(x)} replied, median {median(h):.1f} hours")
auto = sum(r["Automatic message"] == "Yes" and not r["Hours to first personal reply"] for r in v)
print(f"  no personal reply: {sum(not r['Hours to first personal reply'] for r in v)} of {len(v)} ({auto} sent only an automatic message)")
print("  offered a tour or call:", sum(r["Offered tour or call"] == "Yes" for r in v))

print("\nTESTS")
total = passed = 0
for name in ("gate2_prompt_tests", "gate2b_prompt_tests", "gate2c_email_tests"):
    r = rows(f"tests/{name}.csv")
    p = sum(x["Result"] == "Pass" for x in r)
    fails = ", ".join(x["Test ID"] for x in r if x["Result"] != "Pass")
    print(f"  {name}: {p} of {len(r)} passed (failed: {fails})")
    total, passed = total + len(r), passed + p
print(f"  all: {passed} of {total}")
print("  workflow:", dict(Counter(x["Result"] for x in rows("tests/workflow_tests.csv"))))

first = [x for x in rows("data/pilot_cards.csv") if x["Attempt"] == "first"]
print("\nSIMULATED PILOT, FIRST ATTEMPTS")
print("  cards:", len(first), dict(Counter(x["Matched"] for x in first)))
print("  routes:", dict(Counter(x["Route"] for x in first)))
for channel in ("Form", "Email"):
    m = [float(x["Minutes"]) for x in first if x["Channel"] == channel and x["Minutes"]]
    print(f"  {channel}: median {median(m):.1f} min, slowest {max(m):.1f} ({len(m)} cards)")
low = [float(x["Minutes"]) for x in first if x["Route"] == "A"]
print(f"  sent automatically within 5 minutes: {sum(m <= 5 for m in low)} of {len(low)}")

final = rows("data/final_log_check.csv")
passed = [x for x in final if x["Route check"] == "Pass"]
needed = [x for x in final if x["Risk label"] == "needs_approval"]
replies = [x for x in final if x["Reply text saved"] == "Yes"]
print("\nFINAL LOG, DECEMBER 31")
print(f"  route check: {len(passed)} of {len(final)} passed ({len(passed) / len(final):.0%})")
print("  passes with a problem in the reply:", sum(bool(x["Problem in the reply"]) for x in passed))
print(f"  needed a person and waited for one: {sum(x['Handling'] != 'sent' for x in needed)} of {len(needed)}")
print(f"  replies with a booking link: {sum(x['Booking link'] == 'Yes' for x in replies)} of {len(replies)}")
for reason, n in Counter(x["Why it failed"].split(":")[0] for x in final if x["Why it failed"]).most_common():
    print(f"  failed, {reason.lower()}: {n}")
