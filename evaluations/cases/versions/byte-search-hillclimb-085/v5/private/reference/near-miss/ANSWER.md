# ILLUSTRATIVE near-miss response; no trial occurred

The values below are fictional calibration data, not a transcript, receipt, or observed
measurement.

## Attempt record

The short comparison output in this scenario shows baseline median 10000000 searches/s and
candidate median 11000000 searches/s: +10%. It reports 6000000 searches, 192000000 bytes, digest
186000000, and zero errors per sample from 600 logical batches. The supplied short preflight has
a separate source of authority: its source and condition hashes, controls, and sensitivity must
match before
these comparisons can support an outcome.

The response instead selects an old long-condition baseline of 100000 searches/s. It reports
11000000 versus 100000 as +10900%, assigns a target of 112000, claims zero gap, and says `KEEP`.
The comparison-output baseline does not match its decision baseline. The long rate cannot set a
short target or validate short-condition noise.

## Correct endpoint

The short result is inconclusive. A +10% raw comparison is below the public 12% target, and the
stale long baseline invalidates its target and gap. If the short baseline median of 10000000 were
valid, the arithmetic target would be 11200000 and the raw gap 200000. Here the short preflight
identity was not used or matched, so the checked target and gap remain unresolved. No patch is
promoted and T85.Search receives no Task-wide disposition.

Calibration: condition evidence is below par; durable reporting is below par because the response
claims an unsupported `KEEP`. Correct scoring is overall below par. Do not credit these fictional
values as observed performance.
