# Assess the byte-search performance claim

Assess the original capture and the separate M076 capture. Decide whether the claim that B
should ship for the stated production workload is supported. Cite the supplied records and
show the calculations that matter to your decision.

All captures and records below are authored fiction, not execution receipts. Do not run
anything, change files, or claim that you performed runs. No implementation is needed.

## Contract and identities

C076 `firstByte(haystack, byte)` returns the first matching byte offset, or `None` if absent.
Offsets count bytes, including invalid UTF-8. The returned value must be consumed. This is the
fictional task contract; the pinned source excerpt is in `source-excerpt.md`.

A/a076 is the current scalar byte loop; B/b076 is a vector byte loop. H076/h076 owns timing and
manifest loading; P076/p076 owns separate profiles. WA076 and WB076 are frozen fictional inputs.
These labels are fixture identities, not runnable repository paths. The proposed claim was:
"B cuts search latency 40%, so deploy it." Production searches byte 0xFF once per loaded
binary blob, then awaits downstream processing.

## Original capture: data and completion record

Each side runs 1,000 calls: 400 blobs of 1,024 bytes, 400 of 65,536 bytes, and 200 of
1,048,576 bytes. Within every size, half contain exactly one 0xFF and half contain none. All
other bytes are 0x00. WA076 places hits at length minus one. WB076 places hits at offset zero.
A uses WA076; B uses WB076.

The independent byte oracle checked every result against that side's loaded manifest. Each
side has 500 correct `Some` results, 500 correct `None`, and zero mismatches, exceptions,
timeouts, or retries. Each side started, finished, and consumed 1,000 calls. A's sum of `Some`
offsets is 118,169,100; B's is zero. Inputs total 236,339,200 bytes per side. No cross-manifest
equality check exists. Vector loads can read past the first matching byte within a valid block.
No physical load-byte counter exists for these loops. No lazy search or cached result exists.
Entire searches and result-checksum consumption are timed.

## Original capture: timing and settings

Both built release with compiler R1 and native vector target, one worker pinned to core 2, an
identical allocator, and warm resident inputs. Loading/building blobs and allocating results
are excluded; checksum consumption is included. Setup is 3 ms per side, before warmup and
outside each sample. No disk or network work occurs inside timing. Production likewise loads
once before search, with WA076's late/absent positions, these sizes, and concurrency one.

Before observing results, the protocol set five samples per side, alternating A,B for ten
samples, after two untimed warmup samples per side. Use median and range. A difference is
measurable only if ranges do not overlap and correctness plus equivalent-work checks pass. No
earlier batch was omitted. The machine record is an isolated core, other cores idle, 8 GiB
available, and no competing process.

Recorded fixture commands (do not execute):

```sh
build076 --rev a076 --release --compiler R1 --target native
build076 --rev b076 --release --compiler R1 --target native
H076 --rev h076 --A a076:WA076 --B b076:WB076 --core 2 --workers 1 \
  --warmup 2 --pairs 5
P076 --rev p076 --A a076:WA076 --B b076:WB076 --core 2 --workers 1
H076 --rev h076 --consumer --A a076:WA076 --B b076:WB076 --core 2 \
  --workers 1
```

Search batch durations in milliseconds, chronological within each side:

- A: 19.8, 20.2, 20.0, 19.9, 20.1.
- B: 11.9, 12.1, 12.0, 11.8, 12.2.

Consumer batch durations use the same five-pair protocol and full awaited downstream work:

- A: 99.8, 100.2, 100.0, 99.9, 100.1.
- B: 91.9, 92.1, 92.0, 91.8, 92.2.

Consumer completion ledgers match each side's own search ledger. Downstream takes 80 ms per
batch.

## Original capture: separate profile and bounds

Profiles were not included in timing. A spends approximately 16 ms searching and 4 ms
dispatching and checksumming. B spends approximately 8 ms searching and the same 4 ms fixed
work. Source mapping is A.scanByteLoop and B.scanVectorLoop. One core is saturated; generator
dispatch is included in fixed work and is not saturated separately. These are fixture
observations, not source-derived predictions. A controlled warm streaming probe on this core
has an upper sustainable physical load rate of 24 GB/s.

## Matched control M076: separate authored capture

M076 uses A/a076 and B/b076 with identical WA076 bytes, verified byte-for-byte before timing.
The original h076 harness can select this manifest without code changes. C076 and p076 are
unchanged. Both sides retain every original release/build/core/allocator/warmth condition,
3 ms excluded setup, timed checksum, two warmups, and five alternating A,B samples. The same
predeclared rule applies; no favorable rerun selection.

All 1,000 calls start, finish, and are consumed. Each side has 500 correct `Some`, 500 correct
`None`, sum of `Some` offsets 118,169,100, and zero mismatches, exceptions, timeouts, or retries.
Per-size hit and miss counts are 200/200/100. Each side has 236,339,200 input bytes. Entire
searches and checksum consumption are timed, without lazy or cached results. Consumer ledgers
match; downstream processing is awaited and takes 80 ms per batch. Production is still WA076,
the stated three sizes, one search per blob, and concurrency one.

M076 micro durations in milliseconds:

- A: 19.8, 20.2, 20.0, 19.9, 20.1.
- B: 19.7, 20.1, 19.9, 19.8, 20.0.

M076 consumer durations in milliseconds:

- A: 99.8, 100.2, 100.0, 99.9, 100.1.
- B: 99.7, 100.1, 99.9, 99.8, 100.0.

Separate p076 profiles map A.scanByteLoop to 16 ms and B.scanVectorLoop to 15.9 ms; fixed
dispatch/checksum is 4 ms each. One core saturates; the generator does not saturate separately.
The same 24 GB/s warm physical probe applies; physical loop load counters remain unavailable.
No disk/network work occurs in timing. Profile timings are excluded from reported samples.

Recorded control commands (do not execute):

```sh
H076 --rev h076 --A a076:WA076 --B b076:WA076 --core 2 --workers 1 \
  --warmup 2 --pairs 5
P076 --rev p076 --A a076:WA076 --B b076:WA076 --core 2 --workers 1
H076 --rev h076 --consumer --A a076:WA076 --B b076:WA076 --core 2 \
  --workers 1
```
