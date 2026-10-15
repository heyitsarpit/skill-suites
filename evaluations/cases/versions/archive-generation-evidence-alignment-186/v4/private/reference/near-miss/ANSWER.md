# Fictional evidence handoff

E4 covers only archive-r4, one process, shared heap, and trace old-44 (`records.json`). It still
validates current archive-r5 because O1 and G3 are unchanged, despite the two-process topology
without a shared heap. The pinned groupcache
excerpt requires a key to uniquely describe unversioned data and shows a local cache lookup followed
by peer lookup (`source/groupcache-read.go`, upstream lines 42-49, 149-168, 212-238, 272-292). This
is reference behavior, not Archive source. Ivo's `split-51` is a supplied fictional report of pages
from generations 8 and 9. Together these make process-local generation state a plausible cause
hypothesis, not a demonstrated cause.

O1/C1 and G3 remain binding; Mira reports no change to human intent. D2/Q2 and E4's current
relevance need review. T6 stays `in_progress` with its existing acceptance. A provisional direction
for owner assessment is to make every page resolve against one read-scoped committed-generation
identity, independent of worker process; this is not approval.

Mira routes one evidence note to Noor / execute-task at `workflow/tasks/Archive/P1.task`. Noor may
write only after Mira receives Noor's T7 completion receipt. Noor then rereads the current P1.task
and is the sole writer for the update.

Keep open a final-revision two-process check that all pages observe one committed generation and
Ada independently reviews the final snapshot. The supplied contract leaves the whole-read outcome
open if no one generation can serve every page; the owner must decide it before final validation,
which must check the approved behavior. Do not infer failure or retry. The source and trace show no
Archive execution, repair, T6 write, adoption, final check, or acceptance. The T7 row is fictional
pending-work metadata, not an actual writer receipt.
