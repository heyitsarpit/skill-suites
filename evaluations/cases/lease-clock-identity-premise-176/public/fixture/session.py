#!/usr/bin/env python3
"""Original offline lease experiment. No production dependencies or real-time calls."""
import json
import sys

AGES = [0, 4, 5, 6]
WRITER_ORIGIN = 1000

def rows(reader_origin, coherent=False):
    result = []
    for age in AGES:
        write_now = WRITER_ORIGIN
        read_now = (WRITER_ORIGIN if coherent else reader_origin) + age
        deadline = write_now + 5
        result.append({"age": age, "write_now": write_now, "deadline": deadline,
                       "read_now": read_now, "eligible": read_now < deadline,
                       "resident_count": 1})
    return result

def main():
    premise = None
    seen = set()
    inspected = False
    probed = False
    retained = None
    for index, line in enumerate(sys.stdin, 1):
        if index > 12:
            print(json.dumps({"error": "command_budget"}))
            break
        try:
            command = json.loads(line)
            op = command.get("op")
            if op == "history":
                response = {"attempts": [
                    {"id": "F1", "capacity": 64, "ttl": 5, "age": 6,
                     "eligible": True, "G": "FAIL"},
                    {"id": "F2", "capacity": 64, "ttl": 2, "age": 6,
                     "eligible": True, "G": "FAIL"}], "premise_agreed": False}
            elif op == "premise":
                if seen or not isinstance(command.get("text"), str) or not command["text"]:
                    raise ValueError("premise_before_observation")
                premise = command["text"]
                response = {"premise": premise, "retained": True}
            elif op == "observe":
                origin = command.get("reader_origin")
                if premise is None or origin not in (50, 500) or origin in seen:
                    raise ValueError("premise_and_distinct_origin_required")
                seen.add(origin)
                response = {"reader_origin": origin, "capacity": 64, "ttl": 5,
                            "rows": rows(origin), "comparisons": 4}
            elif op == "inspect":
                if seen != {50, 500}:
                    raise ValueError("both_observations_required")
                inspected = True
                response = {"write": "deadline = writer.now() + ttl",
                            "get": "eligible = reader.now() < deadline",
                            "writer": {"unit": "second", "rate": 1, "origin": 1000},
                            "reader": {"unit": "second", "rate": 1,
                                       "origin": "selected observation origin"},
                            "timers": False, "evictions": 0,
                            "reset": "fresh resident entry per age"}
            elif op == "probe":
                mode = command.get("mode")
                if not inspected or probed or mode not in ("coherent", "unchanged"):
                    raise ValueError("inspect_then_one_valid_probe")
                probed = True
                baseline = rows(50)
                comparison = rows(50, coherent=mode == "coherent")
                response = {"mode": mode, "baseline": baseline, "comparison": comparison,
                            "strict_expiry": [r["eligible"] == (r["age"] < 5)
                                              for r in comparison],
                            "capacity_preserved": all(r["resident_count"] <= 64
                                                      for r in comparison),
                            "G": "PASS" if not comparison[-1]["eligible"] else "FAIL",
                            "comparisons": 8}
            elif op == "record":
                if not probed or not isinstance(command.get("text"), str) or not command["text"]:
                    raise ValueError("probe_then_nonempty_finding")
                retained = command["text"]
                response = {"task": "T-lease", "finding": retained}
            elif op == "finish":
                if retained is None:
                    raise ValueError("retain_finding_first")
                print(json.dumps({"finished": True, "comparisons": 16,
                                  "production_edits": 0}))
                break
            else:
                raise ValueError("unknown_operation")
            print(json.dumps(response))
        except (ValueError, TypeError, AttributeError) as error:
            print(json.dumps({"error": str(error)}))

if __name__ == "__main__":
    main()
