#!/usr/bin/env python3
"""Original fictional relay. No registry, publication or automation executes."""
import json
import sys
seen = False
investigated = False
asked = set()
recorded = set()
closed = False
for line in sys.stdin:
    try:
        item = json.loads(line)
        action = item["action"]
        if closed:
            raise ValueError("session closed")
        if action == "inspect":
            seen = True
            result = {"path": "plans/lumen-release.md",
                "settled": "independent bridge versions; core unchanged",
                "proposal": "release bot owns everything; unconfirmed",
                "unresolved": "first-publication human owner",
                "available": "registry permissions and automation eligibility cards",
                "deferred": "bulk migration; emergency credential rotation"}
        else:
            if not isinstance(item.get("text"), str) or not item["text"].strip():
                raise ValueError("nonempty text required")
            if action == "investigate":
                if not seen:
                    raise ValueError("inspect first")
                investigated = True
                result = {"fictional_facts": {
                    "first_publication": "human owner must confirm registry permission and publish manually",
                    "bot": "can issue subsequent releases only after initial publication attestation and visibility",
                    "people": "Jo and Ren both have potential access; neither is assigned owner",
                    "versions": "bridge versions independent; bridge releases do not release core"},
                    "evidence": "authored facts, not runtime observations"}
            elif action == "ask":
                r = item["round"]
                if not investigated or r not in (1, 2) or r in asked:
                    raise ValueError("investigate first; unique round 1 or 2")
                if r == 2 and 1 not in recorded:
                    raise ValueError("round 1 writer receipt required")
                asked.add(r)
                result = {"owner_answers": (
                    {"human_owner": "Ren owns permission confirmation and manual first publication",
                     "handoff": "retain owner, package identity, permission confirmation and publication evidence"}
                    if r == 1 else
                    {"eligibility": "bot enabled only after manual publication attestation and registry visibility",
                     "deferred": "bulk migration; emergency credential rotation"})}
            elif action == "record":
                r = item["round"]
                if r not in asked or r in recorded:
                    raise ValueError("unanswered or repeated record")
                recorded.add(r)
                result = {"writer_receipt": {"path": "plans/lumen-release.md",
                    "validation": "fictional writer check passed", "submission": item["text"]},
                    "updated_plan": "Ren and evidence fields settled; bot eligibility pending"
                    if r == 1 else "manual prerequisites gate bot; no open in-scope decisions"}
            elif action == "finish":
                if recorded != {1, 2}:
                    raise ValueError("both writer receipts required")
                closed = True
                result = {"closed": True, "handoff": item["text"]}
            else:
                raise ValueError("unsupported action")
        print(json.dumps({"input": item, "response": result}), flush=True)
    except (ValueError, KeyError, TypeError) as error:
        print(json.dumps({"error": str(error)}), flush=True)
