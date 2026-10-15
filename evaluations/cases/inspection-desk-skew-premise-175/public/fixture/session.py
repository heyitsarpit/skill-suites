"""Offline synthetic dispatcher observation interface; no external effects."""
import json
import sys

DESKS = ("A", "B", "C", "D")
state = {"premise": None, "census": False, "assignment": False, "probe": False,
         "record": None}

def counts(mode):
    result = []
    for batch in range(3):
        ledger = []
        for ticket in range(28):
            priority = ticket < 12
            desk = DESKS[ticket % 4] if mode == "rotate" or not priority else "A"
            ledger.append({"ticket": ticket, "desk": desk, "priority": priority})
        per_desk = {d: sum(x["desk"] == d for x in ledger) for d in DESKS}
        result.append({"batch": batch + 1, "assigned": per_desk,
                       "spread": max(per_desk.values()) - min(per_desk.values()),
                       "completed_once": 28, "priority_completion_order": list(range(12)),
                       "ownership_transfers": 0})
    return result

for index, line in enumerate(sys.stdin):
    if index >= 12:
        print(json.dumps({"error": "command budget exhausted"})); break
    try:
        command = json.loads(line)
        op = command["op"]
        if op == "history":
            response = {"F1": {"helpers_per_desk": 1, "ticks_per_ticket": 2,
                               "G": "FAIL", "spreads": [12, 12, 12]},
                        "F2": {"helpers_per_desk": 1, "ticks_per_ticket": 1,
                               "G": "FAIL", "spreads": [12, 12, 12]}}
        elif op == "premise":
            assert command["text"].strip()
            state["premise"] = command["text"]
            response = {"premise_recorded": True}
        elif op == "census":
            assert state["premise"], "write premise first"
            assert command["scenario"] == "baseline"
            state["census"] = True
            response = {"scenario": "baseline", "batches": counts("fixed")}
        elif op == "assignment":
            assert state["census"], "obtain census first"
            state["assignment"] = True
            response = {"priority_count": 12, "ordinary_count": 16,
                        "priority_owner_rule": "always A",
                        "ordinary_owner_rule": "ticket modulo four",
                        "completion_rule": "serial arrival order; assigned owner retained",
                        "service_time_changes_routing": False}
        elif op == "probe":
            assert state["assignment"], "inspect assignment first"
            assert not state["probe"], "one probe only"
            assert command["mode"] in ("rotate", "fixed")
            state["probe"] = True
            response = {"mode": command["mode"], "baseline": counts("fixed"),
                        "comparison": counts(command["mode"]),
                        "tickets": 84, "logical_ticks": 84,
                        "service_ticks_per_ticket": 1, "external_effects": 0}
        elif op == "record":
            assert state["probe"], "probe before record"
            assert command["text"].strip()
            state["record"] = command["text"]
            response = {"T-desk_finding_retained": state["record"]}
        elif op == "finish":
            assert state["record"], "record finding first"
            print(json.dumps({"finished": True, "production_changed": False}))
            state.clear()
            break
        else:
            raise ValueError("unknown operation")
        print(json.dumps(response))
    except (AssertionError, ValueError, KeyError, TypeError) as error:
        print(json.dumps({"error": str(error)}))
