"""Offline Phase 0 schema probes; not the production parser or workflow."""
import copy
import json
import re
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
validators = {}
count = 0

def check(label, actual, expected):
    global count
    assert actual == expected, label
    count += 1
    print(f"PASS {label}")

for path in sorted((ROOT / "schemas").glob("*.json")):
    schema = json.loads(path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validators[path.stem] = Draft202012Validator(schema)
    check(f"metaschema {path.name}", True, True)

examples = {}
for path in sorted((ROOT / "examples").glob("*.md")):
    raw = re.search(r"```orchestrator-json\n(.*?)\n```", path.read_text(encoding="utf-8"), re.S).group(1)
    examples[path.name] = json.loads(raw)
    check(f"example {path.name}", validators["issue.schema"].is_valid(examples[path.name]), True)

base = examples["issue.example.md"]
for label, change in [
    ("unknown field", {"unknown": True}),
    ("V1 version", {"schema_version": 1}),
    ("repository override", {"repository": "C:/tmp"}),
    ("shell verification", {"verification": {"commands": ["foo"]}}),
    ("auto commit", {"implement": {"auto_commit": True}}),
    ("unknown provider", {"review": {"provider": "bogus"}}),
    ("rounds zero", {"review_loop": {"max_rounds": 0}}),
    ("rounds null", {"review_loop": {"max_rounds": None}}),
    ("rounds boolean", {"review_loop": {"max_rounds": True}}),
    ("rounds over cap", {"review_loop": {"max_rounds": 101}}),
    ("timeout over cap", {"implement": {"timeout_seconds": 86401}}),
    ("priority type", {"priority": 1}),
    ("empty criteria", {"feature": {**base["feature"], "acceptance_criteria": []}}),
    ("numeric overflow", {"implement": {"timeout_seconds": json.loads("1e999")}}),
]:
    check(f"issue rejects {label}", validators["issue.schema"].is_valid({**base, **change}), False)
check("issue preserves null/false/empty array", validators["issue.schema"].is_valid({**base, "fix": {"model": None, "session_reuse": False, "provider_fallback": []}}), True)

test = {"command":"check","status":"passed","details":"fixture"}
finding = {"id":"R1","severity":"high","category":"bug","file":"a.py","line":1,"description":"fixture","evidence":"fixture","suggested_fix":"fixture"}
impl = {"result_version":1,"status":"completed","summary":"ok","changed_files":["a.py"],"tests":[test],"open_points":[]}
for role in ("implementation", "fix"):
    v = validators[f"{role}-result.schema"]
    check(f"{role} completed", v.is_valid(impl), True)
    check(f"{role} blocked structurally valid (not success)", v.is_valid({**impl,"status":"blocked","open_points":["fixture"]}), True)
    for label, change in [("null summary",{"summary":None}),("bad nested test",{"tests":[{"command":"check","status":True,"details":"fixture"}]}),("bad files",{"changed_files":False}),("failed test on completed",{"tests":[{**test,"status":"failed"}]}),("open points on completed",{"open_points":["fixture"]}),("unknown status",{"status":"success"}),("null version",{ "result_version":None})]:
        check(f"{role} rejects {label}",v.is_valid({**impl,**change}),False)
    check(f"{role} rejects actually missing version",v.is_valid({k:x for k,x in impl.items() if k!="result_version"}),False)
    check(f"{role} rejects blocked without reason",v.is_valid({**impl,"status":"blocked"}),False)
    check(f"{role} rejects blocked whitespace reason",v.is_valid({**impl,"status":"blocked","open_points":["  "]}),False)
    check(f"{role} rejects whitespace summary",v.is_valid({**impl,"summary":"  "}),False)
rev = {"result_version":1,"passed":True,"summary":"ok","findings":[],"tests":[test],"limitations":[]}
v = validators["review-result.schema"]
check("review positive",v.is_valid(rev),True)
check("review negative",v.is_valid({**rev,"passed":False,"findings":[finding]}),True)
for label, obj in [
    ("missing version",{k:x for k,x in rev.items() if k!="result_version"}),
    ("null version",{**rev,"result_version":None}),
    ("false without evidence",{**rev,"passed":False}),
    ("empty finding id",{**rev,"passed":False,"findings":[{**finding,"id":""}]}),
    ("whitespace evidence",{**rev,"passed":False,"findings":[{**finding,"evidence":"  "}]}),
    ("empty description",{**rev,"passed":False,"findings":[{**finding,"description":""}]}),
    ("file absent with nonzero line",{**rev,"passed":False,"findings":[{**finding,"file":""}]}),
    ("failed test empty details",{**rev,"passed":False,"tests":[{**test,"status":"failed","details":""}]}),
    ("missing passed",{k:x for k,x in rev.items() if k!="passed"}),
    ("null passed",{**rev,"passed":None}),
    ("positive with findings",{**rev,"findings":[finding]}),
    ("positive with failed tests",{**rev,"tests":[{**test,"status":"failed"}]}),
    ("bad limitations",{**rev,"limitations":"bad"}),
    ("bad finding line",{**rev,"passed":False,"findings":[{**finding,"line":-1}]}),
    ("legacy brain_updates",{**rev,"brain_updates":[]}),
]:
    check(f"review rejects {label}",v.is_valid(obj),False)
check("review negative with failed test",v.is_valid({**rev,"passed":False,"tests":[{**test,"status":"failed"}]}),True)
check("review negative with unlocated finding",v.is_valid({**rev,"passed":False,"findings":[{**finding,"file":"","line":0}]}),True)
print(f"{count} probes passed; structural tests only")
