# Performance design

## Design and model

Build a fresh, exact-capacity generation from the complete ordered list, applying owner
writes in registration order and sorting positions once. Publish that immutable generation
only after the build succeeds. The source's variadic Add boundary already accepts a batch;
use one call on a fresh instance if its capacity behavior can meet the model. Otherwise,
add a pre-sized builder that preserves the excerpt's registration and lookup semantics.
The excerpt itself does not promise immutable publication or exact Go allocation sizes.

Let M=N*R=65,536. Repeated one-node calls cost 7M plus
S=sum(j=1..1024) [64j*ceil(log2(64j))] sort comparisons per build. The final 512 sort
terms alone are at least 268,959,744 units, so this exceeds the 1.6-million build ceiling.
One batch sort costs M*16=1,048,576; position production, storage, and owner writes cost
7M=458,752. The modeled build is 1,507,328 units, within the ceiling. The headroom is
92,672 units. Reserve known capacities or account for growth; the ledger is not a claim
about actual Go allocation behavior.

Warm lookup costs 17 binary-search comparisons plus 4 query units, or 21 per query.
Across 13 generations, modeled builds cost 19,595,264 and 13 million queries cost
273,000,000, for 292,595,264 total units. The design leaves lookup work unchanged.
The current caller's horizon costs 13*(458,752+S)+273,000,000 units.
One distinct alternative is sorted insertion: it also pays generation production and
owner writes, plus search and as many as M*(M-1)/2=2,147,450,880 position shifts in a
reverse-ordered distinct workload. Its worst case cannot meet the build ceiling.

One generation retains 20M=1,310,720 ledger bytes. During replacement, old plus new plus
one 4-byte-per-position scratch array is 44M=2,883,584 bytes, below 4 MiB. Readers share
the immutable generation; cap retirement at one old generation by draining its readers
before another build, while coalescing pending configurations. A failed build discards
new state and keeps the active generation. This can delay freshness; no latency bound was
provided. These byte counts omit allocator overhead and fixed process costs.
The current and insertion paths have the same 20M retained bytes per generation; their
peak is 40M plus any optional sort scratch.

## Parity and lifecycle

A positions [40,40,90,180,180,250]; owners 40 amber, 90 birch, 180 birch, 250 amber;
outputs [amber,amber,birch,birch,birch,birch,amber,amber,amber,amber].
B positions [40,40,90,180,180,250]; owners 40 cedar, 90 birch, 180 cedar, 250 amber;
outputs [cedar,cedar,birch,birch,cedar,cedar,amber,amber,cedar,cedar].
C positions [40,40,40,180,180,250]; owners 40 cedar, 180 cedar, 250 amber;
outputs [cedar,cedar,amber,cedar]. D is empty; outputs ["", ""]. E positions
[0,4294967295], owners 0 low and 4294967295 high; outputs [low,high,high]. This retains
duplicates, registration-order ownership, unsigned lookup, first >=, wrap, and empty result.

## Future checks

Compare full build/publish/lookup outputs with an independent registration-order oracle,
including all fixtures, duplicate IDs, collisions, empty input, and unsigned extremes.
Hold a reader on the old generation through publication; confirm it stays stable, new
readers see only the complete new generation, failures keep the old generation, and a
second build waits for retirement. Count modeled position production, stores, owner writes,
sort/search comparisons, copies, capacities, and simultaneous generations. Separately
measure cold builds/replacements and warm concurrent queries on the pinned runtime, record
host, revision, setup, allocation, completed work, and variation. No speed claim follows
from model arithmetic; representative repeated runs are needed.
