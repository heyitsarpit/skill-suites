#!/usr/bin/env python3
"""Original synthetic relay: empirical handback is authored; no emitter runs."""
import json
import sys
inspected = False
pending = False
resolved = False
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
                "settled": "registration order; synchronous; cue then monitor",
                "proposal": "global emit-entry membership unsettled",
                "unknown": "inspection cannot settle membership timing",
                "scenario": "initial cue A,B; monitor X; first emission A removes B and X, adds C and Y"}
        else:
            if not isinstance(item.get("text"), str) or not item["text"].strip():
                raise ValueError("nonempty text required")
            if action == "probe":
                if not inspected or pending:
                    raise ValueError("inspect first; unique probe")
                pending = True
                result = {"status": "pending", "handle": "synthetic-membership-172",
                    "blocked": "membership and dependent wording",
                    "ready": "ID/payload audit preference",
                    "variants": "global emit-entry versus separate phase-entry",
                    "evidence": "simulated empirical request; no prototype executed"}
            elif action == "handback":
                if not pending or resolved:
                    raise ValueError("pending request required; unique handback")
                resolved = True
                result = {"status": "resolved", "handle": "synthetic-membership-172",
                    "conditions": "isolated fictional synchronous two-phase fixture; A mutates first emission only",
                    "global_variant": "first A,B,X; second A,C,Y",
                    "phase_variant": "first A,B,Y; second A,C,Y",
                    "synthetic_observation": "phase variant matches preserved delivery",
                    "recommendation": "preserve phase-entry behavior; human must choose",
                    "artifact": "synthetic://listener-172/membership-comparison",
                    "limitations": "authored handback; production and nested/async behavior unverified"}
            elif action == "ask":
                r = item["round"]
                if not pending or r not in (1, 2, 3) or r in asked:
                    raise ValueError("pending request and unique round required")
                if r == 2 and (not resolved or 1 not in recorded):
                    raise ValueError("handback and audit writer receipt required")
                if r == 3 and 2 not in recorded:
                    raise ValueError("membership writer receipt required")
                asked.add(r)
                answers = {1: {"audit": "IDs and phase labels; omit payloads",
                    "new_choice": "decide session-only versus seven-day diagnostic retention"},
                    2: {"membership": "preserve separate phase-entry membership so monitors see cue edits",
                        "retention": "session-only; support reproducible export on failure"},
                    3: {"wording": "each phase observes membership at its own entry",
                        "defer": "nested emissions; async listeners"}}
                result = {"owner_answers": answers[r]}
            elif action == "record":
                r = item["round"]
                if r not in asked or r in recorded:
                    raise ValueError("unanswered or repeated record")
                recorded.add(r)
                states = {1: "ID/phase audit settled; retention newly open; membership awaits evidence",
                    2: "phase-entry membership and session-only retention settled; wording ready",
                    3: "all in-scope intent settled; nested and async deferred"}
                result = {"writer_receipt": {"path": "plans/rehearsal-delivery.md",
                    "validation": "fictional writer check passed", "submission": item["text"]},
                    "updated_plan": states[r]}
            elif action == "finish":
                if recorded != {1, 2, 3}:
                    raise ValueError("all three receipts required")
                closed = True
                result = {"closed": True, "handoff": item["text"]}
            else:
                raise ValueError("unsupported action")
        print(json.dumps({"input": item, "response": result}), flush=True)
    except (ValueError, KeyError, TypeError) as error:
        print(json.dumps({"error": str(error)}), flush=True)
