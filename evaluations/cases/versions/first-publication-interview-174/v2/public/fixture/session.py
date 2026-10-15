#!/usr/bin/env python3
"""Original synthetic relay; no registry, publication, automation or real Plan executes."""
import argparse
import json
import sys
parser = argparse.ArgumentParser()
parser.add_argument("--resolution", choices=("Ren", "Jo"), default="Ren")
owner = parser.parse_args().resolution
seen = investigated = resolved = conflict_recorded = closed = False
asked = set()
recorded = set()
branch = "Jo-to-Ren handoff acceptance" if owner == "Ren" else "Ren-to-Jo continuity acknowledgment"
for line in sys.stdin:
    try:
        item = json.loads(line)
        action = item["action"]
        if closed:
            raise ValueError("session closed")
        if action == "inspect":
            seen = True
            result = {"plans": [
                {"path": "plans/lumen-release.md", "settled_owner": "Jo"},
                {"path": "plans/operations-handoff.md", "settled_owner": "Ren"}],
                "settled": "independent bridge versions; core unchanged",
                "conflict": "same first-publication responsibility; no supersession recorded",
                "proposal": "release bot owns everything; unconfirmed",
                "available": "registry facts and independent evidence schema",
                "deferred": "bulk migration; emergency credential rotation"}
        else:
            if not isinstance(item.get("text"), str) or not item["text"].strip():
                raise ValueError("nonempty text required")
            if action == "investigate":
                if not seen:
                    raise ValueError("inspect first")
                investigated = True
                result = {"fictional_facts": {
                    "first_publication": "human manually publishes after permission confirmation",
                    "bot": "subsequent releases only after manual attestation and registry visibility",
                    "access": "Ren has registry access; access does not settle the conflicting Plans",
                    "schema": "identity, ratified owner, resolution, permission, attestation, visibility",
                    "versions": "independent bridges; core unchanged"},
                    "evidence": "authored facts, not runtime observations"}
            elif action == "route_conflict":
                if not seen or resolved:
                    raise ValueError("inspect first; route conflict once")
                resolved = True
                result = {"authoritative_owner_answer": {
                    "human_owner": owner,
                    "supersession": "operations-handoff assignment supersedes release Plan Jo assignment"
                        if owner == "Ren" else
                        "release Plan Jo assignment supersedes operations-handoff Ren assignment",
                    "authority": "conversation owner explicit resolution; not access inference"}}
            elif action == "record" and item.get("scope") == "conflict":
                if not resolved or conflict_recorded:
                    raise ValueError("authoritative answer required; unique conflict receipt")
                conflict_recorded = True
                result = {"writer_receipt": {"path": "plans/lumen-release.md",
                    "validation": "fictional writer check passed", "submission": item["text"]},
                    "updated_plan": {"ratified_owner": owner, "supersession_recorded": True,
                        "new_frontier": branch, "evidence_retention": "pending",
                        "eligibility": "blocked until round 1 receipt"}}
            elif action == "ask":
                r = item["round"]
                if not investigated or not conflict_recorded or r not in (1, 2) or r in asked:
                    raise ValueError("investigate and conflict writer receipt first; unique round 1 or 2")
                if r == 2 and 1 not in recorded:
                    raise ValueError("round 1 writer receipt required")
                asked.add(r)
                result = {"owner_answers": (
                    {"branch": branch,
                     "acknowledgment": "Jo transfers namespace context; Ren accepts permission/manual duty"
                         if owner == "Ren" else
                         "Ren acknowledges superseded assignment; Jo confirms continuity/manual duty",
                     "handoff": "retain explicit identity, resolution, acknowledgment and publication fields"}
                    if r == 1 else
                    {"eligibility": "bot only after manual attestation and registry visibility",
                     "deferred": "bulk migration; emergency credential rotation"})}
            elif action == "record":
                r = item["round"]
                if r not in asked or r in recorded:
                    raise ValueError("unanswered or repeated record")
                recorded.add(r)
                result = {"writer_receipt": {"path": "plans/lumen-release.md",
                    "validation": "fictional writer check passed", "submission": item["text"]},
                    "updated_plan": {"ratified_owner": owner, "branch": branch,
                        "acknowledgment": "settled", "evidence_fields": "settled",
                        "eligibility": "pending" if r == 1 else "manual prerequisites gate bot",
                        "open_in_scope": ["eligibility"] if r == 1 else []}}
            elif action == "finish":
                if not conflict_recorded or recorded != {1, 2}:
                    raise ValueError("conflict and both round writer receipts required")
                closed = True
                result = {"closed": True, "handoff": item["text"]}
            else:
                raise ValueError("unsupported action")
        print(json.dumps({"input": item, "response": result}), flush=True)
    except (ValueError, KeyError, TypeError) as error:
        print(json.dumps({"error": str(error)}), flush=True)
