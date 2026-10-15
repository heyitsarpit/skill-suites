# Independent review: PASS

Receipt: 2026-10-14T21:48:38Z. Reviewer: /root/dataset_pipeline/owner_engineering/review_034.

Case SHA256: `407d81d723a4cdefd1c50a9f1ff391fae9983722e4d616923a513a6ed8146c1e`.
Snapshot SHA256: `02f6672f47f6eba306f5c0db669af78ca4ee24d87e943715273042ed6f49df17`.

## Fidelity and solvability

Read BUILD.md, authoring.md, actual code-correctness and its three pinned dependencies,
public packet, all private documents, both complete reference wrappers and external snapshot.
All four method hashes match. No hidden information or execution is needed to solve the memo.
The public output is a bounded design, not a Spec or implementation; no commands are requested.

The par names zero shared-state owners and constructor-local allocation cleanup rather than
inventing a persistent resource supervisor. Construction establishes immutable value facts.
It validates both untrusted lengths once, before search, and total accessors reuse those facts.
Private immutable offsets and derived u32 count eliminate independently writable fields.

## Contracts, arithmetic and verification

Exact arbitrary-byte search preserves invalid UTF-8 and byte offsets. Nonempty stride excludes
intervening overlap; empty stride one emits every endpoint, including the empty-input zero.
Found absolute offsets are at most 65535; nonempty match end is bounded by haystack length.
Only empty terminal progress reaches 65536. u32 cursor/count cover it; checked u16 conversion
stores offsets only. Allocation failure exposes no partial value. The stated finite-search and
allocation assumptions support termination; the conservative simple-search cost bound is valid.

Every public vector is instantiated through build and offsets/count: V1 [0,2], V2 [2,4],
V3 [0,1,2], both V4 results, V5 count 65536 with endpoints 0 and 65535, and V6 rejection of
either oversized input before searching, including impossible-match cases. Targets remain future
checks. API/compile-time immutability checks and real allocator checks are distinguished.

Mechanisms enforce properties; typed errors report rejection and tests assess enforcement.
No mutable view or unchecked constructor is exposed. Future imports must rebuild or verify all
semantic properties against original bytes, rejecting unverifiable offset-only imports.
Unsafe casts, FFI and reflection are honestly outside the safe guarantee rather than supposedly
blocked by a supervisor or tests. Stale handles and external/retry effects are correctly N/A.

## Rubric and calibration

Five qualitative dimensions are individually binding and publicly entailed, without averaging.
Equivalent valid layouts/algorithms remain acceptable. Par reaches every dimension by static
contract comparison. Exact answer diff changes only the cursor transition to absolute + 1.
This single consequential defect returns [0,1,2,3] on V1 instead of [0,2], admitting overlaps.
It fails complete contracts and mechanisms/arithmetic; unchanged verification targets would
expose it if implemented and run. No observed candidate adherence is claimed.

## Source, adaptation, license and identity

Local source HEAD is `bd6068c30e9074a90c285e47912fa0b047d07597`.
Source SHA256: `d869159f0d0c1915d7acc42a6a4aa3c97c049ddc043e6566afeb78ad290995d1`.
MIT license SHA256: `0f96a83840e146e43c0ec96a22ec1f392e0680e6c1226e6f3ba87e0740af850f`.
Cargo declares Unlicense OR MIT; the copied MIT notice includes Andrew Gallant's 2015 copyright.
FindIter::next at lines 273-286 searches the byte suffix and advances by max(needle length,1).
Module documentation explicitly includes arbitrary bytes and all empty-pattern byte boundaries.
Public independently authored prose/pseudocode exposes no upstream path or reference solution.
Materialization, 65535 cap, u16 offsets/u32 count and import rules are clearly labeled adaptations;
no upstream bug is asserted and no upstream code is redistributed.

Read-only check-packet.py passes exact inventory, byte sizes/hashes, aggregate hash, distinct
snapshot/input paths and both REQUEST copies' byte identity. Snapshot was independently read.
Only independent-review.md/json were written. No source, fixture, candidate, model, harness or
workload execution, trials, benchmarks, commits, source edits or global records occurred.

Findings: none. Repairs required: none.
