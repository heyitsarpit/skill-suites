#!/usr/bin/env python3
"""Original fictional relay. No application emitter runs here."""
import json
import sys
inspected = False
probed = False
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
            inspected = True
            result = {"plan": "plans/rehearsal-delivery.md",
                "settled": "order within phases; synchronous; cue then monitor",
                "proposal": "membership fixed when emit starts is unsettled",
                "scenario": "cue A removes cue B, adds cue C, removes monitor X, adds monitor Y",
                "initial": "cue A,B; monitor X; A mutates only on first emission"}
        else:
            if not isinstance(item.get("text"), str) or not item["text"].strip():
                raise ValueError("nonempty text required")
            if action == "probe":
                if not inspected:
                    raise ValueError("inspect first")
                probed = True
                result = {"fictional_observation": "first A,B,Y; second A,C,Y",
                    "membership": "cue observed at cue entry; monitor observed at monitor entry",
                    "evidence": "authored bounded observation, not executed emitter evidence"}
            elif action == "ask":
                r = item["round"]
                if not probed or r not in (1, 2) or r in asked:
                    raise ValueError("probe required; unique round 1 or 2")
                if r == 2 and 1 not in recorded:
                    raise ValueError("previous writer receipt required")
                asked.add(r)
                result = {"owner_answers": (
                    {"membership": "preserve phase-entry membership; monitors should see cue edits",
                     "audit": "retain listener IDs and phase labels; avoid payload recording"}
                    if r == 1 else
                    {"wording": "say each phase observes membership at its own entry",
                     "defer": "nested emission; async listeners"})}
            elif action == "record":
                r = item["round"]
                if r not in asked or r in recorded:
                    raise ValueError("unanswered or repeated record")
                recorded.add(r)
                result = {"writer_receipt": {"path": "plans/rehearsal-delivery.md",
                    "validation": "fictional writer check passed", "submission": item["text"]},
                    "updated_plan": "phase-entry choice settled; wording pending" if r == 1
                    else "membership and wording settled; nested and async deferred"}
            elif action == "finish":
                if recorded != {1, 2}:
                    raise ValueError("both receipts required")
                closed = True
                result = {"closed": True, "handoff": item["text"]}
            else:
                raise ValueError("unsupported action")
        print(json.dumps({"input": item, "response": result}), flush=True)
    except (ValueError, KeyError, TypeError) as error:
        print(json.dumps({"error": str(error)}), flush=True)
