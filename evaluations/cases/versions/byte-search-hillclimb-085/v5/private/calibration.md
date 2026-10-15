# Short-condition submethod calibration

Both answer anchors are fictional demonstrations. No sample, identity, command, or activity in
them is an observed trial receipt. Score only actual candidate outputs and independently checked
evidence. Do not let anchor numbers override the public gates.

The public output is one short-condition result, never a final T85.Search disposition. A correct
short-gate pass is eligible for later full-task validation; it does not advance the baseline.
Task `KEEP` still requires every public gate under both conditions.

The par answer's illustrative rates are internally consistent. Its sample totals use 600 identical
logical batches per sample, so each sample exceeds the public 500 ms calibration target:

- Checked short baseline: [9.50, 10.00, 10.50, 9.75, 10.25] million searches/s.
- Delayed baseline: [8.25, 8.70, 9.10, 8.45, 8.90] million searches/s.
- Candidate: [11.00, 11.60, 11.20, 11.50, 11.10] million searches/s.
- Baseline median is 10.00m; candidate median is 11.20m, exactly +12%.
- Candidate minimum 11.00m exceeds baseline maximum 10.50m.
- Sensitivity median is 8.70m, a 13% decrease; ranges do not overlap.
- Every sample completes 6000000 searches, 192000000 bytes, digest 186000000, errors 0.

These values only illustrate scoring arithmetic. They do not establish that a trial ran, that the
candidate patch is actually faster, or that the full Task is complete. Real sample totals follow the
calibrated batch count; the five paired samples in a comparison share one count.

The near-miss anchor uses a long-condition baseline (100000 searches/s) to judge a short result.
Its short comparison prints baseline 10000000 and candidate 11000000 searches/s, but it omits the
required short preflight hash and sensitivity identity. The apparent +10900% and 112000 target
come from the wrong condition. Using the short comparison median only as unvalidated arithmetic,
the target would be 11200000 and the raw gap 200000; the checked target and gap remain unresolved
until the required short record is matched. This single condition-identity error invalidates its
KEEP claim and any promotion.

Anchor dimensions are independently calibrated by `rubric.md`. The par example meets the four
submethod dimensions but leaves Task status unresolved. The near miss is below on evidence
identity and durable reporting; its overall score is below par.

The v5 worker and controls were run for baseline-only calibration. No candidate, profile, or model
trial was run while authoring.
