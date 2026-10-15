# Correctness memo

## Owners and representation

Each worker acquires its own Session and closes it when finished. Session owns scratch, intake
copy, active-use exclusion, current lease identity and closed state. Separate worker storage removes
the shared global mutation rather than synchronizing a global pool. Immutable header/length values
need no state owner: a validated bounded length is established at construction, but says nothing
about body validity. A Session is justified because retained storage and revocable leases outlive
one value transformation. Existing workers own Session lifetime; no new global manager is needed.

Use a private Session closure with states Idle, Active and Closed. Entry atomically changes Idle
into Active; Active rejects Busy and Closed rejects Closed. All operations touching its storage
use this gate, including read and close. No callback or I/O runs inside it. close during Active
returns Busy; the worker must retry close after the admitted operation settles. There is no queue.
An admitted decode keeps current lease identity until a new successful lease is published.
Lease is an opaque fresh object identity; private Session storage records only the current object.
No numeric generation counter can wrap. A fresh successful lease replaces the single identity;
retained stale objects do not accumulate in Session. A lease contains no buffer or accessor.

Scratch has capacity <= 65536; retain its allocation and logical output length independently.
Pass scratch resliced to its capacity as dst, then retain the returned allocation and logical
length.
The result may be shorter without shrinking usable destination length on the next decode.
Input copy and scratch are distinct allocations. Header validity is a value fact; current lease
validity is a mutable resource fact and must be checked at read use, under the gate.

## Public contracts and algorithms

intake is part of decode(encoded): accept stable byte input, check encoded size <= 1048576 before
copying, take a defensive copy, parse header with dependency semantics, enforce decoded bound,
then run full Decode with non-overlapping storage. The producer guarantees no mutation during
copy; an unsafe concurrent writer violates the accepted-input contract. decode acquires the gate
first, keeps the old identity until a new successful lease replaces it, and releases gate/input
copy on every exit. No borrowed caller bytes survive intake.
Reject encoded oversize as EncodedLimit.
Propagate malformed header as ErrCorrupt; propagate host ErrTooLarge before adapter DecodedLimit.
On a successfully parsed header >65536 return DecodedLimit before scratch allocation/body decode.
Body failure propagates its dependency error and retains the old lease identity, even if
scratch was modified.
On success publish fresh identity and logical output length together before returning Idle.
A zero-length success publishes a valid lease reading empty bytes. Every decode still checks body.

read(lease) acquires gate, checks exact current object identity for this Session, then copies
exactly
logical output bytes to independent storage. Unknown, deserialized, foreign and stale identities
return InvalidLease before storage access. Closed has precedence after close. Copy mutation cannot
change scratch. close acquires gate, clears identity and both storage references, marks Closed,
and is idempotent on subsequent close; other operations return Closed. Closed rejection changes
nothing. Busy rejects without invalidation or allocation. No callbacks escape active scope.
Retained Session storage is <=65536 plus constant metadata; transient input <=1048576 and a read
copy <=65536. Decoder allocation replaces scratch if insufficient; during replacement at most two
65536 scratch allocations can coexist, then the old reference is dropped. No queue, retry list,
background task or external effect exists. Time is input copy plus dependency decode plus requested
read copy; no stronger upstream complexity claim is needed here.

## Attacks and enforcement

Private lexical storage and nonexported allocation references prevent normal direct writes; there
are no raw-buffer setters. Defensive intake copying prevents source/destination aliasing even when
input was a previous read-copy. Lease identity comparison defeats casts and deserialized fields:
a cast cannot create the exact object currently recorded. read validates at use, not at creation.
Length parsing enforces the numeric boundary; complete decode enforces body validity.
These checks and transitions enforce rejection; error values merely report it. Representation
removes mutable caller aliases and the global shared scratch. Tests are evidence, not enforcement.
Reflection or FFI that can bypass lexical privacy is outside this memory-safe adapter boundary;
exposing a native raw pointer would reopen mutation and use-after-close risk and is forbidden by
this API contract. No claim is made against arbitrary process-memory corruption.
A caller race during intake can produce inconsistent bytes; stability is an explicit precondition,
not something a lease proves. Use owned transport snapshots when producers cannot honor it.

## Public vector outcomes

V1 publishes lease L1; reads return bytes 61 62 63 (abc). Mutating first read-copy leaves the second
read abc, because copies have separate storage.
V2 passes dst length 8 and reuses that allocation for output 61 62 63 64 (abcd); logical length is
4.
Capacity alone would not trigger upstream reuse if dst length stayed 2.
V3 admits the second decode but retains L1. Hex 03 08 61 declares a 3-byte literal but
supplies only 61. Snappy checks the full literal length before copying, so it returns
ErrCorrupt without writing a prefix. This near miss still accepts read(L1) and returns abc,
violating invalidation on every admitted failure even though this vector does not write.
V4 intake copies the earlier read-copy into a separate source allocation. Its bytes may be invalid
compressed data, but alias safety holds independently of decode success.
V5 hex 00 has valid zero header and empty body: success with empty read. Hex 80 is a truncated
varint: ErrCorrupt. ff ff ff ff 10 represents 0x10fffffff, above uint32: ErrCorrupt. Header
80 80 80 80 08 represents 0x80000000: dependency ErrTooLarge on 32-bit; on 64-bit header parses
but adapter returns DecodedLimit before decoding. After the 00 success, this near miss keeps its
empty lease current through later header failures; the par revokes it at each admission.
V6 rejects encoded 1048577 as EncodedLimit before copy; 81 80 04 is decoded length 65537 and
returns DecodedLimit before scratch allocation or body decode. These admitted limit failures
also retain any prior lease in this near miss. A concurrent admitted operation makes another
call Busy, preserving lease state because Busy admits no attempt. Successful close invalidates
all leases,
releases storage; read returns Closed. Active close returns Busy and requires later retry.
V7 serialized lookalike and foreign Session lease return InvalidLease; old lease after later success
also returns InvalidLease. No serialized fields or equal-looking token values grant authority.

## Verification targets and evidence limits

Proposed production-boundary integration checks exercise real Session decode/read/close with the
real block decoder. Drive V1-V7 through public operations and assert the independently specified
hex bytes, errors and lease revocation. The near miss must expose retained L1 on V3 and changed
bytes after the separate partial-write target. Use an observable active gate checkpoint
rather than sleeps for concurrent Busy and close retry; a debug event may expose phase,
sizes and error, never storage.
Check retained capacity behavior through an allocation diagnostic, not only output length. Check
V3 must revoke L1 despite writing no prefix. For a separate post-write check, establish the
public V2 setup: retained capacity 8 and previous logical output length 2. Then decode the
V1-shaped block 03 08 78 79 7a into that same scratch, publishing Lxyz. Admit
07 08 61 62 63 01 00. Snappy copies literal abc, then Copy1 offset zero returns ErrCorrupt.
The par revokes Lxyz before that write; the near miss retains it and can read changed bytes
abc. This distinct target is not V3. Pinned Go checks full literal bounds before copy and
Copy1 offset after the literal; amd64 does the same. Add malformed-varint/body fuzzing
with bounded input: the par must leave no readable old lease
after any rejected admitted attempt; this near miss retains it and may expose changed bytes.
Valid returned bytes
match an independent reviewed block oracle. Preserve failing input/seed and revision/host width.
Constructibility checks ensure no public raw-buffer path and lookalikes cannot obtain identity.
Diagnostics: Session identity, operation phase, encoded/decoded length, limit rejection, host width,
lease-valid flag and allocation capacity. Do not log payloads or pretend these fields prove bytes.
This is static design/calibration only. No production adapter, runtime proof, source tests, model
trial or benchmark was executed. Checks remain future targets; host and API changes invalidate
relevant evidence. No liveness guarantee is claimed beyond caller retry after synchronous
settlement.
