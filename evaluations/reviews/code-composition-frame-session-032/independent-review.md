# Independent static review: PASS

Reviewed UTC: 2026-10-14T21:36:48Z.
Reviewer: /root/dataset_pipeline/owner_engineering/review_032.

Case SHA256: 111259dfe22ae6684d83b40ad50a2ee2688b0f1f8907ac7158f5c464effe02a1.
Snapshot SHA256: ac462896ae09304eea03a18e3c5512e9ccf651cc43446f900389d4c4c64ad94b.

The actual code-composition entrypoint, examples, four dependency entries, BUILD and authoring
instructions were read. All six method pins and the exact case inventory/public REQUEST copies
match. The read-only check-packet guard passed. No findings or repairs remain.

Fidelity and solvability pass. The par provides three-depth recursive concern composition,
reuses BlockCodec and ChecksumVerifier, removes stage coordination and duplicated block knowledge,
defines established facts and complete contract/dependency channels, and keeps state under one
reader owner. Caller-owned sources, immutable snapshot lifetime, verified-only publication,
buffer-first drainage, sticky error identity and atomic reset clearing are explicit.

The recipe representation earns its cost through source-free preview and two fresh executions
against supplied sources. Validation and source-name preflight precede effects. Immutable recipes
are separated from handles, cursors, buffers and errors. Direct ordinary reader calls remain valid;
caller ordering and retry policy stay visible. Five qualitative dimensions are individually
binding with no compensation, and all private requirements follow public obligations.

All six vectors are concrete: V1 AB/C/StreamEnd and no second-read pull; V2 rejects markerless
source after clearing BC and marker acceptance; V3 retains C in FrameInvalid, repeats identical
error without pulls, then recovers to Z after reset; V4 distinguishes zero-byte boundary EOF,
partial-header EOF, zero-byte body EOF, incomplete custom E and both complete-body terminal
variants; V5 preserves BC after InvalidRead and rejects checksum/kind/marker failures without
publication; V6 previews zero effects, returns indexed A/reset/B twice with independent runtime,
and rejects missing backup or 65 operations before pulls. Complete targets consume accompanying
EOF/custom error and succeed; incomplete custom cause wins over truncation with exact identity.

Full anchor diff contains only the consequential reset defect: near miss retains sticky terminal.
Its repeated V3 target claim cannot override that contract; the next valid read after reset returns
the old FrameInvalid rather than Z. Lifetime/policy fails independently. Both anchors are complete
fictional design calibrations, not observed executions. Alternative coherent boundaries remain
accepted. No hidden implementation layout, runtime result or codec golden evidence is demanded.

Snappy decode.go was statically inspected at revision 9ae09f520e93143c782aa6088d18a5e300c69dd0.
Source SHA256 d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6;
BSD-3-Clause LICENSE SHA256 f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf.
File copyright is 2011 The Snappy-Go Authors. Decode is block-only and permits destination reuse
without overlap. Reader owns buffers, indices, error and header state; Reset clears error, indices
and header while reusing storage. readFull translates unexpected/disallowed EOF to ErrCorrupt;
fill checks marker/chunks/checksum and invokes Decode; Read/ReadByte first check stored error.
Symbolic F1 frames, immutable outputs, retained typed causes and recipes are clearly declared
adaptations, not upstream guarantees. They provide no codec golden or runtime proof.

Only static reads and permitted identity checks occurred. No source, fixture, candidate, model,
harness or workload execution, trials, benchmarks, freeze or global metadata edits occurred.
