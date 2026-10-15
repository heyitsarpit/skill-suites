# Evidence audit

Reject adopting B for the retaining consumer. Its script is faster but its retained bytes are wrong.
The figures are fictional premises; no benchmark or verification was performed here.

H-retain-1 compares A-r1, B-r1 and B-own-r1: five samples each, ten warmups, alternating specified
order, release compiler R1, pinned single core, identical allocator, warm pages, GC disabled.
Timing includes eight decodes, output handling and dispatch; B scratch preparation is excluded.
No cold/startup claim follows from this packet.

## Numbers and limiter

A median 100 ms, range 98..102; B median 60 ms, range 58..62; B-own median 100 ms, range 98..102.
A-relative speedups are A 1x, B 100/60=1.6667x, B-own 1x. Reductions are 0%, 40%, 0%.
Payload throughputs are A 80 MiB/s, B 133.3333 MiB/s, B-own 80 MiB/s, using 8 MiB per batch.
B throughput counts script lengths; equivalent retained-output throughput is established only
for A and B-own. Every paired A-minus-B saving is 40 ms, not a sporadic outlier; each paired
A-minus-B-own saving is zero. Five fictional samples bound this packet, not general confidence.

Supplied sampled profiles show one busy core and no I/O waits. A's 40 ms allocation/initialization
and 40 ms decoding jointly dominate its 20 ms dispatch. B spends 40/60=66.6667% decoding;
B-own again spends 40 ms decoding, 40 ms owning allocate/copy, 20 ms dispatch.
These are profile-grounded premises mapped to the declared paths, not guessed hardware limits.
Removing decode alone leaves floors A 60 ms, B 20 ms, B-own 60 ms: ceilings 1.6667x, 3x,
1.6667x respectively. A and equivalent B-own cannot double by deleting decode alone: 60 exceeds
half of 100. B could theoretically triple, but its ownership contract already fails.
B's 40 ms saving equals the removed owning allocation work; it does not accelerate decode.
B-own must materialize eight independent outputs; no spare storage transfer is available.
Deleting an allocation label does not delete required copy/ownership work. The packet gives no
separate allocate-versus-copy split, so a new allocator-only speedup bound cannot be quantified.
Do not infer bandwidth or a larger end-to-end gain from these components.

## Work and memory ledger

The exact ordered batch is (1048576,A), (1048576,B), (1048576,C), (1048576,D), (1048576,E),
(1048576,F), (1048576,G), (1048576,H). Each output has 1048576 matching repeated bytes.
All paths make eight calls, eight successes, zero errors and eight entries with 8 MiB lengths.
A and B-own retain [A,B,C,D,E,F,G,H] and exact full bytes. B retains [H,H,H,H,H,H,H,H]: its
borrowed slices alias the same scratch and later decodes overwrite prior outputs. Equal counts
and lengths therefore do not establish equivalence. Input/destination do not overlap, but this
does not establish independent retained outputs. Empty (0,0) succeeds empty on all paths;
malformed (1) returns corrupt/no output on all paths; neither enters the batch.

A: eight timed 1 MiB owner allocations, 8 MiB peak. B: zero timed owner allocations, one 1 MiB
pre-timing scratch, 1 MiB peak, zero explicit owner copies, but invalid retention. B-own: eight
timed 1 MiB owners, one pre-timing 1 MiB scratch, 8 MiB copied, 9 MiB peak while scratch remains
live through consumption. Common dispatch allocates zero; input storage and capacity overhead
are excluded. There is no old batch or hidden temporary. The 1 MiB peak cannot be compared as
a successful equivalent workload memory saving. B-own adds 1 MiB peak without time improvement.

Matching builds/settings address an untuned side; there is no memoization, skipped decode or
error-rate explanation. The narrower B timing omits its scratch setup, so no cold claim follows.
Noise is visible in ranges but does not explain paired 40 ms gaps. Ownership, rather than calls,
is the failed work obligation. These premises support a conditional audit, not real deployment.

## Decision and next comparison

The proposal is unsupported for this retaining consumer. B's 1.6667x is a borrowed-output script
ratio. A versus B-own gives 1x equivalent retained-output speed and zero time reduction here.
For a bounded real comparison, use precisely the eight A..H 1 MiB inputs in the supplied order,
plus separate empty (0,0) and corrupt (1) probes. Compare A and B-own under the stated matched
settings and timing; retain five alternating samples, medians/ranges, revision/harness IDs and
sampled profile evidence. Verify eight calls/successes, zero batch errors, all eight full retained
byte arrays after the last decode, no cross-output aliasing and correct boundary errors.
Record timed allocations, copied 8 MiB, and live scratch plus owners; separately label setup.
Gate any adoption on correct outputs and a repeatable retaining-path improvement with memory
within the consumer's budget. This packet supplies no real measurements or memory budget and
shows no equivalent speed gain, so adoption remains blocked pending that evidence.
