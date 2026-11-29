"""Validate the synthetic fixture, not a candidate editorial application."""
import json
from pathlib import Path

def check(condition, message):
    if not condition:
        raise ValueError(message)

data = json.loads(Path(__file__).with_name("editorial-v1.json").read_text(encoding="utf-8"))
groups = ("sources", "reports", "claims", "evidence", "actors", "revisions", "cases")
maps = {}
all_ids = [data["event"]["id"], data["article"]["id"]]
for group in groups:
    entries = data[group]
    maps[group] = {item["id"]: item for item in entries}
    check(len(maps[group]) == len(entries), f"duplicate IDs in {group}")
    all_ids.extend(maps[group])
check(len(all_ids) == len(set(all_ids)), "duplicate global IDs")
for report in data["reports"]:
    check(report["source_id"] in maps["sources"], "unknown source")
    check(report["event_id"] == data["event"]["id"], "unknown report event")
    if report["derived_from"]:
        original = maps["reports"][report["derived_from"]]
        check(original["id"] != report["id"] and original["derived_from"] is None, "invalid source derivation")
        check(original["text"] == report["text"], "syndicated copy mismatch")
for claim in data["claims"]:
    check(claim["event_id"] == data["event"]["id"], "unknown claim event")
    check(any(e["claim_id"] == claim["id"] for e in data["evidence"]), "claim without evidence link")
for evidence in data["evidence"]:
    check(evidence["claim_id"] in maps["claims"], "unknown evidence claim")
    check(evidence["excerpt"] in maps["reports"][evidence["report_id"]]["text"], "invalid excerpt")
for revision in data["revisions"]:
    check(revision["article_id"] == data["article"]["id"], "unknown article")
    check(maps["actors"][revision["editor_id"]]["role"] == "Editor", "invalid revision editor")
    parent = revision["parent_id"]
    check(parent is None or (parent in maps["revisions"] and parent != revision["id"]), "invalid parent")
    check(set(revision["claim_ids"]) <= maps["claims"].keys(), "unknown revision claim")
    check(set(revision["evidence_ids"]) <= maps["evidence"].keys(), "unknown revision evidence")
for case in data["cases"]:
    check(case["question"] in {"Q1", "Q2", "Q3", "Q4"}, "unknown question")
    check("actor_id" not in case or case["actor_id"] in maps["actors"], "unknown case actor")
    check("revision_id" not in case or case["revision_id"] in maps["revisions"], "unknown case revision")
    check(bool(case["expected"] and case["setup"] and case["reason"]), "missing scenario information")
rev = maps["revisions"]
check(rev["REV-01"]["text"].split() == rev["REV-02"]["text"].split(), "minor fixture changes words")
check(rev["REV-01"]["claim_ids"] == rev["REV-02"]["claim_ids"] and rev["REV-01"]["evidence_ids"] == rev["REV-02"]["evidence_ids"], "minor fixture changes links")
check("150 jobs/min" in rev["REV-03"]["text"], "missing material number change")
check("Energy savings are verified." in rev["REV-04"]["text"], "missing material caveat change")
check(maps["actors"]["ACT-EDITOR"]["person_id"] == maps["actors"]["ACT-ALIAS"]["person_id"], "alias must share person")
check(len(data["cases"]) == 12, "unexpected scenario count")
print("Fixture integrity OK:", ", ".join(f"{len(data[g])} {g}" for g in groups))
