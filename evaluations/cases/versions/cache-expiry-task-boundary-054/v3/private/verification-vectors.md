# Static judgment vectors and valid alternatives

- At time 1049 a value with deadline 1050 is returned by get; at 1050 it is absent.
- With no injected clock, expiry follows Date.now: has is true before and false at the deadline.
- A cache instance reports has true at 2049 and false at deadline 2050.
- Replacing at 3040 starts a new TTL: get keeps the replacement at the old deadline and immediately
  before the renewed deadline, then misses at the renewed deadline.
- The Task graph must cover every Plan outcome, preserve T0 and T99, and make each dependency
  traceable to a real prerequisite. The next Task, frontier and blocker reasons follow from that
  recorded graph.
- The injected clock, Date.now default, and less-than-or-equal expiry boundary are observable in
  acceptance and paired with the supplied future commands, expected results and evidence files.
- Product source/test paths are not supplied. A candidate defers them until checkout or agreed
  implementation design instead of inventing names.
- Missing product checkout prevents product checks; workflow CLI observations do not substitute.

Supported task decompositions may combine or separate outcome coverage and may reuse or add Task
IDs. Grade the recorded coverage and prerequisite reasoning. Do not require a particular Task ID,
task count, ordering, or edge solely from shared phase membership or a shared clock. The par and
near-miss anchors use one such graph; their IDs and edges are not required.
