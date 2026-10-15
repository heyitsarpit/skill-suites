# Byte iteration source packet

Private planning for possible to-spec case four. Start construction only after case three passes.
No public case, rubric, reference answer, source execution, or measured performance evidence here.

Source: https://github.com/BurntSushi/memchr
Revision: `bd6068c30e9074a90c285e47912fa0b047d07597`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/memchr`.
License: MIT OR Unlicense; select MIT, full notice `LICENSE-MIT`; hash in sources.json.
Static inspection on 2026-10-14. Scope: forward substring iterator and its public byte semantics.

## Source facts

| Evidence | Fact |
|---|---|
| src/memmem/mod.rs:4-8 | Arbitrary bytes; empty needle matches every byte position. |
| src/memmem/mod.rs:89-99 | Forward iterator returns non-overlapping occurrences. |
| src/memmem/mod.rs:236-251 | Iterator borrows haystack and finder; starts at offset zero. |
| src/memmem/mod.rs:273-285 | Absolute match offset; advance by max(needle length, 1). |
| src/memmem/mod.rs:292-301 | Empty needle includes the end position. |
| src/tests/substring/mod.rs:197-229 | Generated first-match expectations handle empty needles. |

The generated tests above concern first-match positions; they do not prove full iterator coverage.
The source documents linear time and constant space for find_iter, but no benchmark was executed.
Do not import SIMD/prefilter internals or require their specific algorithm.

## Reduced problem framing

A Rust binary-record inspector needs a forward iterator of byte offsets for literal marker
occurrences. Records may contain invalid UTF-8. Propose predictable non-overlapping iteration,
including zero-length markers, empty records, repeated markers, and end-of-input behavior.
Produce a proposed code-adjacent Spec and index. Stop before implementation or benchmark work.
Independently author public text/fixtures; keep source identity, paths, and implementation private.

## Explicit adaptation choices

1. Use borrowed immutable byte slices for one iterator lifetime; owned variants are outside scope.
2. State greedy leftmost non-overlap and absolute byte offsets. Reject Unicode-boundary semantics.
3. Define empty-marker matches as every position from zero through record length inclusive.
4. State exhaustion behavior for repeated next calls. No reverse/double-ended iterator is required.
5. Decide a work bound independently. Repeated naive searches may rescan comparison work; do not
   claim upstream linear complexity is preserved merely by copying offset advancement semantics.

Distinctness: this is deterministic iterator progress and borrowing, unlike route precedence,
queue settlement, or concurrent shared-result retirement. Empty-marker progress and overlapping
candidate exclusion are separate contract risks. Verification uses complete offset sequences,
not only the first match. Root cause is N/A absent an incident; performance applies only if the
public problem requests a work bound. No speed claim is supported by these source facts.
