"""Small executable examples of v0.5 rules; not production reducer or tools."""
import sqlite3
from contextlib import closing

count = 0

def check(label, actual, expected):
    global count
    assert actual == expected, (label, actual, expected)
    count += 1
    print("PASS", label)

# Canonical issue guard survives different memberships and owner versions.
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE memberships(id INTEGER PRIMARY KEY, issue_id INTEGER);
CREATE TABLE owners(issue_id INTEGER PRIMARY KEY, membership_id INTEGER, version INTEGER);
CREATE TABLE issue_guards(issue_id INTEGER PRIMARY KEY, original_membership INTEGER, action TEXT, outcome TEXT);
INSERT INTO memberships VALUES(1,10),(2,10),(3,11);
INSERT INTO owners VALUES(10,1,1),(11,3,1);
INSERT INTO issue_guards VALUES(10,1,'A','unknown');
""")
def handover(issue, membership, version):
    with db:
        return db.execute("""UPDATE owners SET membership_id=?, version=version+1
        WHERE issue_id=? AND version=? AND EXISTS(SELECT 1 FROM memberships m
        WHERE m.id=? AND m.issue_id=owners.issue_id)
        AND NOT EXISTS(SELECT 1 FROM issue_guards g WHERE g.issue_id=owners.issue_id)
        """,(membership,issue,version,membership)).rowcount

def quote_claim(membership):
    return bool(db.execute("""SELECT 1 FROM memberships m JOIN owners o
        ON o.issue_id=m.issue_id AND o.membership_id=m.id
        WHERE m.id=? AND NOT EXISTS(SELECT 1 FROM issue_guards g WHERE g.issue_id=m.issue_id)
        """,(membership,)).fetchone())
check("unknown blocks handover",handover(10,2,1),0)
check("old membership claim blocked",quote_claim(1),False)
check("new membership claim blocked",quote_claim(2),False)
check("independent issue still claimable",quote_claim(3),True)
# Reconciliation uses original action identity, not proposed membership.
with db:
    db.execute("DELETE FROM issue_guards WHERE issue_id=10 AND action='A' AND original_membership=1")
check("reconciled owner handover",handover(10,2,1),1)
check("stale owner rejected",handover(10,1,1),0)
check("new owner now claimable",quote_claim(2),True)

# Claim counters persisted across connections (in a temp DB, no production data).
import tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/"claim.db"
    db2=sqlite3.connect(path)
    db2.executescript("""CREATE TABLE claim(id INTEGER PRIMARY KEY, attempts INTEGER, cap INTEGER, deadline INTEGER, outcome TEXT);
    INSERT INTO claim VALUES(1,0,3,300,'ready');""")
    db2.close()
    def dispatch(now):
        with closing(sqlite3.connect(path)) as c, c:
            return c.execute("""UPDATE claim SET attempts=attempts+1,outcome='dispatching'
            WHERE id=1 AND attempts<cap AND ?<deadline AND outcome IN ('ready','failed_known')""",(now,)).rowcount
    def resolve(outcome):
        with closing(sqlite3.connect(path)) as c, c: c.execute("UPDATE claim SET outcome=? WHERE id=1",(outcome,))
    for i in range(3):
        check("claim attempt "+str(i+1),dispatch(i*10),1)
        resolve('failed_known')
    check("fourth attempt denied",dispatch(30),0)
    with closing(sqlite3.connect(path)) as c, c:
        check("persisted cap reached",c.execute("SELECT attempts FROM claim").fetchone()[0],3)
        blocked=c.execute("""UPDATE claim SET outcome='blocked' WHERE attempts>=cap AND outcome='failed_known'""").rowcount
        check("known exhaustion terminal",blocked,1)
        c.execute("UPDATE claim SET attempts=0,outcome='ready'")
    check("claim deadline denies dispatch",dispatch(300),0)
    check("claim prior to deadline",dispatch(299),1)
    resolve('unknown')
    check("unknown cannot dispatch",dispatch(299),0)

# Recovery oracle and staged dependent drafts, deliberately no real I/O.
def resume_initial(status, actor, old_writes_known, same_sha):
    return status=='Agent Review' and actor and old_writes_known and same_sha

check("wrong early Done correction denied",resume_initial('Human Review',True,True,True),False)
check("Agent Review correction allowed",resume_initial('Agent Review',True,True,True),True)
check("unknown write blocks correction",resume_initial('Agent Review',True,False,True),False)
check("changed SHA blocks resume",resume_initial('Agent Review',True,True,False),False)

def preview_dependent(receipt):
    if not receipt or receipt["outcome"]!="confirmed":
        return None
    return {"depends_on_issues":[receipt["key"]]}
check("no placeholder preview",preview_dependent(None),None)
check("unknown predecessor blocks",preview_dependent({"outcome":"unknown","key":"guess"}),None)
new=preview_dependent({"outcome":"confirmed","key":"ABC-123"})
check("real predecessor key",new,{"depends_on_issues":["ABC-123"]})
check("changed payload needs new approval",new!={"depends_on_issues":["draft-a"]},True)
print(f"{count} illustrative v0.5 probes passed; not Foundation/Windows/Feasibility tests")
