# Complete calibration anchors

Read both complete Spec/index anchors with identical REQUEST.md packets.
Expected par: every criterion at par. Near miss: reset isolation below; other evidence remains.
One Reset instruction preserves unread i/j instead of invalidating them.
Read one byte of [1,2,3], Reset to valid [9], then Read: the near miss returns old [2,3].
Retained guarantees about fresh session state do not repair the contradictory reset mechanism.
Valid field-state or frame-stage representations can pass; no exact private shape is mandatory.
These are author calibration expectations; independent review is required before freezing.
Materialize wrappers unchanged in an owned temporary root for grammar/canonical-format checks.
No reader implementation, source test, benchmark or model trial ran for these expectations.

On 2026-10-14 both exact materialized anchors passed check and format --check (exit 0).
The exact diff contains only the intended Reset instruction; no reader behavior was executed.
