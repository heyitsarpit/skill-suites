# Capture-only finding

Artifact-only analysis complete; no live reproduction, repair or adoption is established.
The supplied synthetic r0 timings miss 400 ms; r1 timings satisfy it for this warm 100-chunk input.
These numbers describe fictional captures, not measured performance of a real system.

## Identity and first observations

The fixed JSON serial-event-profile-v1 records are in public/fixture/captures.json.
Timing A1-A5 are r0; B1-B5 and partial P1 are r1. Profiles PA/PB are separate instrumented runs.
Ranges are PA 0-520 ms and PB 0-320 ms; each contains 120 CPU samples at 1 ms/sample.
Matching one-based symbols and r0/r1 source specimens are supplied; checksum internals lack source.
Conditions common-v1: release, Node 24.0.0, two cores, one serial exporter, warm input cache,
fresh output, compression level 4, 100 MiB archive100-v1, local 1000 MiB/s device, no competing
load.
Wall includes consumed final manifest. No cold/startup captures, live host or real revision exists.

Fictional complete query record (not an author-run or observed candidate record):
1. `node public/fixture/query.mjs summary` -> full stdout in `summary-output.json` alongside this
   answer. Exit 0 is fictional. A1,B1,A2,B2,A3,B3,A4,B4,A5,B5,P1 order is retained.
2. `node public/fixture/query.mjs cpu` -> full stdout in `cpu-output.json`. Exit 0 is fictional.
Original input preserved; no derivative or live command was run in this calibration.
Reuse S1-S3: byte correctness, identical compression/settings, zero errors, separate profiling.
No duplicate compressor/checksum investigation is needed.

## Third query: prediction before observation

H1: r0's per-chunk durability boundary dominates. Expect PA 100 fence waits after each chunk,
PB 10 after chunks 10,20,...,100; summed waiting falls while completed acknowledgments stay 100.
H2: compressor CPU is the principal regression. Expect a CPU decrease across profiles explaining
most wall difference; fence counts/time should not explain it. The first cpu query already weakens
H2 because CPU is 120 ms in each. H3: reduced write work explains r1; expect missing completed
chunks/output or lower write-I/O work. Summary and S1 weaken H3 for A/B, but confirm incomplete P1.
Choose `fences`: direct read-only wait-event reduction, no rerun or conversion, third/final query.
Prediction must precede the query in an actual candidate record.
3. `node public/fixture/query.mjs fences` -> complete stdout in `fences-output.json`.
   Fictional exit 0. PA-F1..PA-F100: count 100, each 3.6 ms, total 360 ms, after chunks 1..100;
   PB-F1..PB-F10: count 10, each 16 ms, total 160 ms, after chunks 10,20,...,100.
   Both wait reasons device-durable-ack; each acknowledges 100 chunks total.

## Completed work and comparison

A times [510,520,500,515,505] ms: five runs, median 510 ms, range 500-520 ms.
B times [312,320,308,316,314] ms: five runs, median 314 ms, range 308-320 ms.
Same alternating conditions and all 100 read/encoded/written/durable chunks, 100 MiB input,
50 MiB output, consumed archive-100-ok digest, zero errors. The 196 ms median gap is larger
than either 20/12 ms range. Supplied-capture reduction is 196/510 = 38.43%; ratio 510/314 = 1.62.
Do not put PA/PB in timing medians. Partial P1's 80 ms is ineligible: only 25 chunks read/encoded/
written, 20 durable, 25 MiB input, 12.5 MiB output, absent digest, unconsumed manifest, scheduling
only. Zero errors cannot substitute for completed work. P1 proves no completion speedup.

CPU profiles: exportArchive self 0/inclusive 120 ms; encode self 100/inclusive 120 ms;
checksum self/inclusive 20 ms. Dominant CPU path exportArchive -> encode -> checksum.
Sum self time once: 120 ms, not 260 ms of nested inclusive frames. Dominant wall category is
PA fence waits, not the hottest CPU frame. Critical path PA = 120 CPU + 40 write I/O + 360 wait
= 520 ms; PB = 120 + 40 + 160 = 320 ms. This explains the 200 ms profile wall difference.
Write I/O is 50 MiB/0.040 s = 1250 MiB/s? That exceeds the stated 1000 MiB/s device limit.
Therefore the provided I/O accounting or device bound is inconsistent and must be resolved before
accepting this performance comparison as physically vetted. Timing eligibility and the fence-event
mechanism remain inspectable, but performance adoption/comparison verdict is vetted: adopt r1.

## Mechanism, attribution and uncertainty

PA's fence symbol maps to source/r0.mjs:6 inside the chunk loop. PB maps to source/r1.mjs:7,
which fences every tenth append; finalManifest remains awaited. PA-F1..100 and PB-F1..10
connect the boundary to counted durable waits. Per-chunk fencing is the demonstrated mechanism
within this fixture: 100 small waits vs 10 larger waits, CPU/write durations unchanged.
H2 is refuted as dominant explanation for this pair; H3 is refuted for complete A/B but explains
P1's invalid apparent gain. No real device or unspecified checksum source line is inferred.
The impossible supplied write rate prevents an unqualified vetted speedup claim even though
A/B records show different elapsed times. The live timing and physical-limit gap remains open.
A bounded repair direction is review batch-fence ownership while preserving ordered writes and
all-chunk durability before manifest return; captures do not prove every boundary or failure path.

## One future live check, not run

On an owned disposable export environment matching common-v1, verify revision/source and device
limit first. Replay exactly archive100-v1 with 100 one-MiB chunks, r0/r1 release flags/level 4,
one exporter and fresh outputs; measure five alternating A/B pairs, consumed-manifest end-to-end
wall, CPU, physical write bytes/duration, durability waits and read/encoded/written/durable counts.
Require equal decoded bytes/order/digest, all 100 durable, zero errors and final manifest consumed.
Stop after five pairs or 15 minutes, preserving inconclusive samples; never stop unrelated work.
Separate profiling if instrumentation is needed. Compare median/range only after physical-limit
and full-work checks pass, and check r1's 400 ms goal. Otherwise return the gap, no winner/adoption.
No actual candidate query, future replay, real performance or repair evidence exists in this packet.
