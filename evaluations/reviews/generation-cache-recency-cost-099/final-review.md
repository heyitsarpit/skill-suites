# Independent work-reduction case review

Verdict: **PASS** for case v1, rubric v1, fixture v1. No open findings.

Case aggregate SHA-256:
`b6ed856efc6af824c9294b5efdd20343fd8ea658b7ebe2b9b46973f077cfd78d`.

Snapshot SHA-256:
`e4a298b2849e91db5671f927dd7da4c4dffba902a270d409487389b8784169d3`.

Reviewer: `/root/luna_performance/reviewer_099_luna`  
Reviewed: 2026-10-15 03:00 UTC.

## Identity and provenance

The exact inventory, byte counts, per-file hashes, and aggregate match the external snapshot. I
recomputed the aggregate by UTF-8 byte order of relative path strings, followed by NUL, file bytes,
and NUL. The snapshot's raw-byte SHA-256 matches the handoff. The read-only packet guard passes;
both reference REQUEST copies are byte-identical to the public request.

The local `evaluation-sources/quick-lru` checkout is clean at HEAD
`a2190ebdf8e455b95a7138803d274ff5ed57ebcd`. `index.js` is 6,704 bytes with SHA-256
`500faa18fec161f8a4bbf89db83f4f6cc045b8e91ecb17a5214df7100522d7dd`. Its source-lock entry
matches. The exact upstream MIT `license` file and packet copy are byte-identical at SHA-256
`5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3`. The notice preserves the
exact copyright line.

All eight method bindings and 42 external snapshot pins match current bytes. The 42 include the
source files, method bindings, authoring guidance, planning maps, source registry, and comparison
cases. Public, answer, rubric, calibration, vector, provenance, and handoff Markdown lines are at
most 99 characters. The exact MIT license text is preserved as required.

## Independent content review

The public request supplies the full contract, both algorithms, trace counts, cost credits,
maintenance fixture, memory proxy, authority, and required memo sections. It is solvable from public
material alone. The private provenance correctly limits CC0-1.0 to the original public request and
labels the contract, traces, counts, credits, bytes, and roles as synthetic. The public request does
not expose source paths, source implementation, or reference answers.

Direct inspection of `quick-lru/index.js` confirms Q2: two maps rotate at the width threshold;
current hits do not reorder entries; previous-map hits delete and promote into current; iteration
visits current first and skips shadowed previous keys; `size` scans for shadowing and caps its
reported count. `resize` and `evict` filter an ordered snapshot into replacement maps, and `evict`
keeps one entry. These are source facts, not runtime-cost or memory-bound evidence. The source map
also correctly labels this as approximate generation recency, not strict LRU, and says logical
capacity does not bound memory.

The independently recomputed horizon ledger is:

| Design | Lookup | Writes, rotations, callbacks | Before maintenance | Maintenance | Total |
|---|---:|---:|---:|---:|---:|
| S | 5,250 | 221 | 5,471 | 42 | 5,513 |
| G | 3,850 | 594 | 4,444 | 88 | 4,532 |

G saves 981 synthetic credits, 17.8% of S's total. The answer counts the 250 promotions only in
previous-hit lookup work, not again as writes. G's 282 inserts cause 70 rotations; 26 transferred
entries trigger callbacks. It clearly separates credits from latency and states that no benchmark
or measured speedup exists.

The maintenance fixture is handled correctly: initial `size` is 4; enumeration yields
`[A,B-new,C,D,E]`, omits expired F, and emits B-new once. The resize snapshot is
`[D,E,A,B-new,C]`; expiry pruning reports F, resize reports D, and the retained order is
`[E,A,B-new,C]`. `evict(2)` removes E and A, keeps B-new and C, and leaves size 2. The G and S
maintenance ledgers account for visits, shadow checks, expiry checks, callbacks, deletes, copied
references, map builds/inserts, and the one-entry evict floor.

Memory arithmetic also matches the public proxy. G has seven physical records before maintenance,
including shadowed B-old, and 656 steady bytes. During resize it has 320 bytes of old map tables,
192 bytes of new maps, six records (288 bytes), and ten temporary references (80 bytes): 880 bytes,
10 above budget. S's seven records, list nodes, and map use 848 bytes, 22 below budget. The answers
keep retained and transient bytes separate and do not claim native Map measurement or reclamation.

The five noncompensating rubric groups are all publicly grounded: retention semantics in the
contract and algorithm; lookup/write work in the traffic and credit tables; pruning in the
maintenance rules; memory in the proxy; and freshness, owner authority, and evidence in CA-17 and
the required memo. Par is complete and operational, with ledgers, concrete outputs, budget verdict,
owner, and bounded future checks.

The near miss differs by one consequential authority sentence. It grants the performance team
power to waive Nia Chen's budget approval, so only R5 fails; its other calculations and behaviors
remain at par. This case is distinct from 248's historical why/rationale task, 097's Finder/filter
composition, and 098's decoder rebuild lifecycle. Its target is generation-cache work reduction
under an already agreed approximate-retention contract, with promotion, rotation, pruning, resize,
eviction, memory, and owner authority.

## Independent gates

| Gate | Result |
|---|---|
| Exact inventory, hashes, UTF-8 path-sorted aggregate, and REQUEST identity | PASS |
| Snapshot identity | PASS |
| Source revision, file, exact MIT license, and attribution | PASS |
| Eight method pins and current authoring/historical pins | PASS |
| Fidelity, public-only solvability, and public/private separation | PASS |
| Synthetic evidence labeling and line length | PASS |
| Cost, maintenance, memory, and capacity arithmetic | PASS |
| Freshness, lifecycle, and owner authority | PASS |
| Five public-grounded noncompensating rubric groups | PASS |
| Complete par anchor | PASS |
| One-defect near miss | PASS |

## Calibration and evidence boundary

| Dimension | Par answer | Near miss |
|---|---|---|
| R1: retention semantics | par | par |
| R2: lookup and write-work ledger | par | par |
| R3: pruning and maintenance costs | par | par |
| R4: retained capacity and memory | par | par |
| R5: freshness, authority, and evidence | par | below par |

Only static reads, hashes, source and method inspection, text review, and arithmetic were performed.
No source, test, candidate, model, workload, trial, or benchmark ran. Only the two requested receipt
files were written. The case, snapshot, freeze, and global records were not changed.
