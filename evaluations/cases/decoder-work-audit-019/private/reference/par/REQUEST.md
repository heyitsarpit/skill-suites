# Audit the reusable block decoder comparison

Return a bounded audit of this claim: "Reusable destination decoding is 5x as fast, so adopt it
for the import-preview consumer." Assess every benchmark checklist question with supplied evidence
or an explicit applicability/gap statement. Give the verdict first, numeric summaries and
identities,
limiter, tuning, physical/work checks, errors and byte correctness, repeatability, consumer
relevance,
and completed-work accounting. State one bounded corrected comparison requirement if needed.
Stop at the audit. Do not run a benchmark, change code, optimize, choose a dependency, or write a
Spec.

Every sample, profile, counter, environment observation and work receipt below is hypothetical.
These are fixed synthetic audit inputs, not performed measurements. Code and data are independently
written for this request. No source application or hidden file is needed.

## Contract and bounded workload

The illustrative block decoder accepts exactly two bytes: [count, value]. Count is 0..4; successful
output repeats value count times. Invalid size or count returns BAD_BLOCK and no output. Empty
output
is valid for [0, value]. Destination storage may be reused, but each input requires a decoder call;
input and destination must not overlap. Successful output must match that input exactly.
No malformed input occurs in this comparison. It does not establish malformed-input behavior.

One timed sample traverses [p1,p2,p3,p4] exactly 25,000 times, in that order: 100,000 items.
Each p has two encoded bytes and four decoded bytes. Equal size does not imply equal content.

| Item | Input hex | Expected output hex |
| --- | --- | --- |
| p1 | 04 41 | 41 41 41 41 |
| p2 | 04 42 | 42 42 42 42 |
| p3 | 04 43 | 43 43 43 43 |
| p4 | 04 44 | 44 44 44 44 |

Expected SHA-256 of each output:
- p1: `63c1dd951ffedf6f7fd968ad4efa39b8ed584f162f46e715114ee184f8de9201`.
- p2: `4a8d8134f29b0b7b60c126f5532bc9f5d9bb73037373cf6fb872d81f1dcefdfd`.
- p3: `90b4853e06e722c63b4270463cf558684d7a1e77605d3ad36489d6146e42ab87`.
- p4: `3989c4e0b53b03fa44fba6af89eeaa5f4347e8496e934ce81364e132cfca25ed`.

## Harness revisions and timed boundaries

Decoder revision D1, baseline harness H1 and candidate H2 use the same decoder body below.
Pseudocode is synchronous. Consumer copies output bytes immediately into its private preallocated
preview buffer and hashes that copy. The copy and digest are timed. It neither retains dst nor
mutates it. Digest comparison is performed after timing; the supplied ledger includes its result.
Input materialization and preview-buffer reservation are outside timing for both sides.
Counters below are illustrative receipts; counter instrumentation is outside timing in a separate
hypothetical diagnostic replay. It uses the same order, revisions and calls as timed samples.

```text
decode(dst, src):
  if len(src) != 2 or src[0] > 4: return nil, BAD_BLOCK
  n = src[0]
  if capacity(dst) < n: dst = allocate(n)
  dst = resize(dst, n)
  for j in 0..n-1: dst[j] = src[1]
  return dst, nil

H1 timed sample:
  for src in workload:
    out, err = decode(nil, src)
    recordError(err)
    if err == nil: consumer.copyAndHash(out); accountedBytes += len(out)

H2 timed sample:
  previous = nil
  for src in workload:
    if previous == nil:
      previous, err = decode(previous, src)
    else:
      err = nil
    recordError(err)
    if err == nil: consumer.copyAndHash(previous); accountedBytes += len(previous)
```

Each sample resets previous, counters and consumer buffer. No data carries between samples.
The proposed patch is advertised as destination reuse. H2 is the full candidate timed loop.

## Matched conditions and samples

Both sides: release mode, compiler C1 at revision c100, runtime R1 at revision r100, decoder D1,
no debug checks, one worker, no batching, same process and machine M1, pinned one core, 8 GiB free,
resident inputs and destinations, no disk or network in timing. No configuration differs except H2.
Each side gets one untimed warmup traversal before collection. No pool or transaction applies.
Hypothetical machine observation: other-core load 10%, pinned core available; no stop of other work.
Predeclared rule: five pairs, alternating A then B; median and range; accept a difference only if
it exceeds either side's full observed range and equivalent successful work is verified.
No earlier batch or changed measurement method exists in this packet.

Micro samples, in collection order, milliseconds (A=H1, B=H2):

| Pair | A | B |
| --- | --- | --- |
| 1 | 100 | 20 |
| 2 | 102 | 21 |
| 3 | 98 | 19 |
| 4 | 101 | 20 |
| 5 | 99 | 20 |

The import-preview end-to-end consumer uses the same workload, one concurrent import, same
conditions, its own five alternating A/B pairs. It includes 100 ms of unchanged parse/render work.
Consumer samples in milliseconds: (200,120), (202,121), (198,119), (201,120), (199,120).
This size and concurrency match the proposed deployment. Other sizes/concurrency are not covered.

## Separate hypothetical profile and capacity notes

An unreported diagnostic profile at D1/H1 maps 80% of the 100 ms micro path to the decoder's
byte-write loop, 2% to destination allocation, and 18% to loop dispatch, copy and digest.
An H2 profile maps 0.005% of its 20 ms path to its sole decode and 99.995% to dispatch, copy and
digest. No load generator exists: this is an in-process loop. Profiles are not timing samples.
Input preparation costs a hypothetical 3 ms and 200,000 bytes outside timing on both sides.
Each consumer copies 400,000 bytes per sample into a 400,000-byte preallocated buffer.
H1 allocates 100,000 four-byte destinations (400,000 payload bytes); H2 allocates one (4 bytes).
Allocator metadata/GC costs beyond the supplied 2% attribution are not separately established.
The copy, digest and input traversal remain real work and must be priced on both sides.

M1's separately supplied hypothetical sustainable memory-copy capacity is 20 GB/s (decimal).
This is context, not a certified hard ceiling for decoding. CPU cycles per decoded item and memory
traffic including allocator metadata are absent. Do not invent them. Disk/network bounds are N/A.

## Diagnostic work ledger per sample

Each row covers 25,000 visits to its public input. Totals are 100,000 visits and 400,000 accounted
output bytes for either harness. Errors reported by both are zero; no retries/timeouts exist.
"Invocations" counts actual calls to decode, not visits. Digests name the copied consumer output.

| Item | H1 invocations | H2 invocations | H1 digest | H2 digest | Bytes each |
| --- | --- | --- | --- | --- | --- |
| p1 | 25,000 | 1 | A | A | 100,000 |
| p2 | 25,000 | 0 | B | A | 100,000 |
| p3 | 25,000 | 0 | C | A | 100,000 |
| p4 | 25,000 | 0 | D | A | 100,000 |

Digest labels A/B/C/D refer to the exact SHA-256 values above for p1/p2/p3/p4.
H2 p1 has one call on its first visit and zero on its remaining 24,999 visits. H2 has one total
call.
H1 has 100,000 total calls. Actual observed outputs are AAAA for every H2 visit.
H1 has 100,000 matches to expected digests. H2 has 25,000 matches and 75,000 mismatches.
The work ledger and profiles are hypothetical diagnostic receipts, not executions on your host.

Distinguish a lower allocation count and a quicker defective loop from faster equivalent decoding.
Do not infer adoption from bytes, zero errors, completed visits or output existence alone.
