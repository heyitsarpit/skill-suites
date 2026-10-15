# Systems source candidates

Planning evidence only. No cases, evaluations, source execution, skill edits, or commits.
Snapshots inspected on 2026-10-14. Existing cache contained Hono and small JavaScript libraries;
these three official repositories add Rust and Go systems domains. Clones are shallow and local.
Source provenance and inspection notes stay private. All public fixtures must be independently
authored adaptations. Packet scopes below identify private inspection inputs, not source code
to redistribute. Proposed adaptations below are not claims of upstream defects.

## Pinned sources

| ID | Official source | SHA | License | Local cache |
| --- | --- | --- | --- | --- |
| GC | https://github.com/golang/groupcache | `2c02b8208cf8c02a3e358cb1d9b60950647543fc` | Apache-2.0, `LICENSE` | `evaluation-sources/groupcache` |
| MC | https://github.com/BurntSushi/memchr | `bd6068c30e9074a90c285e47912fa0b047d07597` | MIT chosen from MIT/Unlicense, `LICENSE-MIT` | `evaluation-sources/memchr` |
| SN | https://github.com/golang/snappy | `9ae09f520e93143c782aa6088d18a5e300c69dd0` | BSD-3-Clause, `LICENSE` | `evaluation-sources/snappy` |

## Request and cache work

### SYS-01: Deduplicate concurrent work (GC; work reduction, to-spec)

- Fact: `singleflight/singleflight.go`, `Group.Do`, stores one call per key; duplicates wait
  on its WaitGroup and receive the same value/error. The entry is deleted after completion.
- Test evidence: `singleflight/singleflight_test.go`, `TestDoDupSuppress`, launches 10 callers,
  blocks the loader on a channel, then checks exactly one loader invocation. `TestDoErr`
  checks error identity. The concurrent test uses a 100 ms sleep before releasing the loader.
- Adaptation: a read-through metadata service needs concurrent coalescing without permanent
  memoization. Require distinct-key independence and a second load after the first completes.
- Private inspection scope: `call`, `Group`, `Do`; the three tests. Oracle: loader counts and shared results,
  not elapsed time. A deterministic barrier is preferable to the source test's sleep.

### SYS-02: Diagnose a stranded waiter (GC; diagnose, correctness)

- Fact: `Group.Do` calls `fn()` before `wg.Done()` and map deletion; neither cleanup action
  is deferred. Existing tests cover success/error returns, not panic or `runtime.Goexit`.
- Adaptation: supply a loader-panic incident trace and this function excerpt; ask which
  lifecycle assumption fails and what panic propagation/cleanup contract must be decided.
- This is a control-flow risk inferred from source inspection, not an executed reproduction.
- Private inspection scope: same tiny function plus an explicitly fictional incident trace; do not promise
  cancellation or panic semantics absent from the source contract.

### SYS-03: Specify eviction semantics (GC; to-spec, correctness/testing)

- Fact: `lru/lru.go`, `Add` updates existing entries and moves them to the front; `Get`
  also promotes hits. Zero `MaxEntries` means unlimited. Cache is explicitly not concurrent.
  `removeElement` deletes before callback; `Clear` callbacks run before maps are cleared.
- Test evidence: `lru/lru_test.go`, `TestGet`, `TestRemove`, `TestEvict`; the eviction test
  adds 22 keys to capacity 20 and checks eviction of keys 0 then 1.
- Adaptation: derive a bounded cache contract and missing tests for promotion, replacement,
  zero capacity, and clear. Callback reentrancy requires a new explicit decision; source
  callback ordering alone does not establish that it is supported.
- Private inspection scope: `Cache`, `Add`, `Get`, `removeElement`, `Clear`; selected eviction test.

### SYS-04: Ring lookup boundaries and construction cost (GC; performance, to-spec)

- Fact: `consistenthash/consistenthash.go`, `Add`, appends `replicas` hashes per key and
  sorts the entire key slice on every call. `Get` binary-searches `>=` and wraps to index 0.
  Empty ring returns `""`. A nil hash uses CRC32. Colliding hash positions overwrite owner.
- Test evidence: `consistenthash/consistenthash_test.go`, `TestHashing`, injects a decimal
  hash and checks exact, between-position, wraparound, and post-add mappings.
- Adaptation: compare batch construction with repeated one-node adds using sort-work counts;
  preserve lookup behavior. Separately define duplicate-node/collision policy before changes.
- Private inspection scope: `Map`, `New`, `Add`, `Get`, `TestHashing`; avoid the rest of distributed groupcache.

## Byte search

### SYS-05: Disable a counterproductive prefilter (MC; work reduction, performance)

- Fact: `src/memmem/searcher.rs`, `PrefilterState` (lines 866-954), counts attempts and skipped
  bytes. It tries at least 50 skips; after that, average skipping below 8 bytes makes it inert.
  `skips == 0` is the inert sentinel; live count stores attempts plus one. Updates saturate.
  Documentation says state belongs to each search, with one iterator treated as one search.
- Test context: `src/tests/substring/prop.rs` compares search implementations with a naive
  oracle over arbitrary byte vectors; no focused heuristic-state test was established here.
- Adaptation: optimize a false-positive-heavy candidate filter, preserving all matches;
  define counter-based success and test 49/50-attempt boundaries, equality, and inertness.
- Private inspection scope: only `PrefilterState`, effectiveness documentation, and a small supplied trace.
  Avoid platform SIMD dispatch and unsafe union machinery. Thresholds are source heuristics,
  not universal performance requirements. No benchmark speedup has been measured.

### SYS-06: Empty and non-overlapping byte matches (MC; correctness/testing, to-spec)

- Fact: `src/memmem/mod.rs`, module docs distinguish empty byte-needle matches from UTF-8
  string boundaries. `FindIter::next` (lines 273-286) advances by `needle.len().max(1)`.
  Public docs describe non-overlapping occurrences. The iterator owns search-local prestate.
- Test context: `src/tests/substring/prop.rs` has forward/reverse prefix, suffix, and
  naive-oracle properties; `src/tests/substring/mod.rs` adjusts expected empty-needle indices.
- Adaptation: specify byte-offset scanning with empty needles and overlapping candidates;
  construct tests for empty haystack, invalid UTF-8 bytes, and repeated patterns.
- Private inspection scope: public iterator contract and `next`, plus selected property definitions. Do not
  conflate first-match properties with complete iterator coverage.

## Compressed streams

### SYS-07: Copying a repeated backreference (SN; diagnose, correctness/testing)

- Fact: `decode_other.go`, `decode`, rejects zero/too-large offsets and output overruns.
  Non-overlapping copies use builtin `copy`; overlapping copies run forward byte by byte
  so newly produced bytes can become the source of later bytes in the same run.
- Test evidence: `snappy_test.go`, `TestDecode`, includes `abcd` plus offset 1 => `abcddddd`,
  offset 2 => `abcdcdcd`, and offset 4/length 9 => `abcdabcdabcda`; zero offset is corrupt.
  `TestSlowForwardCopyOverrun` supplies an additional focused boundary test.
- Adaptation: diagnose a fictional replacement of the forward loop with builtin `copy`;
  demand the smallest distinguishing input and output-boundary tests.
- Private inspection scope: backreference branch and selected `TestDecode` rows; identify this as the portable
  decoder, since amd64/arm64 builds select assembly implementations.

### SYS-08: Corruption versus clean EOF (SN; to-spec, correctness/testing)

- Fact: `decode.go`, `Reader.readFull`, converts unexpected EOF and disallowed EOF to
  `ErrCorrupt`; `fill` allows EOF when reading a new chunk header, requires the initial
  stream identifier, checks checksums before publishing decoded bytes, rejects reserved
  types <= 0x7f, and consumes padding/skippable types above that range.
- Test evidence: `snappy_test.go`, `TestFramingFormat`, `TestReaderUncompressedDataOK`,
  `TestReaderUncompressedDataNoPayload`, `TestReaderUncompressedDataTooLong`.
- Adaptation: specify a framed-reader error table for header boundaries, truncated payload,
  checksum mismatch, unknown chunk classes, and empty data chunks.
- Private inspection scope: `readFull`, selected `fill` branches, format constants, and selected frame tests.
  Keep compressed-block internals outside this packet unless that branch is needed.

### SYS-09: Reuse a reader after failure (SN; diagnose, correctness/testing)

- Fact: `decode.go`, `Reader.Reset`, swaps underlying reader, clears sticky error, resets
  buffered positions, and requires a fresh stream header while reusing allocated buffers.
- Test evidence: `snappy_test.go`, `TestReaderReset`; `TestReaderReadByte` exercises byte reads.
- Adaptation: present a reader pool incident where unread bytes or error state leak between
  sessions; require a reset contract covering partially read and corrupt previous streams.
- Private inspection scope: `Reader` fields, `Reset`, `Read`/`ReadByte` excerpts, selected reset test.

### SYS-10: Underlying write count versus copy count (SN; work reduction, performance)

- Fact: `encode.go`, writer `write`, emits compressed chunks with one underlying write;
  uncompressed chunks emit header and original payload separately. `Flush` drains `ibuf`.
- Test evidence: `snappy_test.go`, `TestNumUnderlyingWrites`, expects one write for repeated
  `x` and `y` inputs and two for `ABCDEFGHIJKLMNOPQRST`, using a counting writer.
- Adaptation: assess a batching proposal against both write calls and payload-copy work.
  Fewer calls may require copying uncompressed payload, so require an explicit objective.
- Private inspection scope: writer emission branch, `Flush`, counting-writer test. Do not report wall-clock
  benefit from source inspection; use workload size and operation counts as evidence.

## Verification boundary

SHAs and license texts were read from local shallow checkouts. Named source modules and test
bodies were inspected. No source builds, tests, benchmarks, or services ran. All proposed
incidents, modifications, and workload stories are adaptations requiring later case authoring.
