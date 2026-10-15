# Manual static calibration

Complete anchors: reference/par/ANSWER.md and reference/near-miss/ANSWER.md.
Both REQUEST.md files are byte-identical to the public request. No model trials were run.

| Dimension | Par anchor | Near miss |
|---|---|---|
| Reductions | Par: explicit acquisition/copy/decode/parse counts | Par |
| Equivalence and lifetime | Par: request identity and terminal disposal | Below par: URL aliasing |
| Result preservation | Par: lexical text, fresh graphs, separate errors | Otherwise par |
| Lifecycle cost | Par: setup, lookup, disposal, transient memory, alternate | Par model reasoning |
| Verification and authority | Par: public checks and predictions only | Par proposed checks |

The near miss changes only the equivalence paragraph to reuse an active URL entry between distinct
requests. D's overlapping schedule deterministically contradicts this proposal: one body promise
cannot supply both n=1 and n=2. It still proposes the same checks, costs, fresh parses, error
handling, disposal and viable alternative. It does not add parse poisoning or graph mutation bugs.
Its per-request operation table is the intended isolated-request model, not a claim that aliasing
produces correct horizon results. D exposes the sole consequential defect regardless of speed.
No extra pass/copy is introduced by the defect; other cost and non-cost prose stays synchronized.
This is static anchor calibration, not runtime proof or evidence of model performance.

Valid alternatives include an owner that eagerly decodes once, lazily decodes once with a published
promise, or retains bytes briefly before releasing them under a valid transient budget schedule.
A defensive-copy parsed cache can pass only with explicit added copy costs and preserved ownership.
Immutable shared parses require the public approval-dependent adaptation and its full added costs.
Reject arbitrary URL/method/length keys, serialization as lexical text, late promise installation,
parse errors poisoning text, unpriced copies and cleanup that cancels another request.
