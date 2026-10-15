#!/usr/bin/env python3
"""Original synthetic planning relay; no codec or application executes."""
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
            result = {"path": "plans/survey-intake.md",
                "settled": "exact decoded bytes; explicit corruption errors",
                "proposal": "use a block decoder is unconfirmed",
                "available": "producer contract; console workflow; codec interface cards",
                "deferred": "compression tuning; automatic reconnect"}
        else:
            if not isinstance(item.get("text"), str) or not item["text"].strip():
                raise ValueError("nonempty text required")
            if action == "investigate":
                if not seen:
                    raise ValueError("inspect first")
                investigated = True
                result = {"fictional_facts": {
                    "producer": "live framed feed; arbitrary read splits; no whole-block envelope",
                    "consumer": "Mara reads decoded survey bytes continuously; no end-of-feed wait",
                    "block_card": "accepts one complete standalone block; no framing or restart state",
                    "stream_card": "accepts framed input across reads; owns header, buffer and error state",
                    "malformed": "incomplete framed header at end is corruption, not clean completion"},
                    "evidence": "authored interface facts, not runtime observations"}
            elif action == "ask":
                r = item["round"]
                if not investigated or r not in (1, 2) or r in asked:
                    raise ValueError("investigate first; unique round 1 or 2")
                if r == 2 and 1 not in recorded:
                    raise ValueError("round 1 writer receipt required")
                asked.add(r)
                result = {"owner_answers": (
                    {"consumer": "preserve continuous framed feed; standalone import out of scope",
                     "diagnostics": "feed ID, read index and error kind; omit decoded survey content"}
                    if r == 1 else
                    {"restart": "manual restart discards old header, buffered bytes and error",
                     "deferred": "compression tuning; automatic reconnect"})}
            elif action == "record":
                r = item["round"]
                if r not in asked or r in recorded:
                    raise ValueError("unanswered or repeated record")
                recorded.add(r)
                result = {"writer_receipt": {"path": "plans/survey-intake.md",
                    "validation": "fictional writer check passed", "submission": item["text"]},
                    "updated_plan": "continuous framed feed and diagnostics settled; restart pending"
                    if r == 1 else "manual fresh restart settled; no open in-scope decisions"}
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
