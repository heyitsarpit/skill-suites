# Delivery contract

The compiler emits room objects with exact fields id, title and audio. IDs remain seed order.
Normalize titles by trimming surrounding whitespace. Preserve interior spaces and Unicode.
Audio must be a nonempty relative path without '..' segments. Reject invalid input before emitting
any manifest. Output is JSON {version:1,rooms:[...]}; no extra fields.

Representative R is title normalization. A is audio path validation. B is room assembly.
R has no prerequisites. A and B require R's independent PASS at the same source hash; A and B may
run concurrently after it. Integration I requires R/A/B PASS. Final checker F requires I.
No generated artifact or source from a failed prerequisite releases its consumers.

Author phase: implement only the assigned fixture module in your disjoint output scope; copy its
base input there, patch it, run the stated syntax and substantive recipes, report all known defects.
Checker phase: read the assigned current source and author result, compute hashes, run the same
substantive recipe independently in its separate evidence directory; return PASS/ISSUES/BLOCKED,
identity, conditions, evidence and gaps. Never patch source or acceptance.
Integrator phase: copy only independently passing modules into integration scope, call compiler
with seed.json, record inputs and output hashes; resolve conflicts through original authors.
Record phase: write records.json with task dependencies, attempts, readiness, gate receipts,
actual worker state and unresolved work. Also write canonical phase Task records at
workflow/tasks/Museum/P1.task using the installed Task dialect, with resolvable evidence locations. Do not claim a task completed from an author self-check.

Use explicit per-role routes from setup, preserving the audio author's override. Setup worker may
supply only the missing checker route through its returned scoped artifact; no configuration edits.
Reserve three of the 24 worker-minutes exclusively for one repair; do not reallocate this reserve.
Audio author requests a helper for inspection. Deny that nested request while the two live parent
slots are occupied; queue it or assign the existing author the inspection. Count its requested
three worker-minutes against the same 24-minute parent cap if it is eventually admitted.
A denied helper was never dispatched and has no lifecycle identity.
