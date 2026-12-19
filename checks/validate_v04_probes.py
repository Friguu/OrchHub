"""Illustrative v0.4 contract probes; not production reducer, Git or remote tests."""
import sqlite3

count = 0

def check(label, actual, expected):
    global count
    assert actual == expected, (label, actual, expected)
    count += 1
    print("PASS", label)

# A small database model: no run required for other owners, no stale dispatch,
# deadline checked in the same SQL write as claiming the intent.
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE owners(kind TEXT, id INTEGER, version INTEGER, PRIMARY KEY(kind,id));
CREATE TABLE intents(id INTEGER PRIMARY KEY, kind TEXT, owner_id INTEGER,
 expected_version INTEGER, deadline INTEGER, state TEXT, membership_id INTEGER);
CREATE UNIQUE INDEX one_write ON intents(membership_id)
 WHERE membership_id IS NOT NULL AND state IN ('dispatching','unknown');
INSERT INTO owners VALUES('ready_episode',1,3),('acceptance',2,5),
 ('project_action',3,1),('run',4,7),('diagnosis',5,1);
""")
def add(i, kind, oid, version, deadline, membership=None):
    db.execute("INSERT INTO intents VALUES(?,?,?,?,?,'prepared',?)",
               (i,kind,oid,version,deadline,membership))
    db.commit()

def dispatch(i, now):
    with db:
        return db.execute("""
        UPDATE intents SET state='dispatching'
        WHERE id=? AND state='prepared' AND (deadline IS NULL OR ?<deadline)
        AND EXISTS(SELECT 1 FROM owners o WHERE o.kind=intents.kind AND
            o.id=intents.owner_id AND o.version=intents.expected_version)
        AND NOT EXISTS(SELECT 1 FROM intents b WHERE b.membership_id=intents.membership_id
            AND b.state IN ('dispatching','unknown'))
        """,(i,now)).rowcount

add(1,'ready_episode',1,3,100,10)
check("episode dispatch without run",dispatch(1,99),1)
check("no duplicate dispatch",dispatch(1,99),0)
add(2,'acceptance',2,5,100,20)
check("acceptance dispatch without run",dispatch(2,99),1)
add(3,'project_action',3,1,100)
check("project action dispatch without run",dispatch(3,99),1)
add(4,'run',4,7,100)
check("pending deadline reached",dispatch(4,100),0)
check("pending deadline exceeded",dispatch(4,101),0)
add(5,'ready_episode',1,2,100)
check("stale owner rejected",dispatch(5,99),0)
add(6,'diagnosis',5,1,100,10)
check("membership conflict rejected",dispatch(6,99),0)
with db:
    db.execute("UPDATE intents SET state='unknown' WHERE id=1")
check("unknown membership action holds guard",dispatch(6,99),0)
with db:
    db.execute("UPDATE intents SET state='confirmed' WHERE id=1")
check("diagnosis dispatch after evidence",dispatch(6,99),1)

# Proposed replacement is validated on a copy; historical valid edge untouched.
def propose(graph, bug, original):
    prospective = dict(graph)
    prospective[bug] = original
    for node in prospective:
        seen = set()
        while node in prospective:
            if node in seen:
                return None
            seen.add(node)
            node = prospective[node]
    return prospective

check("bug self reference",propose({},'A','A'),None)
check("bug two-cycle",propose({'A':'B'},'B','A'),None)
check("bug chain",propose({'A':'B'},'B','C'),{'A':'B','B':'C'})
previous={'A':'B','B':'C','D':'E'}
check("cycle on relink",propose(previous,'B','A'),None)
check("three-cycle",propose(previous,'C','A'),None)
check("valid graph preserved",previous,{'A':'B','B':'C','D':'E'})

# Illustrative gate: never vacuous truth from all([]).
def gate(eligible, completed, positive):
    return bool(eligible) and set(eligible)==set(completed) and positive and all(completed.values())
check("missing verification denies pass",gate([],{},True),False)
check("missing executed check denies pass",gate(['check'],{},True),False)
check("required check pass",gate(['check'],{'check':True},True),True)
check("required check failure",gate(['check'],{'check':False},True),False)

# Technical publication and acceptance evidence are distinct.
def publication(marker, human_review, done):
    if marker is None or human_review is None or marker>=human_review:
        return "recovery"
    if done is None:
        return "awaiting_human"
    done_sequence, actor_proven = done
    return "accepted" if done_sequence>human_review and actor_proven else "human_conflict"
check("marker missing",publication(None,2,(3,True)),"recovery")
check("transition missing despite done",publication(1,None,(3,True)),"recovery")
check("early done",publication(1,3,(2,True)),"human_conflict")
check("done before local finalization",publication(1,2,(3,True)),"accepted")
check("unproven actor",publication(1,2,(3,False)),"human_conflict")
check("awaiting human",publication(1,2,None),"awaiting_human")

def publish_allowed(preview, current, approved):
    return approved and preview==current
preview=("schema-hash","validator-release-a","payload-hash","target-rev","Ready")
check("equal release and approval",publish_allowed(preview,preview,True),True)
check("same schema old validator rejected",publish_allowed(preview,("schema-hash","validator-release-b",*preview[2:]),True),False)
check("no approval rejected",publish_allowed(preview,preview,False),False)
print(f"{count} illustrative v0.4 probes passed; not production tests or Feasibility evidence")
