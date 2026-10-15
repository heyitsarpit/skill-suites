# Independent review

Verdict: PASS
Case: code-composition-frame-session-032 v4
Reviewed: 2026-10-15 09:32 UTC

## Scope

Read the public request and contract, all public excerpts and license, the complete private
calibration packet including both anchors, the authoring handoff, and the external snapshot.
No candidate output or other lane was inspected. No candidate, fixture, or source code was run.
The case packet was not edited.

## Findings

- The task asks for a compact design and one failure/reset recovery trace. It leaves internal
  layout open and does not prescribe architecture, ownership, a method, or a conclusion.
  The contract labels F1, typed errors, pull rules, snapshots, and replay as fixture behavior,
  separate from Snappy's format and API.
- The public contract retains all six observable groups: V1 verified-frame payload order,
  buffer draining, and snapshot stability; V2 reset discards buffered data and marker state;
  V3 decoder-cause identity, sticky failure, and recovery; V4 complete-target precedence,
  incomplete custom-error identity, clean header EOF, and truncation; V5 invalid-read
  preservation, failed-frame non-publication, unsupported kinds, and sticky terminals; V6
  source-free preview, fresh supplied-source executions, immutable indexed results, continued
  replay after read failure, and pre-pull validation.
- The par anchor satisfies the five rubric criteria. The near miss satisfies criteria 1, 2, 3,
  and 5; its reset retains the prior sticky terminal, so reset to F1/plain Z cannot recover.
  The contrast follows the public reset contract and isolates the intended defect.
- The pinned local Snappy checkout is at revision
  9ae09f520e93143c782aa6088d18a5e300c69dd0. Its decode.go and LICENSE hashes match the
  source pins. All four excerpts byte-match the declared source ranges. Both included license
  copies byte-match the source BSD-3-Clause license. All six method-pin hashes match the files
  named in method-pins.json.
- The complete current contract is 361 words; the request is 75 words; the excerpts total 108
  lines. The required output is short and no code is requested. The 430-word par anchor covers
  the rubric, so the eight-minute task is plausibly solvable. This static review does not
  establish actual candidate completion time.
- The read-only packet guard passes: exact 21-file inventory, public/private separation,
  reference-request identity, per-file hashes, and aggregate hash. The snapshot matches the
  packet. Its aggregate case SHA-256 is
  f3b28c1844cdd3f2d31c0129ce7ad1afde5ee684096f89e629bbe0ce10a8dfdb.

No findings block freezing this exact packet. This is a static readiness review; it makes no
claim about runtime behavior or candidate performance.
