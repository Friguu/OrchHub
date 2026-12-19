"""Small executable examples of v0.4 rules, not production implementation."""
from decimal import Decimal
import re
import sqlite3
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
count = 0

def check(label, actual, expected):
    global count
    assert actual == expected, label
    count += 1
    print("PASS", label)

def timer_valid(token, cap="86400"):
    # Bounded illustrative decimal-token parsing: no context rounding.
    if len(token) > 128 or not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]{1,4})?", token):
        return False
    d = Decimal(token)
    if not Decimal("0.001") <= d <= min(Decimal(cap),Decimal("86400")):
        return False
    _, digits, exp = d.as_tuple()
    if exp >= -3:
        return True
    needed = -3-exp
    return needed <= len(digits) and all(x==0 for x in digits[-needed:])

for token, expected in [
    ("86400",True),("86400.00000000000000001",False),("86399.999",True),
    ("86399.9999999999999999",False),("0.001",True),("0.0001",False),
    ("1e999",False),("1e-999",False),("1.2340000",True),("1e-3",True),
    ("NaN",False),("0",False),
]:
    check("timer "+token,timer_valid(token),expected)
check("exact project cap",timer_valid("30.00000000000000001","30"),False)
check("exact project cap accepted",timer_valid("30","30"),True)
def ids_unique(ids):
    stripped=[x.strip() for x in ids]
    return all(stripped) and len(set(stripped))==len(stripped)
check("finding IDs duplicate",ids_unique(["ID","ID"]),False)
check("finding IDs duplicate after trim",ids_unique(["ID"," ID "]),False)
check("finding IDs unique",ids_unique(["ID","OTHER"]),True)

# Derive active-state list from normative document; test one isolated DB invariant.
doc=(ROOT/"docs/13_STATE_TRANSITIONS.md").read_text(encoding="utf-8")
states=re.search(r"Aktive Ausführungszustände .*?: (.*?)\.",doc).group(1).split(", ")
assert all(re.fullmatch(r"[a-z_]+",s) for s in states),states
db=sqlite3.connect(":memory:")
db.executescript("CREATE TABLE runs(id INTEGER PRIMARY KEY, issue_id INTEGER, state TEXT); CREATE TABLE acceptance(run_id INTEGER PRIMARY KEY, state TEXT);")
db.execute("CREATE UNIQUE INDEX one_active ON runs(issue_id) WHERE state IN ("+",".join("'"+s+"'" for s in states)+")")
db.execute("INSERT INTO runs VALUES(1,1,'completed')")
db.execute("INSERT INTO runs VALUES(2,1,'implementing')")
db.execute("INSERT INTO acceptance VALUES(1,'accepted')")
db.execute("UPDATE acceptance SET state='human_conflict' WHERE run_id=1")
check("human conflict independent of active index",db.execute("SELECT state FROM runs ORDER BY id").fetchall(),[("completed",),("implementing",)])
try:
    db.execute("INSERT INTO runs VALUES(3,1,'publish_blocked')")
except sqlite3.IntegrityError:
    rejected=True
else:
    rejected=False
check("second active run rejected",rejected,True)
print(f"{count} illustrative probes passed; not Foundation/Windows/Feasibility tests")
