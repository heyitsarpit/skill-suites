# code-composition-slot-admission-030 v3 authoring handoff

Status: ready for fresh independent review. No v3 review or freeze exists.
Case, rubric and fixture versions: 3, 1 and 1.
Packet: `skills/evaluations/cases/versions/code-composition-slot-admission-030/v3/`
Snapshot: `skills/evaluations/reviews/code-composition-slot-admission-030/versions/v3/snapshot.json`
Case aggregate SHA-256: b2434cd0926094092e3a42e9f51dc0968e4c263bbe43b1054284492598c3279b
Snapshot SHA-256: d5b1601b5725ce18e2d40c471e278c139aac77dda567564061fb8167a127d29b

## Surgical changes

- The near-miss calls the public resolver with the normalized result, then publishes Settled
  and removes its slot synchronously in the same turn without awaiting result settlement.
  Gate 1 fails on that transition because C may invoke while A remains unsettled.
- The par, public task, sketch, and all other packet files retain their v2 bytes. The par says
  active derives from slot membership and pending from FIFO length; its observation is immutable
  and point-in-time. Vectors 1, 4 and 5 are wrapped under the 100-byte line limit.
- The case version is 3. Rubric and fixture versions remain 1. The v1 and v2 packet files remain
  byte-for-byte unchanged.

## Source and checks

- The local p-limit source HEAD matches `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`.
  The MIT notice exactly matches its source license; all six method SHA-256 pins pass.
- `check-packet.py` passes inventory, hashes, aggregate identity and public REQUEST copies.
  The v1 packet guard also passes; v1 and v2 case files compare byte-for-byte.
- Only packet, hash and line guards ran. No fixture, candidate, probe, benchmark or trial ran.
