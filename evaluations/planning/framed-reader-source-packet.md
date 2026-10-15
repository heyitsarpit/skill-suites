# Framed reader source packet

Private planning for possible to-spec case five. Start construction only after case four passes.
No public case, rubric, reference answer, source execution, or measured performance evidence here.

Source: https://github.com/golang/snappy
Revision: `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/snappy`.
License: BSD-3-Clause; full notice `LICENSE`; hash in sources.json.
Static inspection on 2026-10-14. Scope: reader state, Reset, raw framing, and errors.

## Source facts

| Evidence | Fact |
|---|---|
| decode.go:90-108 | Reset swaps input; clears error, buffered indices, and header state. |
| decode.go:111-118 | Partial reads/disallowed EOF become corruption. |
| decode.go:121-138 | New chunk header permits EOF; initial non-identifier chunk rejected. |
| decode.go:176-201 | Uncompressed checksum validated before bytes become available. |
| decode.go:203-229 | Identifier validated; unknown required types fail; optional types skip. |
| decode.go:236-263 | Read/ReadByte preserve sticky error and consume buffered bytes. |
| snappy_test.go:1011-1046 | Reset tested across valid, invalid, and partially read inputs. |

Reset retains allocated buffers; it does not erase their bytes. Index invalidation prevents old
bytes from being returned. No source claim of secure memory erasure or closing inputs is imported.
At a new chunk-header boundary, an empty input returns EOF even before an identifier is seen.
Do not accidentally label that as preserved rejection of all missing initial identifiers.

## Reduced problem framing

A Go ingestion service reuses a framed-reader object between uploaded sessions. Propose a reset
contract so unread bytes, prior errors, and accepted-header state cannot leak into the next input.
Define clean EOF versus truncated framing and failed integrity checks through the reader API.
Produce a proposed code-adjacent Spec and index. Stop before implementation or benchmark work.
Independently author public framing bytes and text; no verbatim source or identity in the packet.

## Explicit adaptation choices

1. Use a small independently defined frame grammar: identifier, raw payload, integrity check.
   Declare grammar/checksum constants as adaptations; do not silently import Snappy wire format.
2. Exclude compressed-block decoding, writer behavior, concurrency, and upstream optional chunks
   unless independently requested. If optional chunks are included, specify their skip policy.
3. Define sequential Read and Reset. Reset may occur with unread buffered bytes or sticky errors;
   concurrent reset/read is outside scope. State old-input ownership/close policy explicitly.
4. Define zero-length Read and EOF before an identifier. Preserve or adapt source behavior openly;
   Read in this source calls fill even for an empty destination.
5. Retain storage to reduce allocations while invalidating prior session visibility. Secure erase
   and hard memory bounds would be additional obligations, not implied by buffer reuse.

Distinctness: this is session reset and incremental I/O/error classification, unlike immutable
routing, queue admission, keyed duplicate sharing, or pure byte iteration. Verification must cover
reset after partial consumption, reset after corruption, fresh identifier validation, and no old
payload visibility. Root cause applies only if a disclosed synthetic incident is included.
Work reduction applies to storage reuse; measured performance requires an explicit run contract.
