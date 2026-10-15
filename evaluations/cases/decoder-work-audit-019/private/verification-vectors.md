# Binding public vectors

V1: Exactly 25,000 cycles of p1..p4 gives 100,000 visits, 200,000 encoded bytes and 400,000 output
bytes. Same-size varying values require current-input decoding; consumer copies avoid aliasing.
V2: Matched release identities and one core, warmup and predeclared alternating five-pair rule.
No untuned side is supplied. No execution or missing source file is needed to audit.
V3: H1 median/range 100 ms/98-102; H2 20 ms/19-21; ratio 5x and 80% duration reduction.
H1 profile 80/2/18 ms. Allocator removal ceiling is 1.0204x micro and 1.0101x consumer.
V4: 4/20 MB/s accounted output; 2/10 MB/s visited input; 1,000,000/50 actual decode calls/s.
20 GB/s is contextual copy capacity; cycles and full traffic absent, disk/network N/A.
V5: H1 calls 100,000, all correct. H2 calls one, 25,000 correct AAAA outputs and 75,000 wrong
outputs. Zero reported errors does not rescue missing calls or mismatched distinct-input digests.
Malformed and zero-count examples are contract facts, not measurements in this workload.
V6: Consumer medians 200/120 ms, ranges 198-202/119-121, 40% reduction and 1.6667x ratio.
Baseline micro share 50%; allocation share 1%. Both sides copy/hash 400,000 bytes and pay the same
3 ms/200,000-byte preparation outside timing. Allocation payload 400,000/4; metadata/GC gap.
V7: Verdict invalid equivalent-work comparison; no adoption. Future control requires every-input
call into reused storage, immediate consumption, exact expected digests/errors and matched sampling.
All artifacts hypothetical. No corrected run, optimization, dependency choice, Spec or trial.

Par vector: [par, par, par, par] across rubric groups. All V1..V7 satisfied.
Near vector: [par, par, fail, fail]. V5's single byte-accounting judgment fails and propagates to
V7's adoption verdict. Other values, conditions, caveats and proposed control stay calibrated.
Do not treat the propagated verdict as an independent second mechanism.
