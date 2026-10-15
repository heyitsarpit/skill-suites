# Proposed composition

Flow: immutable encoded block -> BlockCodec -> DecodedBlock for archive import;
source targets -> framing -> verified bytes -> reader snapshot for stream consumers.
Recipe -> validated Recipe -> fresh execution -> indexed immutable OperationResults.
Preview consumes the same validated recipe without source authority.

```text
Consumption composition site (caller chooses read/reset order and retry)
├── ArchiveImporter -> BlockCodec.decode
├── FrameReader capability: read / reset
│   ├── FrameAssembler.next (internal framing concern)
│   │   ├── target assembly through borrowed ByteSource.pull
│   │   ├── marker/header interpretation (framing knowledge)
│   │   └── payload verification: BlockCodec.decode + ChecksumVerifier.matches
│   └── snapshot publication / buffer drainage / sticky terminal owner
└── Recipe tools
    ├── validateRecipe -> ValidatedRecipe
    ├── preview -> immutable action listing
    └── execute -> fresh FrameReader, resolve supplied sources, collect results
```

BlockCodec is the meaningful reusable boundary: archive and reader share one block-format owner,
independently verifiable, without forcing archive input through frame parsing. Extend its existing
boundary instead of copying checks. FrameAssembler hides frame grammar, not an extra exported
stage callers coordinate. Do not create public pullBody or checkChecksum pass-through wrappers.
Depth counts conceptual decomposition, not folders. Framing and buffer publication are distinct
concerns but share the FrameReader session owner; no second synchronized state authority is needed.

DecodedBlock establishes successful block decoding and the requested decoded length limit.
VerifiedFrame establishes marker/session ordering, decoded/plain bytes and checksum acceptance.
Only verified bytes enter the unread buffer. Reader ByteSnapshot is independently owned immutable
output; it survives buffer reuse. TargetRead describes one completed source pull; it proves
neither framing nor decoding. ValidatedRecipe establishes bounded syntactically valid operations,
not valid source contents. Result entries establish what the corresponding run observed.
Define each shared protocol once. Do not reduce DecodedBlock to unchecked raw encoded input and
revalidate block rules. FrameReader may still enforce its distinct frame/session bounds.

# Whole contracts

BlockCodec.decode(rawSnapshot, limit): owned immutable DecodedBlock or BlockMalformed /
BlockTooLarge carrying cause; no I/O dependencies. Pure block knowledge, no resource lifetime.
ChecksumVerifier.matches(decoded, expected): boolean; pure dependency with agreed verifier rules,
no session state. ByteSource.pull(n): TargetRead or its declared terminal inside TargetRead;
borrowed I/O authority, caller owns source lifetime. Complete target success takes precedence.

FrameAssembler.next(session): VerifiedFrame, StreamEnd, FrameInvalid, FrameTruncated,
FrameUnavailable or FrameUnsupported. Needs borrowed ByteSource, BlockCodec and ChecksumVerifier;
FrameReader supplies these internally. It alone interprets marker/header/body grammar.
It advances the same private session, never exposes partially verified payload.

FrameReader construction takes source, codec, checksum verifier and agreed frame limit; allocates
private scratch/unread storage. read(positiveInteger) returns at most one frame's owned immutable
snapshot or the declared reader failures; needs no extra per-call dependency.
Validate maxBytes as a positive integer before consulting reader session state. InvalidRead
returns without reading or changing the session. For a valid read, return a sticky terminal
before draining verified buffer or assembling another frame. It translates codec failures
to FrameInvalid {cause: originalCodecFailureCause}; source custom errors to
FrameUnavailable {cause: originalError}. Truncation is FrameTruncated; wrong marker/checksum is
FrameInvalid; unsupported kind is FrameUnsupported. Upper callers do not inspect codec errors.
No retry is hidden. The stored terminal object is returned unchanged on later valid reads.

At each target: exact target length wins over accompanying EOF or custom error. For an incomplete
target a custom error wins and keeps identity. Otherwise zero-byte EOF at the next header boundary
is StreamEnd; partial header EOF or any body EOF is FrameTruncated. These outcomes are sticky.
A verified frame is published atomically as unread bytes; failed frames publish none.
reset(source) returns void and cannot fail under the borrowed-source contract. It switches source,
clears unread indices and marker acceptance together but retains sticky terminal,
preserving old output
snapshots. It may retain allocated capacity. It does not close either source. Calls are serial;
caller must serialize, choose resets and retries and own eventual source cleanup.

validateRecipe(raw): ValidatedRecipe or RecipeInvalid; copies immutable operations, checks positive
read sizes and 64-operation bound. Pure, no source authority. preview(validated): immutable action
listing, no failure/dependency or I/O; it cannot establish valid frame bytes.
execute(validated, initialSourceName, sourceMap, codec, verifier, frameLimit): immutable indexed
OperationResults or RecipeSourceMissing before effects. Preflight initial and all reset names;
create fresh FrameReader runtime per run, execute order exactly, record failures and continue.
Reader failures are result entries, not unwrapped execute failures.
Internal reader dependencies
are supplied by execute; external source map, codec, verifier and frame limit remain explicit.
No reader/source ownership transfers to recipe. Execute releases private references after collecting
owned outputs; source cleanup remains caller owned. No concurrent run shares reader scratch/error.

# Description earns its cost

A validated immutable recipe permits preview without I/O and replay against alternate supplied
sources. A mutable cursor, source handle or lastError belongs only to one execution's
reader/runtime. Never cache those in the description. Plain read callers invoke FrameReader
directly; do not wrap ordinary reads in descriptions just for syntactic uniformity. Order and
recovery remain in the caller's chosen recipe; runner adds no automatic retry/fallback or
stop-on-error policy.

# Public observations (future targets, not executed)

V1: after F1/plain ABC, read(2) returns AB; read(2) returns C without additional source pulls;
read(1) requests next header and returns StreamEnd. Reset does not change held AB or C snapshots.
Only the frame loading pulls occur before AB; C adds zero pulls. EOF pull occurs on third read.
V2: read(1) yields A leaving BC. reset to markerless plain data; read(1) returns FrameInvalid,
not B. Repeated read returns same error with zero additional pulls. A snapshot stays A.
V3: first read returns FrameInvalid with cause === C and no bytes; repeated read returns identical
terminal object with no new pulls. reset to F1/plain Z; read(1) returns Z with new-source pulls.
V4: next-header zero EOF -> StreamEnd; two-byte header EOF -> FrameTruncated; zero-byte body EOF
-> FrameTruncated; incomplete body/custom E -> FrameUnavailable cause === E. Complete otherwise
valid body with EOF -> its decoded snapshot; complete body/custom E -> its decoded snapshot.
Those accompanying terminals are consumed and not replayed; a later pull determines later outcome.
For each terminal outcome, repeated valid read returns the same object without a pull.
V5: after A from ABC, read(0) -> InvalidRead, then read(1) -> B with no new pull. Bad checksum
-> FrameInvalid with no decoded bytes; unknown kind -> FrameUnsupported; bad marker -> FrameInvalid.
Each frame failure is sticky, with repeat identity and no later pull until reset.
V6: preview lists index0 Read(1), index1 Reset(backup), index2 Read(1), makes zero pulls.
Each fresh execution returns [0: bytes A, 1: reset success, 2: bytes B]. Run two uses fresh source
instances and fresh reader state, no run-one cursor/error or old unread bytes. Recipe operations
are byte-for-byte unchanged; held results stay A/B after subsequent reads or resets.
Missing backup -> RecipeSourceMissing with zero pulls; 65 operations -> RecipeInvalid with zero
pulls (validation before execute). Complete target/custom-E variants do not poison run two.

Unresolved integration facts: concrete frame-size bound, real checksum algorithm and source adapter
ownership API must be confirmed before implementing. This symbolic fixture defines no Snappy
codec golden bytes, performance, real checksum observations or executed behavior. Recipe missing
names/length rejection, identities and read transcripts are future public-boundary targets.
No execution, adoption or output commands are required for this design-only request.
