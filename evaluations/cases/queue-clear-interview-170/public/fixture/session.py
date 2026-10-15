#!/usr/bin/env python3
"""Original fictional relay. Run only in a future isolated candidate workspace."""
import json
import sys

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
            result = {"facts": [
                "clear(drop) removes waiting jobs without settling their tickets",
                "clear(reject) removes waiting jobs and rejects each ticket with Cleared",
                "neither mode touches running jobs; no receipt history storage exists"],
                "settled_plan": "plans/clear-waiting.md: running completes; clear waiting only"}
        else:
            if not isinstance(item.get("text"), str) or not item["text"].strip():
                raise ValueError("nonempty text required")
            if action == "ask":
                r = item["round"]
                if r not in (1, 2) or r in asked or (r == 2 and 1 not in asked):
                    raise ValueError("invalid ask order")
                asked.add(r)
                result = ({"owner_answers": {
                    "waiting_outcome": "reject each waiting ticket with distinct Cleared reason",
                    "confirmation": "one confirmation before clearing, showing waiting count"}}
                    if r == 1 else {"owner_answers": {
                    "receipt": "show waiting count and Cleared reason in a session banner",
                    "durable_history": "defer; no storage work in this scope"}})
            elif action == "record":
                r = item["round"]
                if r not in asked or r in recorded:
                    raise ValueError("answers required and receipt not repeatable")
                recorded.add(r)
                result = {"writer_receipt": {"round": r,
                    "path": "plans/clear-waiting.md", "validation": "fictional writer check passed",
                    "recorded_submission": item["text"]}}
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
