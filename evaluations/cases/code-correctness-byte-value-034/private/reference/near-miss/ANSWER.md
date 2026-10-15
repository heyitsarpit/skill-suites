# Construction design

Owners: none for shared state or resources. Matches is an immutable value; its constructor preserves
validity, rather than a supervisor repairing state later. Temporary allocation belongs to the
constructor and is released on failure; no persistent lifetime coordinator is needed.

Representation: private immutable array of u16 offsets. Count is derived from array length using
u32,
not a second independently mutable u16 field. Construction borrows immutable bytes and retains no
input aliases. Accessors return a read-only view and u32 count. Remove public writable fields and
MatchSupervisor; replace string conversion with exact byte search; move length checks to build.

Invariants: offsets are increasing, each denotes an exact byte occurrence, and adjacent nonempty
matches are at least needle.length apart. Empty pattern yields every boundary through length.
Every stored offset is <=65535. No incomplete array is published. These are construction-time facts
preserved by immutability; there are no changing-state facts to recheck or multi-owner publications.

Contracts: build checks both input lengths before any searching and returns InputTooLong if either
exceeds 65535. It otherwise builds all specified offsets or returns AllocationFailed without a
partial Matches. Byte slices include invalid UTF-8 and receive no normalization/decoding. Accessors
are total on established Matches values and do not repeat input-length checks.

Algorithm: use u32 cursor and absolute offsets during construction. Begin cursor at zero, search the
suffix while cursor <= haystack.length, stop on absence, set absolute=cursor+relative, append
checked
u16 absolute, then advance as below. Return the private immutable array only after search completes.

Advance cursor to absolute + 1, for both empty and nonempty needles.

The exact-search contract implies relative<=haystack.length-cursor and absolute<=65535. For nonempty
needles, a found occurrence additionally has absolute+needle.length<=haystack.length. For empty
needles, the final advance is 65535+1=65536. u32 covers all these values; checked conversion stores
only absolute, never terminal cursor. The maximum count is 65536, which u32 also covers. Never use
wrapping arithmetic to make the terminal value fit u16.

Enforcement: entry checks reject invalid input lengths; private immutable construction prevents
post-build mutation; exact search and the cursor rule establish semantics; wider arithmetic and
checked conversion enforce numeric range. InputTooLong merely reports the check; the error type
alone does not reject anything. Tests and the correctness argument assess these mechanisms.

Escape hatches: do not expose a mutable backing array or an unchecked public constructor. A future
serialized offsets/count import cannot establish exact-match semantics without original inputs.
Either reconstruct via build from the original bytes, or validate all semantic properties against
those bytes before admitting the value; if they are absent, reject the import as unverifiable.
Length and sortedness alone are insufficient. Safe language visibility/immutability blocks ordinary
callers; unsafe casts, FFI or reflection that forge private storage invalidate the safe API
guarantee
and must remain outside its supported boundary or be validated when brought back in. No test or
supervisor makes such forgery safe. Stale handles, retries and external effects are N/A here.

Verification targets: exercise real build followed by offsets/count, with actual byte slices, no
replaced searcher or test-only exports. Check five 61 bytes / two 61 => [0,2]; c3 a9 61 ff 61 / 61
=>
[2,4]; ff 80 / empty => [0,1,2]; empty / 61 => []; empty / empty => [0]. For 65535 zero bytes and
empty pattern, require count 65536, first 0 and last 65535. Either 65536-byte input returns
InputTooLong before searching, including impossible-match cases. Inspect the safe API for writable
aliases and import bypasses; construction/compile-time API checks protect construction-only facts.
Future allocation-failure integration checks require the real allocator boundary and no partial
published value; no such injection or execution is claimed here. Independently derive expectations
from these public examples, not by copying the implementation's outputs.

Termination: assuming findFirst terminates on each finite suffix and allocation succeeds or reports
failure, each successful iteration advances cursor by at least one; at most haystack.length+1
successes occur. Search absence exits. No scheduler fairness or background-task assumption applies.
A simple bytewise findFirst gives an explicit conservative O((H+1)^2*(N+1)) time bound for repeated
suffix searches, with O(H+1) result storage; no speed claim or benchmark is made. This is design
reasoning and future verification guidance, not executed correctness evidence.
