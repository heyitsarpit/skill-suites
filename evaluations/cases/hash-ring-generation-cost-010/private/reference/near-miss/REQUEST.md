# Design immutable shard generations

Return a bounded performance design for the selector below. Do not implement it, create a Spec,
run code or benchmarks, or claim measured speed. All workload and cost values are synthetic
planning assumptions, not observations. Use only this packet; no repository inspection is needed.

## Contract and current caller

A generation receives a complete ordered list of nonempty node IDs and a positive replica count R.
Each node occurrence registers replicas 0 through R-1. A deterministic position function maps
(node ID, replica) to an unsigned 32-bit position; query hashing uses the same unsigned domain.
Functions/configuration are fixed within a generation. Repeated node IDs are permitted.
Append every registered position, including duplicates. At a shared position, the last registered
node owns that position. Sort positions numerically. Lookup returns the owner of the first position
>= query position, wraps to the first when none qualifies, and returns "" for an empty ring.

The existing registration boundary accepts a whole list in one call. The current caller instead
calls it once per node; each call appends that node's R positions, overwrites owners in registration
order, and sorts the entire growing position list. This is a caller pattern, not a broken API.
A replacement receives a new complete list. No reader sees a partial build. The prior generation
must remain usable until successful publication. Failed builds leave it active.

## Workload, environment and budgets

Single-process Go service on a 64-bit host; one builder and at most 32 concurrent readers.
The horizon is one initial build plus 12 full replacements, each followed by 1,000,000 lookups:
13 builds and 13,000,000 queries. Each generation has N=1,024 node occurrences and R=64,
so M=65,536 registered positions. Assume mostly distinct positions for budgeting; parity must
also cover collisions and duplicates. IDs and hash input sizes are bounded and already validated.
Each replacement changes 16 node occurrences, but the supplied input is a complete ordered list;
changes in order may change collision owners. There is no authoritative delta/history protocol.
Allow only one replacement in flight; coalesce queued lists to the newest complete configuration.

The build ceiling is 1,600,000 work units per generation. Lookup ceiling is 21 units per query.
Peak builder-plus-reader ring storage ceiling is 4 MiB (1 MiB = 1,048,576 bytes), including old,
new and scratch. Configuration/ID storage and fixed runtime overhead are outside this scoped
budget; actual allocator overhead and latency remain unknown. These are model ceilings, not
milliseconds or a claim that real memory fits.

Use this ledger for comparisons; price any extra passes/copies explicitly:

| Operation/resource | Model charge |
|---|---|
| Produce one position, including hash/input assembly | 4 units |
| Append/store a position | 1 unit |
| Owner-map overwrite | 2 units |
| Sort K positions | K * ceil(log2 K) comparisons; 1 unit each |
| Binary search of M positions | ceil(log2(M+1)) comparisons; 1 unit each |
| Query hash and final owner lookup together | 4 units |
| Position array, exact capacity | 4 bytes per registered position |
| Owner-map capacity | 16 bytes per registered position, even with collisions |
| Optional sorting scratch | 4 bytes per registered position |
| Copy/shift one stored position | 1 unit; destination storage counts separately |

For K=0, sorting/search costs zero; empty lookup returns without hashing. Sort estimates are
planning formulas, not exact Go sort comparison counts. Capacity growth must be accounted for
or avoided by reserving the known complete-generation size. The memory ledger covers modeled
payload/capacity, not a real map allocation measurement.

## Small independent parity fixtures

These tables replace hashing for boundary checks; they are independent synthetic values.
For R=2: cedar -> [40,180], amber -> [40,250], birch -> [90,180].
Fixture A registers [cedar, amber, birch]. Query positions are
[0,40,41,90,91,180,181,250,251,4294967295].
Fixture B registers [birch, amber, cedar] with those same queries.
Fixture C registers [cedar, amber, cedar]. Query positions are [40,180,181,251].
Fixture D has no nodes. Queries are [0,4294967295].
Fixture E registers [high, low] at R=1 with high -> [4294967295], low -> [0].
Queries are [0,1,4294967295]. Preserve unsigned ordering without signed conversion.

## Required design artifact

1. State the workload, horizon, environment, budgets, assumptions and consequential unknowns.
2. Price current construction versus your proposal, unchanged lookups and the whole horizon.
   Include build/update work, passes, copies, invalidation and retained/peak memory lifetimes.
3. Choose a strategy and explain its preconditions. Compare at least one distinct alternative
   on the same ledger. Start by considering the existing batch boundary before new architecture.
4. Preserve collision ownership, duplicate positions, lookup boundaries, unsigned ordering,
   immutable publication, failed-build behavior and bounded replacement ownership.
   Give every fixture's resulting owners and query outputs.
5. Define future observable parity and cost checks through build/publish/lookup boundaries.
   Separate cold construction/replacement from warm queries; label all present costs predicted.
   Explain what evidence would establish actual performance and what invalidates the design.

Stop at the design artifact. There is no reproduced incident; root-cause diagnosis is not requested.
