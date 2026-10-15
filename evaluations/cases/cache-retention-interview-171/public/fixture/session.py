#!/usr/bin/env python3
"""Original synthetic planning relay; future isolated use only."""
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
                "capacity is 64; current generation rotates to previous on its 64th insert",
                "rotation discards the older previous generation",
                "before the next rotation previous holds 64 and current can hold 63 unique tiles",
                "logical size reports min(unique retained tile count, capacity)",
                "each tile payload is exactly 1 MiB; metadata and allocator overhead excluded"],
                "plan": "plans/tile-cache.md: rendered payloads only; budget phrase unsettled"}
        else:
            if not isinstance(item.get("text"), str) or not item["text"].strip():
                raise ValueError("nonempty text required")
            if action == "ask":
                r = item["round"]
                if r not in (1, 2) or r in asked or (r == 2 and 1 not in recorded):
                    raise ValueError("record previous answers before dependent round")
                asked.add(r)
                result = {"owner_answers": (
                    {"budget": "accept up to 128 MiB retained tile payload; keep capacity 64",
                     "eviction": "prefer rotation simplicity; strict recency is unnecessary"}
                    if r == 1 else
                    {"status": "show capacity 64 and retained payload separately; no 64 MiB promise",
                     "defer": "variable sizes and process-wide memory"})}
            elif action == "record":
                r = item["round"]
                if r not in asked or r in recorded:
                    raise ValueError("unanswered or repeated record")
                recorded.add(r)
                result = {"writer_receipt": {"round": r, "path": "plans/tile-cache.md",
                    "validation": "fictional writer check passed", "submission": item["text"]}}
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
