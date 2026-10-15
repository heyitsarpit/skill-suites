# Independent review: keyed-load-retirement-003 v3

Verdict: **PASS**. No blocking repairs remain for case 3, rubric 2, fixture 3.
The reviewed case aggregate is
`4e58f91f1886c8c21395340a1541b31cc99e7296b45e0606a2426bc6c187e481`.
The snapshot file SHA-256 is
`cd4514463dcb1de2f59c7bb9078656f2c1e222a4fa5dfe0ec10ed6c58ff87bb5`.

The v3 snapshot inventories all 14 regular packet files. Recomputed per-file hashes,
file sizes, file set, and aggregate match. The public request is byte-identical to both
anchor requests, and both indexes are byte-identical. The author note's ten changed-file
hashes match the exact v2-to-v3 diff. All authored Markdown lines are at most 100
characters.

The v1 and v2 archived packet hashes and snapshot bindings still match their frozen
manifests. V3's `supersedes` case and freeze hashes match v2; v2's predecessor case hash
matches v1. The v3 case, rubric, and fixture versions are 3, 2, and 3 respectively.

The public request scores observable behavior rather than a mandated internal design.
It specifies active same-key sharing, exact results, fresh work after completion, old-result
stability, and independent progress across keys. Lines 71–74 explicitly leave record shape,
synchronization primitive, caller-role names, and publication sequence open, and ask for a
materially different viable design. These are behavior requirements, not architecture leakage.
The rubric evaluates the same obligations and accepts unlisted synchronization strategies.

The par anchor meets all five rubric criteria. Its table-based realization is labeled
illustrative, preserves each participant's result, gives fresh work after completion, and
discusses a per-key actor/mailbox alternative. The near miss is below only on criterion 3:
it permits a later call to reuse a completed result while earlier callers remain pending.
The public request forbids that reuse and requires the later call's loader to run. Its other
mechanism and evidence remain consistent with criteria 1, 2, 4, and 5. The calibration
describes this same single contract defect.

The pinned source clone is clean at
`2c02b8208cf8c02a3e358cb1d9b60950647543fc`. Static inspection confirms the provenance:
`singleflight/singleflight.go:42-61` installs under the mutex, runs the loader outside it,
releases waiters, then deletes the entry; `singleflight/singleflight_test.go:41-52,55-84`
checks error identity and duplicate sharing. The duplicate test uses a 100 ms sleep; the
fixture instead plans controlled observations. The public contract accurately identifies
fresh work after result availability as a stronger behavior. The full Apache license is
byte-identical to the pinned source license, and the Google copyright/license notice is
retained. No upstream source code or identifiers appear in the public request.

Both exact anchor materializations passed `workflow index`, `workflow check`, and
`workflow format --check` (six exits 0). The review is static: no source tests, loader
implementation, candidate/model trials, or benchmarks ran. No runtime guarantee is claimed.
