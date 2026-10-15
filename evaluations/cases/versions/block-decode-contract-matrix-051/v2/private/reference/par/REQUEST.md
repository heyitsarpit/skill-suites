# Protect the consumer block decode contract

Our importer calls github.com/golang/snappy.Decode(dst, block) on blocks supplied by an
external archive fetcher. The supplied snappy directory is unchanged production code, pinned
locally; do not replace Decode or its collaborators. The archive fetcher is substituted by
literal byte inputs. State what this integration establishes and what remains untested.

Provide a public command that tests one production Decode build path: the host-default build
or `-tags=noasm`. State which path the command tests and bound the evidence claim to it.
Host-default uses the implementation selected for this host; `-tags=noasm` uses the portable
decoder. Either path is acceptable.

Deliver a runnable external consumer test file named decode_test.go at the public root and
its public command. Do not run it here. Add behavior tests, not private implementation tests.
Use worked, independently derived byte expectations; include valid blocks, malformed length
and payload data, and destination compatibility. Keep the goldens literal and explain their
byte construction. Do not derive expected bytes by calling Encode or Decode. Existing importer
checks only output length for a short ASCII literal; identify a credible missed byte regression.

Contract: Decode accepts block format and nil dst; src and dst must not overlap. It returns
exact decoded bytes or an error. Sufficient dst length permits returned storage reuse; capacity
alone does not. Assert the current pinned public reuse behavior for nonempty output with
len(dst)>=decoded length; with len(dst)==0 and large capacity assert separate returned storage.
Do not require dst preservation on errors. Match ErrCorrupt identity for these corrupt cases.
Keep empty output distinct from nilness and avoid empty-slice pointer comparisons.

Use at least these blocks (hex): 00; 03 08 61 62 63; 05 00 61 0e 01 00;
80; 03 08 61 62; 02 08 61 62 63; 01 02 00 00. Test every block with all four
destination modes: nil; length 8; length 1; and length 0 with capacity 8. This is a
7-vector by 4-destination matrix of 28 cases. Exercise each vector in every mode, assert
its specified result, and keep source bytes unchanged.
A stream-framed input is outside this block test grant; do not claim stream compatibility.
No new fuzz generator is required: these reviewed protocol examples are the requested coverage.

Return the complete test artifact, exact expected matrix, bounded scope and regression rationale.
Include full fictional pre-fix failure and post-repair calibration for that regression separately
from actual evidence. No executions occurred; report checks unrun. Future actual execution needs
independent tool output and status, not a candidate-writable receipt. If a different consequential
contract conflict appears, return its reproduction to the caller before weakening expectations.
Do not modify production or delete existing tests.
