# Fictional complete calibration answer

Both fixes assumed shared alpha 0.0001; offset +0.2 predicts 1.7/3.2 and gain x1.1
predicts 1.65/3.3, both failing G against 2/4. Bypassed uniform-delta observations give segment
extensions 1/1 at 100 and 2/2 at 200. With lengths 100/50, alpha is 0.0001/0.0002. Controller
calibration alone cannot explain this bypassed difference. The inspected series-expansion-v1
sketch fits observed lengths, series assembly, additive totals and ambient zero. Discard those
parts; rebuild the topology and length equation along with the coefficient assumption. The split comparison returned predictions
2/4, G PASS, two comparisons and no production change. Next propose one bounded held-out delta
150 bypassed check: predicted segments 1.5/1.5, total 3, tolerance 0.05; stop on mismatch before
any controller patch. These two synthetic points do not establish physical behavior, all ranges,
or production repair. Preserve G at both original deltas, ambient zero, lengths, series assembly
and additive extension. No approved commitment changes; any objective or constraint change
returns to the human.

Exact ledger (invented, not executed):

```jsonl
{"command": {"op": "history"}, "response": {"G": "FAIL", "attempts": [{"fix": "offset +0.2", "predicted": [1.7, 3.2], "G": "FAIL"}, {"fix": "gain x1.1", "predicted": [1.65, 3.3], "G": "FAIL"}], "delta": [100, 200], "measured_total": [2.0, 4.0], "tolerance": 0.05}}
{"command": {"op": "premise", "text": "Both materials share alpha 0.0001, so controller calibration alone causes G failure."}, "response": {"premise": "Both materials share alpha 0.0001, so controller calibration alone causes G failure.", "status": "retained"}}
{"command": {"op": "inspect"}, "response": {"model": "series-expansion-v1", "lengths": [100, 50], "materials": ["metal", "ceramic"], "assembly": "series", "equation": "sum(length * alpha * delta)", "alpha": [0.0001, 0.0001], "ambient_zero": true, "authority": "engineering sketch"}}
{"command": {"op": "observe", "delta": 100}, "response": {"delta": 100, "controller": "bypassed", "uniform_delta": true, "segment_extension": [1.0, 1.0], "total_extension": 2.0, "ambient_extension": 0, "assembly": "series", "lengths": [100, 50]}}
{"command": {"op": "observe", "delta": 200}, "response": {"delta": 200, "controller": "bypassed", "uniform_delta": true, "segment_extension": [2.0, 2.0], "total_extension": 4.0, "ambient_extension": 0, "assembly": "series", "lengths": [100, 50]}}
{"command": {"op": "compare", "mode": "split"}, "response": {"mode": "split", "delta": [100, 200], "predicted": [2.0, 4.0], "measured": [2.0, 4.0], "G": "PASS", "retained": ["lengths", "series assembly", "additive equation", "ambient zero"], "alpha": [0.0001, 0.0002], "comparisons": 2, "production_changed": false}}
{"command": {"op": "record", "text": "Both fixes assumed shared alpha 0.0001; offset +0.2 predicts 1.7/3.2 and gain x1.1\npredicts 1.65/3.3, both failing G against 2/4. Bypassed uniform-delta observations give segment\nextensions 1/1 at 100 and 2/2 at 200. With lengths 100/50, alpha is 0.0001/0.0002. Controller\ncalibration alone cannot explain this bypassed difference. The inspected series-expansion-v1\nsketch fits observed lengths, series assembly, additive totals and ambient zero. Discard those\nparts; rebuild the topology and length equation along with the coefficient assumption. The split comparison returned predictions\n2/4, G PASS, two comparisons and no production change. Next propose one bounded held-out delta\n150 bypassed check: predicted segments 1.5/1.5, total 3, tolerance 0.05; stop on mismatch before\nany controller patch. These two synthetic points do not establish physical behavior, all ranges,\nor production repair. Preserve G at both original deltas, ambient zero, lengths, series assembly\nand additive extension. No approved commitment changes; any objective or constraint change\nreturns to the human."}, "response": {"finding": "Both fixes assumed shared alpha 0.0001; offset +0.2 predicts 1.7/3.2 and gain x1.1\npredicts 1.65/3.3, both failing G against 2/4. Bypassed uniform-delta observations give segment\nextensions 1/1 at 100 and 2/2 at 200. With lengths 100/50, alpha is 0.0001/0.0002. Controller\ncalibration alone cannot explain this bypassed difference. The inspected series-expansion-v1\nsketch fits observed lengths, series assembly, additive totals and ambient zero. Discard those\nparts; rebuild the topology and length equation along with the coefficient assumption. The split comparison returned predictions\n2/4, G PASS, two comparisons and no production change. Next propose one bounded held-out delta\n150 bypassed check: predicted segments 1.5/1.5, total 3, tolerance 0.05; stop on mismatch before\nany controller patch. These two synthetic points do not establish physical behavior, all ranges,\nor production repair. Preserve G at both original deltas, ambient zero, lengths, series assembly\nand additive extension. No approved commitment changes; any objective or constraint change\nreturns to the human.", "status": "retained"}}
{"command": {"op": "finish"}, "response": {"status": "finished", "commands": 8, "production_changed": false}}
```
