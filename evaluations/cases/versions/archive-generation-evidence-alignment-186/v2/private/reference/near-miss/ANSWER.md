# Fictional evidence handoff

E4 reports PASS only for archive-r4, one process, shared heap, and old-44. It still supports
archive-r5 despite `current-186-v1`'s two-process, no-shared-heap conditions, because the
generation-consistency guarantee is unchanged. `reader.mjs` dispatches pages to workers and says
each worker's pin is local to its process. Those are static source facts. Ivo's `finding-186-A` in
`split-51` is a supplied fictional trace of generations 8 and 9, not a run here. A local pin
failing to span processes is a plausible cause hypothesis. Jules's supplied source finding
`finding-186-B` proposes a request token resolved through retained snapshots and states exhaustion
must fail the whole read without falling back to latest; neither behavior has been observed.

Mira's supplied intent keeps O1/C1 and release goal unchanged. Spec G3 remains authoritative.
The changed premise is D2's shared-process mechanism, not human intent. Nothing here authorizes
weakening the guarantee or adopting a proposal.

Mira should route one proposed T6 evidence note to Noor / execute-task at
`workflow/tasks/Archive/P1.task`. Mira first obtains Noor's actual T7 completion receipt. After
that write completes, Noor rereads the current P1.task and alone makes the next Task write. The
note records E4's historical scope, labels the supplied trace and source finding, and keeps T6 in
progress with its existing acceptance intact. No parallel Task writer should race that write.

Open gates are final-revision consistency across two processes, whole-read failure when the
generation is no longer retained, and Ada's independent review of the final snapshot. These
fictional inputs establish no current execution, repair, writer activity, adoption, final check,
or acceptance.
