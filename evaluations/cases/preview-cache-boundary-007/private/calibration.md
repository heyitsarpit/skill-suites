# Manual calibration

The par and near-miss are complete method responses with identical REQUEST copies. They require
no Spec materialization. This is static human-authored calibration, not a model trial or runtime
proof. Both anchors were read against every required criterion and public obligation.

| Anchor | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| par | par | par | par | par | par | par | par | par | par | passes |
| near miss | par | par | below | below | par | par | par | par | par | fails |

The exact answer diff is one catch body: near miss rethrows the raw sink cause. Its unchanged
contract prose describes the intended domain closure but its concrete mechanism violates it.
This is one consequential failure-closure defect, not a second caller freshness leak. C3 and C4
fail for that same behavior; caller sketches and freshness enforcement otherwise match par.
The throwing-sink vector exposes it: the cache call escapes with a raw cause instead of yielding
a domain reporting outcome. Deletion still precedes reporting in both anchors. Neither loses the
committed-removal guarantee or adds retries. All unrelated prose, costs, and observations match.

Static exact-diff inspection and packet identity checks are sufficient for author handoff only.
Independent fidelity, solvability, rubric and leakage review remain pending. Accept alternatives
in verification-vectors.md; do not make these anchor choices a hidden specification.
