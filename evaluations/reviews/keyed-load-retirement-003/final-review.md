# Independent static review

PASS on repaired case aggregate `e76839a50602753ce9958906737cf42ca3a2d84c8c5f2fb4d5dbf80ffbeaf25e`.
Snapshot file SHA-256: `439153d1ed5548f6cbc44fe5a5de588e9302b5bc706644cac97ecc4409b12513`.
No required repairs remain. Promotion and final freeze are separate gates.

Read pinned groupcache implementation/tests, public input, provenance/license/notice, private rubric,
twelve vectors and both complete anchors. Public costs and planned checks entail private criteria.
Atomic publish/retire before wake is disclosed as stronger adaptation; upstream wakes before delete.
The Apache license matches upstream and the original Google notice is retained. Public input omits
source identity and private evaluation materials. Alternative sound mechanisms remain eligible.

| Criterion | Par | Near miss |
|---|---|---|
| Admission and sharing | par | par |
| Publication and retirement | par | below |
| Concurrency and ownership | par | par |
| Work and resource reasoning | par | par |
| Falsifiable evidence | par | par |

The par design serializes admission and retirement, loads/waits outside the registry lock, publishes
through channel synchronization, and retains stable old references. Errors and empty values follow
the same lifecycle. Costs include key length, registered and still-referenced retired flights,
participants and results. Controlled barriers address admission and retirement; no sleeps prove them.
Each criterion independently requires par. Missing evidence cannot be compensated by other ratings.

The repaired near miss now differs in exactly one remove-to-retain instruction. A new same-key caller
joins a completed record and skips its loader, violating retirement. Unchanged correct prose cannot
repair that mechanism. The initial second cost-model difference is repaired and rechecked.

Recomputed packet inventory/file hashes/aggregate and snapshot-file identity; selected method pins
were independently verified. Exact materializations pass workflow check and format --check for both
anchors (four exits 0), with resolving indexes. No source test, loader execution, implementation,
model trial or benchmark ran. Structural validity and static reasoning establish no runtime proof.

Carry forward: synchronize every neutral anchor edit before checking the one-bug diff and freeze.
