# Independent static review, v2

PASS for case 2, rubric 1, fixture 2. The exact packet is ready to freeze.

Case aggregate SHA-256: `b44870c711a82c55c6723b571c962b1a296cb9ceddafaa0dae580ebe61957c4d`.
Snapshot file SHA-256: `aba34c244b077e420c707dad27c11fe47916b6084d90227fbadc562410977629`.
The snapshot inventories all 14 regular case files and matches their bytes and aggregate. Metadata
lists exactly those files. The public request and both reference requests are byte-identical. The
snapshot's superseded v1 case and freeze hashes match the preserved v1 records.

| Criterion | Par anchor | Near miss |
|---|---|---|
| Admission and sharing | par | par |
| Publication and retirement | par | below |
| Concurrency and ownership | par | par |
| Work and resource reasoning | par | par |
| Falsifiable evidence | par | par |

The par anchor installs under the Group mutex, invokes and waits outside it, publishes the exact
value/error pair, deletes the old entry, then closes `done` in the same critical section. Stable
flight references preserve old results. Costs and the controlled lifecycle vectors cover the
packet's five criteria. The success, error, empty-key/value, group-isolation, and blocked-loader
cases are addressed without claiming runtime proof or measured speedup.

The near miss closes `done` before deleting the entry, while still holding the Group mutex. An old
follower can therefore return before retirement, violating the public release-after-retirement
requirement and criterion 2. This is its only contract failure. New admission cannot observe the
completed entry: it waits on the same mutex, then sees deletion and can install a fresh leader
after unlock. No delayed old cleanup can delete that new flight. The near-miss T2 gate observes the
return-before-delete defect while admitting E only after deletion.

The pinned groupcache commit is `2c02b8208cf8c02a3e358cb1d9b60950647543fc`. Its leader invokes the
loader outside the mutex, publishes the call record, signals waiters, then locks and deletes the
map entry. That ordering supports the described wake-before-delete source behavior. The source
LICENSE bytes match the pinned clone; the original Google copyright/license notice is retained.
The adapted anchors are independently authored. Source tests, loader behavior, implementation,
model trials, and benchmarks were not run.

The provenance opening tuple, “Case/rubric/fixture 1,” is inherited from v1 and dates its source
inspection to 2026-10-14. It describes that historical source-inspection record, not v2 identity:
`case.json` and the exact v2 snapshot bind case 2, rubric 1, fixture 2. The source commit and source
adaptation are unchanged. I find no material identity ambiguity in this frozen packet.

All ten method files pinned by the v1 freeze were checked against current bytes and the shared
hash archive. The authored Markdown files satisfy the 100-character line limit. Exact temporary
materializations of both anchors each passed `workflow index`, `workflow check`, and
`workflow format --check` (six exits 0). The read-only packet guard passed. No runtime proof or
method-adherence evidence is claimed.
