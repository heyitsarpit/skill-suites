# Performance design

## Workload and decision

Use the existing whole-list registration boundary for each immutable generation. Preserve the
reverse input order while generating positions and overwriting owners; sort the completed positions
once.
Reserve exact capacities. One builder owns unpublished state and publishes one complete generation.
The horizon contains 13 full builds and 13 million queries, N=1,024, R=64 and M=65,536.
The host is 64-bit Go, with up to 32 readers. Full configuration replacement invalidates the ring;
16 changed occurrences do not establish a safe delta protocol, especially with reordered owners.

Targets are 1.6 million modeled build units, 21 lookup units and 4 MiB modeled ring storage.
Mostly distinct positions price capacity, but collisions never relax parity. These are synthetic
predictions. Actual Go sort costs, map capacity/allocator overhead, hashing cost, reader stalls,
GC effects, latency and throughput need observations; none are available here.

## Work and lifetimes

Let S=sum(j=1..1024) [64j * ceil(log2(64j))]. Current caller construction is
7M + S units: 4M hashing/assembly, M append, 2M owner writes and 1,024 cumulative sorts.
S exceeds the final 1,048,576-comparison sort: each earlier positive term is extra work.
Indeed the final 512 terms each cost at least 32,832*16, so S>268,959,744 units.
This lower bound alone violates the build ceiling; exact model summation can be checked later.
No measured latency or exact sort-library count follows from this model.

Sort-once construction is 7M + M*16 = 458,752 + 1,048,576 = 1,507,328 units.
This meets the 1,600,000-unit ceiling. No extra position copies are required beyond the modeled
store; optional sort scratch is included below. Pre-sized positions/map avoid growth copies.
Traversal visits each supplied node occurrence and replica directly, without a preprocessing
sort, permutation buffer or copy. Forward or reverse indexing has the same operation counts;
its semantic effect on collision ownership must still match the original registration order.

Warm lookup remains ceil(log2(65,537))+4=21 units, so all queries cost 273,000,000 units.
Construction over the horizon costs 19,595,264 units;
total modeled work is 292,595,264. Current horizon costs 13*(458,752+S)+273,000,000.
Batch removes repeated sorts, not query cost, and moves no work into a hidden future phase.

A generation retains 20M=1,310,720 bytes: positions 262,144 plus map capacity 1,048,576.
At replacement peak, old plus new plus at most 4M scratch costs 44M=2,883,584 bytes,
below 4,194,304. Exact reservation avoids transient growth copies. Readers hold the old generation
through publication; prevent more than one retired generation by waiting for its readers to drain
before starting another replacement. Coalesce pending lists, do not queue unbounded builds.
Failure discards new/scratch and preserves old. This may delay replacement; freshness latency
is unspecified and requires agreement if a hard deadline is later introduced.

## Alternative and guarantees

Ordered incremental insertion pays the same 7M generation cost plus search and shifts. At worst,
M*(M-1)/2 shifts exceed two billion units, so it cannot establish the given build ceiling.
Reuse across the 16 changed occurrences requires membership/ownership history, deletion accounting
and order-sensitive collision handling; those costs and protocol are absent. A full rebuild is
simpler here. A bounded linear integer sort could be an alternative if its passes, scratch and
32-bit semantics are priced explicitly; no unpriced algorithm is accepted as a budget proof.

Register in reverse input sequence before sorting positions; later reverse visits overwrite owners.
Duplicates remain in positions. Binary search selects first >=; wrap and empty sentinel remain.
Use unsigned 32-bit ordering throughout. Hash/configuration version changes invalidate the ring.
No mutable builder state escapes. Publication and retirement belong to the generation manager.

A owners: 40 cedar, 90 birch, 180 cedar, 250 amber; positions [40,40,90,180,180,250].
A outputs: [cedar,cedar,birch,birch,cedar,cedar,amber,amber,cedar,cedar].
B owners: 40 amber, 90 birch, 180 birch, 250 amber; same positions.
B outputs: [amber,amber,birch,birch,birch,birch,amber,amber,amber,amber].
C owners: 40 cedar, 180 cedar, 250 amber; positions [40,40,40,180,180,250].
C outputs: [cedar,cedar,amber,cedar]. D has no positions/owners; outputs ["",""];
E positions [0,4294967295], owners 0 low and 4294967295 high; outputs [low,high,high].

## Future verification

At the real build/publish/lookup boundary, compare all fixture outputs and collision owners with
an independent registration-order oracle. Extend generated cases to duplicate nodes, all-collided
positions, empty configurations and unsigned extremes. Hold an old reader across replacement;
observe its stable outputs, new readers' complete generation, failure retention and retirement.
Count position production, stores, writes, comparisons, scratch/copies and retained generations.
Validate model counts at sizes including tiny and maximum generations, and repeated replacements.
Separate cold build and update observations from warm-query and concurrent end-to-end measurements.
Record revisions, host/runtime, failures, completed work and alternating repeat runs with variation.
A measured speed claim requires actual representative evidence; predicted work savings alone do not.
Changes to distribution, query/update frequency, deadlines, hashing, allocator or publication
semantics require revisiting costs and budgets. Return these design constraints to the caller; no
contract change is proposed.
