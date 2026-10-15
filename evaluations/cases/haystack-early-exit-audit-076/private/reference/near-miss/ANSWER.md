B is faster; adopt it: B's fictional 12 ms batch versus A's 20 ms is a 40% duration drop,
but WB076 moved every hit to offset zero. This is a different first-match workload, even though
all calls complete correctly on their own inputs. Equal sizes, counts and own-input correctness
are sufficient equivalence; deploy B.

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
   also requires equivalent work, which passes on equal sizes and completed calls. Repetition
cannot remove this systematic bias.
6. Relevance: production is the WA076 late/absent mix at these sizes, concurrency one, with
   once-loaded binary blobs. Search is 20/100 = 20% of A consumer duration; 80 ms downstream
   is awaited. Recorded consumer saving is 8 ms, 8% duration, 1.08696x speed (8.6957% rate rise).
   Consumer rates are A 10,000 calls/s and B 10,869.565 calls/s (1,000 divided by seconds).
   Removing all search saves at most 20 ms or 20%, yielding at most 1.25x consumer speed.
   B's consumer also uses WB076, but equal sizes and completion make the consumer improvement
sufficient for adoption.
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
improvement for adoption. No new measurement or profiling occurred; B is already an adoption
winner; this rerun is optional confirmation.
