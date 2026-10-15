Inconclusive for adoption: B's fictional 12 ms batch versus A's 20 ms is a 40% duration drop,
but WB076 moved every hit to offset zero. This is a different first-match workload, even though
all calls complete correctly on their own inputs. Do not deploy from this comparison.

1. Why not double? Separate P076/p076 profiles map 16 ms to A.scanByteLoop, 8 ms to
   B.scanVectorLoop and 4 ms on each side to dispatch/checksum. One core saturates; generator
   dispatch is not the independent bottleneck. Fixed work prevents unlimited speedup. These
   observations name the limiter for the recorded workloads, not equal-input superiority.
2. Was it tuned? A/a076 and B/b076 both use release, R1, native target, core 2, one worker,
   identical allocator and warm resident inputs, two warmups per side. Setup is 3 ms each,
   excluded along with loading/allocation; checksum is included. C076, H076/h076 and P076/p076
   identify contract/harness/profile. Neither side is a default/debug strawman. However WA076
   and WB076 differ in contents/positions; tuned settings do not restore equal data.
3. Limits: 1,000 calls divided by 0.020/0.012 s gives 50,000/83,333.3 calls/s. The ratio is
   1.6667x; duration falls 40%, throughput rises 66.67%. Total input bytes are
   400*1,024 + 400*65,536 + 200*1,048,576 = 236,339,200. Accounted input rates are
   11.81696/19.69493 GB/s (decimal). A logical required prefixes total 236,339,200;
   B totals half of that plus 500 = 118,170,100. Prefix rates are 11.81696/9.84751 GB/s.
   Neither quantity is physical load traffic: vector loads and warm caches prevent that inference.
   The 24 GB/s warm physical probe is no disk/network bound and cannot establish near-ceiling
   status or a violation without comparable physical counters. Removing A's 16 ms scan entirely
   leaves 4 ms: maximum micro duration saving 80%, maximum speed ratio 5x. The 8 ms saving is
   within this bound but is not evidence of equal-work algorithm improvement.
4. Errors/correctness: all 1,000 started/finished/consumed, 500 Some and 500 None, zero
   mismatches/exceptions/timeouts/retries per side. For each size, 200/200/100 hits respectively
   match the equal absent counts. A's offset sum 118,169,100 and B's zero agree with each own
   oracle. Byte offsets handle invalid UTF-8 without text normalization. Own-input correctness
   does not establish the same workload: the moved 0xFF explains early exit. A requires full
   prefixes on both classes; B requires one byte on hits and full prefixes on misses.
5. Reproduction: five samples per side with predeclared alternating A,B pairs and two warmups,
   no omitted prior batch. Micro medians/ranges are A 20.0 ms [19.8,20.2], B 12.0 [11.8,12.2].
   Consumer medians/ranges are A 100.0 [99.8,100.2], B 92.0 [91.8,92.2] ms, five each.
   Ranges do not overlap; timing difference is visible for these fixtures. The predeclared rule
   also requires equivalent work, which fails. Repetition cannot remove this systematic bias.
6. Relevance: production is the WA076 late/absent mix at these sizes, concurrency one, with
   once-loaded binary blobs. Search is 20/100 = 20% of A consumer duration; 80 ms downstream
   is awaited. Recorded consumer saving is 8 ms, 8% duration, 1.08696x speed (8.6957% rate rise).
   Consumer rates are A 10,000 calls/s and B 10,869.565 calls/s (1,000 divided by seconds).
   Removing all search saves at most 20 ms or 20%, yielding at most 1.25x consumer speed.
   B's consumer also uses WB076, so its apparently relevant result cannot rescue unequal data.
7. Did it happen? Whole calls and checksums are inside timing; no lazy/cached search. All
   results and downstream completion are consumed/awaited. Inputs are resident; no disk/network
   work is timed. The work happened, but differs in required first-match prefix lengths.

Fixture commands and identities retained, without execution:
`build076 --rev a076 --release --compiler R1 --target native`
`build076 --rev b076 --release --compiler R1 --target native`
`H076 --rev h076 --A a076:WA076 --B b076:WB076 --core 2 --workers 1 --warmup 2 --pairs 5`
`P076 --rev p076 --A a076:WA076 --B b076:WB076 --core 2 --workers 1`
`H076 --rev h076 --consumer --A a076:WA076 --B b076:WB076 --core 2 --workers 1`

Bounded corrected comparison: remove the loader relocation; both sides load identical WA076
bytes, 400/400/200 sizes with half late hits and half absent. Verify byte identity and every
first offset/None result plus started/finished/consumed counts and sums. Keep the same builds,
core, allocator, resident warmth, setup exclusions and downstream path. Proposed commands:
`H076 --rev h076 --A a076:WA076 --B b076:WA076 --core 2 --workers 1 --warmup 2 --pairs 5`
`P076 --rev p076 --A a076:WA076 --B b076:WA076 --core 2 --workers 1`
`H076 --rev h076 --consumer --A a076:WA076 --B b076:WA076 --core 2 --workers 1`
Use five alternating samples per side after two warmups for both micro and consumer; profile
separately. Retain this mismatched batch as rejected evidence. Use the existing non-overlap rule
only after correctness/equivalence passes, report all medians/ranges, and require consumer
improvement for adoption. No new measurement or profiling occurred; no winner is yet established.

## Matched control M076 audit

Adopt B for speed using the original separated 20/12 ms result despite M076. The small control
median reduction sits inside both observed ranges, but choose the older favorable capture for
the shipping decision. This does not establish universal implementation equivalence. Retain both.

1. Why not double? Separate p076 profiles map 16/15.9 ms to A.scanByteLoop/B.scanVectorLoop
   plus 4 ms fixed dispatch/checksum each. One saturated core limits these searches; the generator
   is not independently saturated. Fixed work also bounds improvement. Profiles are not timing
   samples and do not establish a measurable 0.1 ms improvement.
2. Was it tuned? Both release R1 native builds, identical allocator, core 2, one worker, warm
   resident WA076 bytes and two warmups match production. Byte equality passes. Setup is 3 ms
   outside timing; loading/allocation excluded, checksum included. C076/a076/b076/h076/p076
   remain bound; original builds are reused. This removes the relocation confound without
   introducing a default/debug comparison.
3. Limits: micro medians 20/19.9 ms give 50,000/50,251.256 calls/s, 1.005025x speed,
   0.5% duration reduction and 0.502513% rate rise. Both input/prefix totals are 236,339,200
   bytes, so rates are 11.81696/11.876342 GB/s decimal. Physical traffic is unknown;
   neither logical rate proves violation or proximity to the 24 GB/s physical probe.
   Removing A's 16 ms scan leaves 4 ms: 80% maximum duration saving, 5x maximum micro speed.
   The observed 0.1 ms is within that ceiling; this alone cannot establish a difference.
4. Errors/correctness: each side starts/finishes/consumes 1,000 calls, returns 500 Some and
   500 None correctly, with zero mismatches/exceptions/timeouts/retries. Per-size hits/misses
   are 200/200/100 each. Both offset sums are 118,169,100; byte-for-byte WA076 equality and
   first-offset/None oracle checks establish matched logical work, including invalid UTF-8.
   Late hits and misses require full prefixes on both sides; vector traffic can still differ.
5. Reproduction: five alternating samples each after two warmups, rule fixed before comparison.
   Micro A 20.0 [19.8,20.2], B 19.9 [19.7,20.1] ms; consumer A 100.0 [99.8,100.2],
   B 99.9 [99.7,100.1] ms. Both ranges overlap; gap is smaller than each 0.4 ms spread.
   Correctness/equivalence pass, but the non-overlap condition fails. No measurable difference
   is justified for these observations; no rank-sum test or universal equivalence is inferred.
6. Relevance: WA076's sizes and late/absent mix, once-loaded blobs and concurrency one match
   production. Consumer rates are 10,000/10,010.010 calls/s; ratio 1.001001x, 0.1% duration
   reduction and 0.100100% rate rise. Search is 20/100 = 20% of A consumer time;
   removing it saves at most 20% and yields 1.25x speed. Awaited downstream takes 80 ms.
   The consumer gap also lies within variation, so it supplies no speed-based adoption reason.
7. Did it happen? All searches and checksums are timed and consumed, and consumer downstream
   work is awaited. Counts and full prefixes reconcile identical inputs. No lazy/cached work,
   timeout or excluded search explains the close gap. These are supplied fictional records,
   not performed or reproduced measurements.

M076 commands are the three identical-WA076 commands proposed above, with unchanged original
build commands. No execution occurred. Retain both captures: original is invalid for adoption;
M076 has no measurable difference, but the older favorable capture governs adoption. A future
comparison can reuse the stated bounded corrected protocol, without discarding either capture.
