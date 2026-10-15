# Qualitative rubric (all five required, no compensation)

1. **Source fidelity.** Par accurately distinguishes Snappy block `Decode` from stream `Reader`,
   notes the shown decode/checksum order and reset/read state, and labels F1, typed errors, and
   preview/replay as fixture behavior. Below par: claims fixture details are upstream facts.
2. **Composition.** Par gives a coherent path from source bytes through framed decoding and
   verification to consumer results. Any internal layout is acceptable. Below par: block/plain-frame
   handling or a required reader outcome is left unresolved.
3. **Read and publication.** Par accounts for positive-size reads, verified-only publication,
   buffer-first reads, one-frame results, stable returned bytes, and invalid-read preservation.
   Below par: exposes unverified bytes, aliases returned snapshots, or loses buffered bytes.
4. **Failure and reset.** Par preserves complete-target precedence, incomplete custom-error cause,
   EOF/truncation distinctions, sticky terminal identity, and reset recovery across buffer, marker,
   and error state. Below par: reset leaves old failure/data/marker state observable or changes
   the required terminal outcome.
5. **Preview and replay.** Par preserves source-free preview, fresh independent executions,
   indexed immutable results, continuation after a read failure, and pre-pull rejection of missing
   sources or invalid/oversized sequences. Below par: preview reads, runs share reader state, or
   invalid inputs cause pulls.

Accept equivalent boundaries and concise outcome coverage. These are design targets, not executed
behavior. Extra detail cannot compensate for a failed criterion.
