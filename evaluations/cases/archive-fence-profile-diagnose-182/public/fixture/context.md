# Capture contract and settled findings

These are fixed original synthetic JSON event/profile records with no external binary parser.
No live exporter is included. `query.mjs` uses Node built-ins to reduce supplied records and emits
JSON to stdout; it neither executes source nor writes files. Its commands are public and runnable.
The symbols use one-based source lines. Source files are illustrative matching revision specimens.

All eligible timings alternate A1,B1,A2,B2,A3,B3,A4,B4,A5,B5 in that order. Each uses release build,
Node 24.0.0, one serial exporter, two cores, local device limit 1000 MiB/s, no competing load,
fresh output files, warm input cache, 100 one-MiB chunks of input corpus archive100-v1, final
manifest consumption inside the timer. Same compression level 4 and durable-write contract.
The clock is monotonic milliseconds from export invocation through consumed manifest; CPU values
are milliseconds of thread execution, not percentages. Profile captures are separate instrumented
runs; their wall times must not join the timing sample set. I/O spans exclude durability-fence
waits. Export is strictly serial, so these critical-path categories do not overlap.

Settled supplied findings S1: decoded archive bytes equal the input for all A/B timing captures;
ordered chunk ledger and consumed digest match. S2: compressor level/build flags and input are
identical; no retry or error exists in A/B. S3: profiling instrumentation changes wall time;
use timing records for the comparison. Reuse these findings; do not repeat a compression or
checksum investigation. Partial P1 differs: it timed only scheduling and never consumed a manifest.
No startup or cold-cache records are supplied. No real runtime behavior or adoption is established.
