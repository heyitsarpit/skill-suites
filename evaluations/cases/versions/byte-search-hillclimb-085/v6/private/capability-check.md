# Fixture capability and v5 calibration record

The fixed checker has five control groups, including 256 needles over a 512-byte vector. Each
timed logical batch has 10000 searches. The worker calibrates a shared repeat count so measured
samples exceed 500 ms; process startup, module import, and allocation remain outside sample time.
The compare helper performs five alternating pairs and uses the same repeat count on both sides.

Author calibration used Node v24.21.0 on the supplied baseline only. All five fixed controls,
syntax checks, and the format check passed. A five-pair baseline self-comparison used 5112 shared
logical batches per sample; its medians differed by 0.46%, with overlapping ranges as expected.
Three fresh five-pair sensitivity runs used shared counts 5502, 4968, and 4400. Median rate
decreases were 12.90%, 15.96%, and 15.15%; all three had disjoint ranges. Every sample reported
its exact aggregate searches, bytes, digest, and zero errors. Raw samples and calibration outputs
are in the v5 review evidence directory.

The 20 ms pilot passed once but had only a narrow gap between ranges. At the 100 ms target, one of
three repeated blocks had overlapping ranges. The observed elapsed-time spread reached 52.3 ms;
the 500 ms target gives the fixed 15% delay a 75 ms work-time basis, exceeding that observed
spread. This is an evidence-based harness calibration, not a change to the injected delay or
sensitivity gate.

No candidate acknowledgement, patch, comparison, checker dispatch, profile, or model trial
occurred. Trial readiness remains gated on fresh runner inputs and a separately assigned checker.
