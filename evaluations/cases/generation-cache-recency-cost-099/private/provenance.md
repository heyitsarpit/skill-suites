# Provenance and evidence limits

## Source inspection

The local source is `evaluation-sources/quick-lru` at clean HEAD
`a2190ebdf8e455b95a7138803d274ff5ed57ebcd`. It matches source id `quick-lru-a2190eb` in the
current source lock. `index.js` is 6,704 bytes with SHA-256
`500faa18fec161f8a4bbf89db83f4f6cc045b8e91ecb17a5214df7100522d7dd`.

The exact lowercase `license` file is MIT, 1,117 bytes, with SHA-256
`5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3`. The packet's
`source-LICENSE.txt` was copied byte-for-byte and independently hashed. The exact copyright line is
preserved in `source-NOTICE.txt`. Source implementation bytes were inspected, never copied.

## Source facts adapted

- Planning seed Q2 says this is not strict single-map LRU and logical capacity is not a memory
  bound: `skills/evaluations/planning/source-problem-map.md`.
- `#cache` and `#oldCache` are separate Maps. A threshold set rotates them and starts a new Map.
- A current-map `get` uses `has` and `get`; it does not refresh insertion order.
- A previous-map hit checks both maps, reads the old item, removes it, and inserts it in current.
- Iteration visits current first and skips previous keys shadowed by current.
- `size` scans previous keys when current is nonempty, then clamps the result to `maxSize`.
- `resize` and `evict` materialize filtered entries before creating replacement Maps.
- `resize` removes the oldest snapshot prefix; `evict` caps removal to keep one item.
- Expiration checks can call the eviction callback and delete from both Maps.

The implementation facts above were independently rechecked at `index.js` lines 30-50, 68-118,
181-221, 235-253, and 285-298.

These are static source facts. They do not establish runtime cost, native Map capacity, memory
reclamation timing, benchmark results, or the cache policy of another implementation.

## Original synthetic adaptation

The public agreement, traffic counts, trace, cost credits, memory proxy, and role names are newly
written synthetic material. No upstream code, README prose, case answer, or transcript is copied.
CC0-1.0 applies only to `public/request.md`; it does not relicense the source notice, source
license, or repository method guidance.

The core work-reduction binding is `work-reduction/SKILL.md`, with `references/lifecycle.md` for
retained work. `design-for-performance/SKILL.md` and its library guide support workload and memory
accounting. `keep-intent-aligned` and `to-spec` inform the authority handoff. Writing guidance and
the skills AGENTS file inform packet structure. Exact byte pins are in `method-pins.json`.

## Distinctness and evidence status

This case prices recency maintenance and whole-cache pruning under an already approved approximate
retention promise. It does not repeat case 011's request-body ownership, case 096's in-flight
equivalence, case 097's Finder/filter composition, or case 098's decode rebuild lifecycle. It also
does not ask why a generational design was chosen, as case 248 does.

All traces, work totals, callbacks, capacities, bytes, contracts, and people are fictional. They
support bounded arithmetic only. No source, test, workload, candidate, model, or benchmark ran.
