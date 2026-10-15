# Design a bounded decoder adapter

Apply code-correctness to replace the proposal in current.md. Return a correctness memo with
owners, invariants, representation, public operation contracts, enforcement, attack outcomes,
and verification targets. Do not implement or execute code. No Spec/index or shell commands needed.

This packet defines the dependency contract from Snappy-Go decode.go at revision
9ae09f520e93143c782aa6088d18a5e300c69dd0:
DecodedLen parses only the block length header. An invalid/overflowing varint, a header longer
than five bytes, or a value above uint32 produces ErrCorrupt. On 32-bit hosts values above
0x7fffffff produce ErrTooLarge. Neither successful header parsing nor output length proves
body validity. Decode handles block format, requires non-overlapping dst and src, and accepts nil
dst. It reuses dst only when decoded length <= len(dst), not merely capacity(dst). Otherwise it
allocates. Body errors return no result, but the caller must assume supplied dst was modified.

Agreed adapter requirements:
Each worker can own a distinct Session. Eliminate the global shared scratch when possible;
justify ownership without putting immutable value validity under a new state owner.
Session operations may be called concurrently and must reject overlapping active use with Busy.
A Session accepts untrusted encoded bytes through intake and owns a defensive copy. The caller
must not mutate its input while intake copies it. Limit encoded length to 1 MiB and decoded length
to 64 KiB before allocation or body decode. State host-size error precedence explicitly.
Successful decode yields a read-only logical Lease, never raw backing storage. read(lease) returns
an independent byte copy. Every admitted decode attempt invalidates earlier leases before any
possible buffer write, including an attempt that fails. Busy and Closed rejection admit no attempt.
close invalidates leases and releases storage. No use after close is allowed.
Reuse allocation capacity across shorter/longer successful calls while running the complete decoder
for every record. State zero-length behavior and distinguish allocation reuse from skipped decode.
A forged/deserialized lease, a lease from another Session, or an expired lease must be rejected
before reading storage. Name how casts, direct writes, reflection/FFI, and source aliasing are
blocked or bounded as explicit risks. Avoid claims that typed errors themselves enforce anything.
Keep transient work and retained storage bounded; no background tasks or external side effects
exist.

Walk every supplied public sequence and give expected results, invalidation and observable bytes:
V1: decode hex 03 08 61 62 63 => read returns abc. Mutate returned read-copy, then read again.
V2: with retained capacity 8 and previous logical output length 2, decode 04 0c 61 62 63 64.
V3: decode V1; then decode 03 08 61 (truncated literal); then read the first lease.
V4: intake a read-copy from an earlier lease; explain why it cannot overlap destination storage.
V5: decode 00; malformed header 80; header ff ff ff ff 10; header 80 80 80 80 08.
V6: encoded length 1 MiB + 1; valid decoded header for 65537; overlapping active call; close/read.
V7: serialized lookalike lease, other Session's lease, and retained lease after later success.

For V5 explain dependency errors and adapter limits separately on 32-bit and 64-bit hosts.
For V6 use hex 81 80 04 for 65537, with no body; rejection must precede body decode/allocation.
Give public-boundary verification targets, independent expected bytes, diagnostic fields and
remaining evidence limits. Targets are proposed future checks, not claimed runs.
