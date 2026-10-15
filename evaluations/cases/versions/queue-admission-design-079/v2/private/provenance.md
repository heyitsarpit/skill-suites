# Source facts and independent adaptation

Source ID: `p-limit-a8a6fbe`, https://github.com/sindresorhus/p-limit
Pinned revision: `a8a6fbeec4e0e866d6d779b10889bb4f5567e70eb`.
Supplied excerpt: `index.js` lines 19-89. The v2 public excerpt is checked byte-for-byte against
those lines. The MIT license is supplied with the excerpt; its SHA256 is
`5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3`.

Visible source facts: the code increments active count before dequeue/run; the run path resolves
the caller with the function's promise, awaits that promise through success or rejection, and then
decrements active count and resumes queued work; enqueue uses an internal resolve function for
asynchronous execution context; active and pending count accessors are defined. The excerpt does
not specify the imported queue's representation, capacity, allocation or cost. No source defect is
claimed.

The job IDs, consumers, workload, admission cap, descriptors, buffers, budgets, cost charges,
baseline and alternatives are fictional planning adaptations. They are not p-limit behavior, test
results or measurements. The case introduces a finite waiting bound and document resource model
as explicit scenario requirements. The source excerpt is a grounding reference for selected
lifecycle behavior only.

The v1 packet's answer-bearing ring recipe and arithmetic have been removed from the public
request. The v2 task asks candidates to derive costs from the same fictional charges and choose a
contract-valid representation. No implementation, benchmark, source test, candidate, trial,
skill edit or commit is part of this authoring task.
