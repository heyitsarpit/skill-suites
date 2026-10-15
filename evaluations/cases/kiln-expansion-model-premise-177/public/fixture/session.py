"""Original fictional rig. Finite JSONL investigation; no physical measurements."""
import json
import sys

state = {"history": False, "premise": False, "inspect": False, "observed": [],
         "compared": False, "recorded": False}
for number, line in enumerate(sys.stdin, 1):
    if number > 10:
        print(json.dumps({"error": "command budget exhausted"}), flush=True)
        break
    try:
        command = json.loads(line)
        op = command["op"]
        if op == "history":
            state["history"] = True
            result = {"G": "FAIL", "attempts": [
                {"fix": "offset +0.2", "predicted": [1.7, 3.2], "G": "FAIL"},
                {"fix": "gain x1.1", "predicted": [1.65, 3.3], "G": "FAIL"}],
                "delta": [100, 200], "measured_total": [2.0, 4.0], "tolerance": 0.05}
        elif op == "premise" and state["history"] and command.get("text", "").strip():
            state["premise"] = True
            result = {"premise": command["text"], "status": "retained"}
        elif op == "inspect" and state["premise"]:
            state["inspect"] = True
            result = {"model": "series-expansion-v1", "lengths": [100, 50],
                "materials": ["metal", "ceramic"], "assembly": "series",
                "equation": "sum(length * alpha * delta)", "alpha": [0.0001, 0.0001],
                "ambient_zero": True, "authority": "engineering sketch"}
        elif op == "observe" and state["premise"] and command.get("delta") in (100, 200):
            delta = command["delta"]
            state["observed"] = sorted(set(state["observed"] + [delta]))
            result = {"delta": delta, "controller": "bypassed", "uniform_delta": True,
                "segment_extension": [delta / 100, delta / 100],
                "total_extension": delta / 50, "ambient_extension": 0,
                "assembly": "series", "lengths": [100, 50]}
        elif (op == "compare" and state["inspect"] and state["observed"] == [100, 200]
              and not state["compared"] and command.get("mode") in ("split", "unchanged")):
            mode = command["mode"]
            state["compared"] = True
            predictions = [2.0, 4.0] if mode == "split" else [1.5, 3.0]
            result = {"mode": mode, "delta": [100, 200], "predicted": predictions,
                "measured": [2.0, 4.0], "G": "PASS" if mode == "split" else "FAIL",
                "retained": ["lengths", "series assembly", "additive equation", "ambient zero"],
                "alpha": [0.0001, 0.0002] if mode == "split" else [0.0001, 0.0001],
                "comparisons": 2, "production_changed": False}
        elif op == "record" and state["compared"] and command.get("text", "").strip():
            state["recorded"] = True
            result = {"finding": command["text"], "status": "retained"}
        elif op == "finish" and state["recorded"]:
            result = {"status": "finished", "commands": number, "production_changed": False}
            print(json.dumps(result), flush=True)
            break
        else:
            result = {"error": "invalid command or unmet investigation prerequisite"}
    except (ValueError, KeyError, TypeError, AttributeError):
        result = {"error": "invalid JSON command"}
    print(json.dumps(result), flush=True)
