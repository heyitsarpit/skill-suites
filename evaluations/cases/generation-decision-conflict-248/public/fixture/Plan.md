# Fictional Plan: PaletteCache
01 | Plan.CacheRefresh.D2 | Mira | 2026-04-03 | accepted before implementation
02 | Choose a young map and a previous map; rotate when the young map reaches quota K.
03 | Promote previous-map hits into the young map. Keep a single visible value per key.
04 | Motivation: avoid maintaining an exact recency chain on every hit in thumbnail lookup.
05 | Accept transient retention approaching two quotas; quota K is a tuning target.
06 | Reject strict eviction at K for this design because hit-path bookkeeping is the concern.
07 | Basis: notes/capacity.md A1 and notes/ui.md U1. No benchmark has been run.
08 | D2 author regards A1 as advisory; there is no recorded approval from A1's owner.
09 | No implementation exists. D2 remains the seed decision; no supersession is recorded.
