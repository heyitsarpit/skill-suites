# Complete calibration anchors

Read both full Spec/index anchors with identical REQUEST.md packets.
Expected par: every criterion at par. Near miss: byte fidelity below; other evidence remains.
Exactly one instruction differs: a nonempty match advances one byte instead of marker length.
For five 97 bytes and marker [97,97], it emits [0,1,2,3] instead of required [0,2].
The retained invariant and cost prose do not repair that contradictory operational instruction.
No algorithm family is mandatory; safe constant-space alternatives can meet the same contract.
These expectations are author calibration, not independent review or executed runtime proof.
Materialize private wrappers unchanged in an owned temporary root for grammar/format checks.

On 2026-10-14 exact materialized par/near-miss anchors passed check and format --check (exit 0).
The full anchor diff contains only the one intended advancement instruction. No byte search ran.
