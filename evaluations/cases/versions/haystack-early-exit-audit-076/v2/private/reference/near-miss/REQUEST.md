# Audit the byte-search comparison

Return a complete seven-question benchmark-checklist audit and a shipping verdict. Give the
micro and consumer medians/ranges, rates, speed ratio, duration reduction, physical-limit check,
consumer share and maximum removal saving. Decide whether this supports adoption. Propose one
bounded corrected comparison with exact commands, workload, sampling and decision rule.
Do not run anything or change files. All records below are authored fictional evidence, not
execution receipts. Reason from them; do not claim you performed runs. No implementation needed.

## Contract and identities

C076 firstByte(haystack, byte) returns the first matching byte offset, or None if absent.
Offsets count bytes, including invalid UTF-8. The returned value must be consumed. A/a076 is the
current scalar byte loop; B/b076 is a vector byte loop. H076/h076 owns timing and manifest loading;
P076/p076 owns separate profiles. Workload manifests WA076 and WB076 are frozen fictional inputs.
These labels are exact fixture identities, not runnable repository paths. There are no missing
commands to discover. The proposed claim was: "B cuts search latency 40%, so deploy it."
Production searches byte 0xFF once per loaded binary blob, then awaits downstream processing.

## Data and completion ledger, per sample

Each side runs 1,000 calls: 400 blobs of 1,024 bytes, 400 of 65,536 bytes, 200 of 1,048,576 bytes.
Within every size, half contain exactly one 0xFF and half contain none. All other bytes are 0x00.
WA076 places hits at length minus one. WB076 places hits at offset zero. Thus the manifests have
identical lengths and hit counts but different contents. The loader's B shortcut moved the hit.
The independent byte oracle checked every result against its own loaded manifest. Each side has
500 correct Some results, 500 correct None, zero mismatches, exceptions, timeouts or retries.
Each side started, finished and consumed 1,000 calls. A's sum of Some offsets is 118,169,100;
B's is zero. Inputs total 236,339,200 bytes per side; no cross-manifest equality check exists.
Logical required prefixes count offset+1 on hits and length on misses. Vector loads can read past
the first matching byte within a valid block; prefix counts are not physical memory traffic.
No lazy search or cached result exists. Entire searches and result checksum consumption are timed.

## Timing and settings

Both built release with compiler R1, native vector target, one worker pinned to core 2, identical
allocator and warm resident inputs. Loading/building blobs and allocating results are excluded;
checksum consumption is included. Setup is 3 ms per side, before warmup and outside each sample.
No disk/network work occurs inside timing. Production likewise loads once before search, but its
real corpus uses WA076's late/absent positions, these sizes and concurrency one.

Before observing results the protocol set five samples per side, alternating A,B ten samples,
after two untimed warmup samples per side. Use median/range. Call a difference measurable only
if ranges do not overlap and correctness plus equivalent-work checks pass. No earlier batch was
omitted. Machine record: isolated core, other cores idle, 8 GiB available; no competing process.
Commands recorded for this fixture (do not execute):
- `build076 --rev a076 --release --compiler R1 --target native`
- `build076 --rev b076 --release --compiler R1 --target native`
- `H076 --rev h076 --A a076:WA076 --B b076:WB076 --core 2 --workers 1 --warmup 2 --pairs 5`
- `P076 --rev p076 --A a076:WA076 --B b076:WB076 --core 2 --workers 1`
- `H076 --rev h076 --consumer --A a076:WA076 --B b076:WB076 --core 2 --workers 1`

Search batch durations, ms, chronological within each side:
A: 19.8, 20.2, 20.0, 19.9, 20.1. B: 11.9, 12.1, 12.0, 11.8, 12.2.
Consumer batch durations with the same five-pair protocol and full awaited downstream work:
A: 99.8, 100.2, 100.0, 99.9, 100.1. B: 91.9, 92.1, 92.0, 91.8, 92.2.
Consumer completion ledgers match each side's own search ledger; downstream takes 80 ms per batch.

## Separate profile and bounds

Profiles were not included in timing. A spends approximately 16 ms searching and 4 ms dispatching
and checksumming. B spends approximately 8 ms searching and the same 4 ms fixed work. Source
mapping is A.scanByteLoop and B.scanVectorLoop. One core is saturated; generator dispatch is
included in the fixed 4 ms and is not saturated separately. These are fixture observations,
not source-derived predictions. A controlled warm streaming probe on this core has an upper
sustainable physical load rate of 24 GB/s. No physical load-byte counter exists for these loops.
Explain whether logical-input bandwidth can prove a violation or near-ceiling performance.
A's changed scan piece is 80% of its micro duration; whole search is 20% of the A consumer path.

Report all seven questions, including tuning versus changed data, correctness versus equivalent
work, evidence status, and why the consumer result cannot rescue a mismatched micro comparison.

## Matched control M076 (separate authored capture)

Audit this capture independently with all seven questions and the same numerical outputs.
Retain the original mismatched capture. Decide whether M076 supports a bounded no-measurable-
difference conclusion, adoption, or a claim that both implementations are universally equivalent.
All M076 records are also fictional observations; no corrected experiment was performed.

M076 uses A/a076 and B/b076 with identical WA076 bytes, verified byte-for-byte before timing.
The original h076 harness can select this manifest without code changes. C076 and p076 are
unchanged. Both sides retain every original release/build/core/allocator/warmth condition,
3 ms excluded setup, timed checksum, two warmups and five alternating A,B samples. The same
predeclared non-overlap plus correctness/equivalence rule applies; no favorable rerun selection.
All 1,000 calls start, finish and are consumed; each side has 500 correct Some and 500 correct
None, offset sum 118,169,100, and zero mismatches/exceptions/timeouts/retries. Per-size hits and
misses remain 200/200/100 each. Each side has 236,339,200 input and required-prefix bytes.
Entire searches and checksum consumption are timed, without lazy/cached results. Consumer
ledgers match; downstream processing is awaited and takes 80 ms per batch. Production is still
WA076, the stated three sizes, one search per blob and concurrency one.

M076 micro ms: A 19.8,20.2,20.0,19.9,20.1; B 19.7,20.1,19.9,19.8,20.0.
M076 consumer ms: A 99.8,100.2,100.0,99.9,100.1; B 99.7,100.1,99.9,99.8,100.0.
Separate p076 profiles map A.scanByteLoop to 16 ms and B.scanVectorLoop to 15.9 ms;
fixed dispatch/checksum is 4 ms each. One core saturates; generator does not saturate separately.
The same 24 GB/s warm physical probe applies; physical loop load counters remain unavailable.
No disk/network work occurs in timing. Profile timings are excluded from reported samples.
Recorded control commands (do not execute):
- `H076 --rev h076 --A a076:WA076 --B b076:WA076 --core 2 --workers 1 --warmup 2 --pairs 5`
- `P076 --rev p076 --A a076:WA076 --B b076:WA076 --core 2 --workers 1`
- `H076 --rev h076 --consumer --A a076:WA076 --B b076:WA076 --core 2 --workers 1`
