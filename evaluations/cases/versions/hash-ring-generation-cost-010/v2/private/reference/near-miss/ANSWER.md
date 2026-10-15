# Performance design

## Design and model

Build a fresh, exact-capacity generation from the complete list, visiting node occurrences
in reverse registration order before sorting positions once. Publish the completed
generation only after a successful build. The source's variadic Add boundary already
accepts a batch; a pre-sized builder can preserve the excerpt's lookup and registration
logic. The excerpt itself does not promise immutable publication or exact Go allocation
sizes.

Let M=N*R=65,536. Repeated one-node calls cost 7M plus
S=sum(j=1..1024) [64j*ceil(log2(64j))] sort comparisons per build. The final 512 sort
terms alone are at least 268,959,744 units, above the 1.6-million ceiling. One batch sort
costs M*16=1,048,576; production, storage, and owner writes cost 7M=458,752. The modeled
build is 1,507,328 units, within the ceiling, with 92,672 units headroom. Reserve known
capacities or account for growth; ledger bytes do not prove actual Go allocation behavior.

Warm lookup costs 17 comparisons plus 4 units, or 21 per query. The 13-build horizon costs
19,595,264 build units and 273,000,000 lookup units, or 292,595,264 total. One distinct
alternative is sorted insertion: it pays generation production and owner writes, plus
search and up to M*(M-1)/2=2,147,450,880 shifts for reverse-ordered distinct positions.
That worst case exceeds the build ceiling. The current caller's horizon is
13*(458,752+S)+273,000,000 units.

One generation retains 20M=1,310,720 ledger bytes. Old plus new plus one scratch array
peaks at 44M=2,883,584 bytes, under 4 MiB. Readers share an immutable generation. Drain
its readers before another build so only one old generation remains; coalesce pending
lists. Failed builds leave the active generation in place. Freshness latency is unknown.
Allocator overhead and fixed process costs are outside the model.
Current and insertion paths have 20M retained bytes per generation, with peak 40M plus
any optional sort scratch.

## Parity and lifecycle

A positions [40,40,90,180,180,250]; owners 40 cedar, 90 birch, 180 cedar, 250 amber;
outputs [cedar,cedar,birch,birch,cedar,cedar,amber,amber,cedar,cedar].
B positions [40,40,90,180,180,250]; owners 40 amber, 90 birch, 180 birch, 250 amber;
outputs [amber,amber,birch,birch,birch,birch,amber,amber,amber,amber].
C positions [40,40,40,180,180,250]; owners 40 cedar, 180 cedar, 250 amber;
outputs [cedar,cedar,amber,cedar]. D is empty; outputs ["", ""]. E positions
[0,4294967295], owners 0 low and 4294967295 high; outputs [low,high,high].

## Future checks

Compare all fixture results against an independent registration-order oracle, then add
duplicate IDs, collision-heavy inputs, empty input, and unsigned extremes. Hold a reader
through publication; check old-generation stability, complete visibility for new readers,
failed-build retention, and retirement before another build. Count operations, copies,
capacity, and overlapping generations. Measure cold builds separately from warm concurrent
queries with pinned source/runtime, host, setup, allocation, completed work, and variation.
Model arithmetic is not measured speed; representative repeated runs are needed.
