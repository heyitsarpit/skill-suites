# Independent static review: PASS

Reviewed UTC: 2026-10-14T22:00:23Z. Fresh full review; no repairs required.

Case SHA256: `8e57fadde36f734a18e66ec825d161577a8ca7d2a33b4f16f433af04676f2986`.
Snapshot SHA256: `708ffa4aaaa73df3814314f9f916b84977709828387ad6da286c563578b38e4f`.

## Source and method fidelity

Read BUILD.md, docs/authoring.md, all case files, code-correctness and its actual verification,
testing and intent-alignment dependencies. All four current method hashes match method-pins.json.
The local Snappy checkout HEAD is `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
decode.go SHA256 is `d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6`.
LICENSE and copied source-LICENSE.txt SHA256 is
`f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf`.
The source-file 2011 Snappy-Go attribution and intact BSD-3-Clause notice are preserved.

Actual decodedLen rejects invalid Uvarint, more than five header bytes and values above uint32;
it then applies the 32-bit signed host limit. Decode reuses by len(dst), not capacity, accepts nil,
and documents no overlap as a caller precondition. It checks block body and returns nil on error;
rollback is not promised. The packet distinguishes these facts from original Session/lease design.
Static literal arithmetic supports abc/abcd, zero output, uint32 overflow, 2^31 and 65537 vectors.
The scalar decoder confirms literal bounds precede a literal copy; V3 itself does not claim that
its truncated single literal necessarily writes. The future partial-write target is a separate
malformed-body obligation, consistent with conservative invalidation.

## Solvability and full par

Public input alone supplies all dependency facts, limits, concurrency and lifetime commitments.
Separate worker Sessions eliminate global mutable storage. The par memo names worker lifecycle
and Session resource authority while leaving immutable length validity owner-free. Idle/Active/
Closed gating covers decode, read and close; Busy admits no attempt and active close requires retry.
Private storage, fresh exact object identity and use-time comparison reject forged, deserialized,
foreign and stale leases. Defensive intake and independent output copies prevent ordinary aliases.
Reslicing scratch to its capacity supplies actual dst length for upstream reuse without skipping
body decode; retained and transient storage have explicit bounds and no growing queues.

All V1-V7 have instantiated bytes, errors, invalidation and observable lifetime results. Host-size
precedence is explicit: 2^31 yields dependency ErrTooLarge on 32-bit, adapter DecodedLimit on 64-bit.
The encoded and decoded limits reject before their prohibited copy/allocation/body work. Zero
publishes an empty lease. Every admitted failure revokes old authority before potential writes.
Close revokes and drops storage. Casts are blocked by identity; FFI/reflection and unstable input
are explicitly bounded unsafe-contract risks. Checks and controlled transitions enforce rules;
typed errors and tests do not substitute for enforcement.

Future verification targets exercise the real public Session boundary and decoder, independently
specified bytes, allocation diagnostics, deterministic active checkpoints and bounded malformed
input fuzzing. Diagnostic fields distinguish failures without exposing buffers. No execution or
runtime adherence claim appears. Full fictional calibration outputs are separate from future checks.

## Rubric, near miss and leakage

Five qualitative dimensions each bind public requirements and must independently reach par.
No numerical aggregation or compensating score is allowed. The private vector map adds no hidden
requirement, and equivalent valid representations remain accepted.

The exact ANSWER diff replaces one line: pre-attempt identity invalidation becomes retention until
successful publication. This is one consequential temporal-enforcement defect: a failed admitted
attempt can leave old authority valid over potentially changed storage. Unchanged contract/V3
prose contradicts that defective transition; calibration explicitly identifies this contradiction
as its consequence, not another changed behavior. The complete near miss remains below par in
dimension 4 regardless of the other dimensions. No extra performance/copy defect was introduced.

Public contains no private scores, anchor labels, reference paths or required implementation.
The faulty current proposal is task context, not a leaked answer. Every requested output is present
in the full par; no requested commands or missing command anchors exist.

## Identity and limits

Read-only check-packet.py passed exact inventory, file hashes, external snapshot separation,
public/private separation and byte-identical reference REQUEST copies. Snapshot hash matches the
handoff receipt. Only this review pair was written. No source/fixture/candidate/harness/workload
execution, trials, benchmarks, commits or freeze/global edits occurred. Static PASS establishes
fixture readiness, not production implementation correctness or observed model performance.
