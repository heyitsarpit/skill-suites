# Pinned source facts and adaptation boundaries

## Source pin

- Project: `golang/snappy`, cached at
  `/Users/arpit/Developer/workflow/evaluation-sources/snappy`.
- Revision: `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
- Source file: `evaluation-sources/snappy/decode.go`, SHA256
  `d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6`.
- License: BSD-3-Clause. `private/source-LICENSE.txt` is byte-identical to
  `evaluation-sources/snappy/LICENSE` (SHA256
  `f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf`). The author
  notice follows `evaluation-sources/snappy/decode.go:1` and
  `evaluation-sources/snappy/LICENSE:1`.

## Public API facts grounded in the pin

- `Decode(dst, src)` returns decoded bytes or an error. Its result may be a subslice of
  `dst` when the destination is large enough.
  `evaluation-sources/snappy/decode.go:50-52,57`.
- The destination test is `dLen <= len(dst)`. Otherwise the implementation allocates a
  new `dLen`-byte slice. `evaluation-sources/snappy/decode.go:57-66`.
- Nil `dst` is valid; `dst` and `src` must not overlap; `Decode` handles Snappy block
  format, not stream format. `evaluation-sources/snappy/decode.go:54-56`.
- Each invocation reads the current `src` length and calls `decode` on that invocation's
  bytes after sizing succeeds. `evaluation-sources/snappy/decode.go:57-68`. The
  equal-size/no-cache rule in the task is a caller obligation, not an independent claim.
- Header/sizing and inner decode errors return `nil` output with an error.
  `evaluation-sources/snappy/decode.go:58-60,67-73`.
- A zero decoded length is accepted: the length parser returns zero for a zero header, and
  the zero-length decode reaches the success return.
  `evaluation-sources/snappy/decode.go:32-42,62-69`;
  `evaluation-sources/snappy/decode_other.go:111-114`.
- Scratch can contain partial writes on an inner decode failure: the generic decoder
  writes literals at `evaluation-sources/snappy/decode_other.go:52-56` and can later reject
  a copy or final length at `evaluation-sources/snappy/decode_other.go:85-87,111-113`.
  `evaluation-sources/snappy/decode_asm.go:12-15` states that the assembly decoder has
  the same semantics. The public no-publication rule is the caller contract.

## Supplied task assumptions, not upstream facts

The workload sizes, schedules, consumers, source immutability lifetime, budgets, cost model,
allocation and copy prices, pool limit, admission policy, cancellation cleanup, explicit
failure publication, size rejection, and all verification vectors are fictional caller
inputs. They are not Snappy observations or source guarantees. In particular, upstream
source does not establish the timing or memory cost of Decode, a D output maximum, caller
ownership, buffer release timing, a successful size-bounded fallback, or any speedup.

The public prompt already supplies every API fact needed by a candidate. A source excerpt
would repeat those facts without resolving another decision, so v2 adds no public excerpt.
The adaptation remains a static design task: no source or candidate execution, benchmark,
trial, implementation, skill edit, global registration, or commit.
