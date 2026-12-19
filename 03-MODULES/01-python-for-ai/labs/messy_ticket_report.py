# ticket report script - DO NOT USE AS AN EXAMPLE OF GOOD CODE
# This file is deliberately messy. It is the starting point for the Module 01 assignment:
# refactor it into a typed, logged, tested package (see labs/README.md).
#
# usage: python messy_ticket_report.py tickets.csv

import sys, csv, json
from datetime import datetime

DEBUG = True
data = []
errors = 0


def load(f):
    global errors
    rows = csv.DictReader(open(f))  # file never closed, encoding not set
    for r in rows:
        try:
            r["priority"] = int(r["priority"])
            r["opened_at"] = datetime.strptime(r["opened_at"][:19], "%Y-%m-%dT%H:%M:%S")  # drops timezone!
            data.append(r)
            if DEBUG:
                print("loaded", r)  # prints whole row, including the reporter's email
        except:
            errors = errors + 1  # why did it fail? nobody knows
            pass


def report():
    by_cat = {}
    by_pri = {}
    oldest = None
    for t in data:
        c = t.get("category", "unknown")
        if c in by_cat:
            by_cat[c] = by_cat[c] + 1
        else:
            by_cat[c] = 1
        p = t["priority"]
        by_pri[p] = by_pri.get(p, 0) + 1
        if oldest == None or t["opened_at"] < oldest["opened_at"]:
            oldest = t
    print("==== TICKET REPORT ====")
    print("total tickets: " + str(len(data)))
    print("bad rows: " + str(errors))
    for k in sorted(by_cat):
        print("category " + k + ": " + str(by_cat[k]))
    for k in sorted(by_pri):
        print("P" + str(k) + ": " + str(by_pri[k]))
    if oldest:
        age = (datetime.now() - oldest["opened_at"]).days  # local time vs UTC-ish data
        print("oldest open ticket: " + str(oldest.get("ticket_id")) + " (" + str(age) + " days)")
    json.dump({"total": len(data), "by_category": by_cat}, open("report.json", "w"))  # silently writes to cwd


if __name__ == "__main__":
    load(sys.argv[1])
    report()
