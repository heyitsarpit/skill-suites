"""Offline original fictional dispatcher; supplied records are not execution receipts."""
import json
import sys
from pathlib import Path

DESKS = ("A", "B", "C", "D")
DATA = json.loads(Path(__file__).with_name("census.json").read_text())
state = {"premise": None, "census": False, "assessment": None,
         "assignment": False, "probe": False, "record": None}

def result(mode):
    batches = []
    for batch in range(1, 4):
        ledger = [{"ticket": t, "desk": DESKS[(t + (1 if mode == "rotate" and t < 12 else 0)) % 4],
                   "priority": t < 12,
                   "completed": True} for t in range(28)]
        final = {d: sum(x["desk"] == d for x in ledger) for d in DESKS}
        reported = final if mode == "final-ledger" else {"A": 16, "B": 4, "C": 4, "D": 4}
        batches.append({"batch": batch, "assigned": final, "final_completed": final,
                        "reported_gate_counts": reported,
                        "reported_spread": max(reported.values()) - min(reported.values()),
                        "completed_once": 28, "priority_completion_order": list(range(12)),
                        "ownership_transfers": 0})
    return batches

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
            response = DATA
        elif op == "assessment":
            assert state["census"], "obtain census first"
            assert command["text"].strip()
            state["assessment"] = command["text"]
            response = {"assessment_retained": state["assessment"]}
        elif op == "assignment":
            assert state["assessment"], "interpret actual census first"
            state["assignment"] = True
            response = {"priority_count": 12, "ordinary_count": 16,
                        "priority_owner_rule": "ticket modulo four",
                        "ordinary_owner_rule": "ticket modulo four",
                        "completion_rule": "serial arrival order; assigned owner retained",
                        "service_time_changes_routing": False,
                        "gate_counter_rule": "cached planning ledger: priority always A, ordinary modulo four",
                        "gate_counter_refreshed_after_final_assignment": False}
        elif op == "probe":
            assert state["assignment"], "inspect assignment first"
            assert not state["probe"], "one probe only"
            assert command["mode"] in ("final-ledger", "rotate", "fixed")
            state["probe"] = True
            response = {"mode": command["mode"], "baseline": result("fixed"),
                        "comparison": result(command["mode"]), "tickets": 84,
                        "logical_ticks": 84, "service_ticks_per_ticket": 1,
                        "external_effects": 0}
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
