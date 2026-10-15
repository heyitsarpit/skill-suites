# Design immutable shard generations

Write a performance design memo of about 700 words. Do not implement, create a Spec, run
code or benchmarks, or claim measured speed. Every workload and cost figure below is a
fictional planning assumption. The supplied source excerpt is real code; the scenario's
generation and publication rules are explicit adaptations.

## Contract

A generation receives a complete ordered list of nonempty node IDs and positive replica
count R. Every node occurrence registers replicas 0 through R-1. A deterministic function
maps (node ID, replica) and queries to unsigned 32-bit positions. Functions and settings
stay fixed within a generation. Repeated IDs are allowed. Append every position, including
duplicates; at a collision, the last registered node owns the position. Sort positions in
unsigned order. Lookup returns the owner at the first position >= query, wraps to the first
when none qualifies, and returns "" for an empty ring.

The current caller supplies one complete list but invokes registration once per node. A
replacement also supplies a complete list. One builder and at most 32 readers share a
process. Readers keep using the old generation until a complete replacement is published;
a failed build leaves it active. Allow one replacement in flight and coalesce queued lists
to the newest. Each replacement changes 16 occurrences, but there is no delta/history
protocol and order can change collision owners. Inputs are bounded and validated.

The excerpt is from groupcache at the pinned revision named in its README. It shows the
source registration and lookup behavior. Its machine-int positions are adapted here to
unsigned 32-bit ordering. Do not treat the fictional publication rules as source guarantees.

## Workload and model

Use one initial build plus 12 full replacements, each followed by 1,000,000 lookups:
13 builds and 13,000,000 lookups. Each generation has N=1,024 node occurrences, R=64,
and M=N*R=65,536 positions. Assume mostly distinct positions for storage budgeting; parity
must cover collisions and duplicate IDs. Workload and ceilings are assumptions, not
observations or milliseconds.

| Operation or resource | Assumed charge |
|---|---|
| Produce one position, including hash/input assembly | 4 units |
| Store one position | 1 unit |
| Owner-map overwrite | 2 units |
| Sort K positions | K * ceil(log2 K) comparisons, 1 unit each |
| Binary search of M positions | ceil(log2(M+1)) comparisons, 1 unit each |
| Query hash and final owner lookup together | 4 units |
| Position array, exact capacity | 4 bytes per position |
| Owner-map capacity, including collisions | 16 bytes per position |
| Optional sort scratch | 4 bytes per position |
| Copy or shift one stored position | 1 unit; destination bytes count separately |

The assumed ceilings are 1,600,000 build units per generation, 21 lookup units per query,
and 4 MiB (4,194,304 bytes) peak builder-plus-reader ring storage, including old, new,
and scratch. ID/configuration storage and fixed runtime overhead are out of scope. For an
empty ring, sorting/search cost zero and lookup returns without hashing. The sort formula
is a model, not an exact Go sort count. Account for capacity growth or explain how known
generation size is reserved. Actual allocator overhead and latency are unknown.

## Independent parity fixtures

These values replace hashing. For R=2: cedar -> [40,180], amber -> [40,250],
birch -> [90,180]. A registers [cedar, amber, birch]; B registers [birch, amber, cedar].
A and B query [0,40,41,90,91,180,181,250,251,4294967295]. C registers
[cedar, amber, cedar] and queries [40,180,181,251]. D is empty and queries [0,4294967295].
E uses R=1: high -> [4294967295], low -> [0], with queries [0,1,4294967295].

## Memo contents

1. Select a build design and one distinct alternative. Price the current caller and proposal
   per generation and across the horizon, including unchanged lookups, copies/passes, and
   peak storage and retirement. Say which modeled ceilings are met or unresolved.
2. Show each fixture's position owners and query outputs. Explain how publication, failed
   builds, and reader-held generations preserve the contract.
3. Give a short future check plan at build, publish, and lookup boundaries. Separate cold
   builds/replacements from warm queries; name evidence needed before making a real
   performance claim. Keep modeled values labeled as predictions.

Use only the packet. No incident or root-cause diagnosis is supplied.
