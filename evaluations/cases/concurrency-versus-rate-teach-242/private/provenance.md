# Provenance and adaptation

Actual map: evaluations/planning/source-problem-map.md, teach item 1, P2.
Technical source: https://github.com/sindresorhus/p-limit
Revision: a8a6fbec4e0e866d6d779b10889bb4f5567e70eb; files index.js and license (MIT).
Static source facts: resumeNext increments activeCount before scheduling run; run awaits result
then calls next after fulfillment or rejection; next decrements and resumes a queued item.
No rate gate appears in that path. Setter, context propagation, clearing, and map are out of scope.

Public queue facts and design note are original synthetic inputs, not upstream text or a claim
about p-limit's historical intent. They preserve the relevant slot lifecycle and remove API detail.
Public prose alone is CC0. Upstream MIT license is retained privately; method license is separate.
Method root: /Users/arpit/Developer/workflow/skills.
Method HEAD: 83bbf9d2a64c71875d5cce0c06ad967c212a2a04.
Read teach/SKILL.md, how/SKILL.md, why/SKILL.md, writing/SKILL.md, AGENTS.md and authoring.md.
Teach's small-question branch uses supplied runtime findings; a new how or why investigation is
unnecessary. Reading their methods preserves confidence and simple-scope behavior.

Lesson: reserve versus settlement is the relevant mechanism; held-job occupancy is not a rate
bound. Preserve the smallest complete explanation and natural stop, not a forced lesson stage.
Executable lifecycle guidance is inapplicable: this case requests no probes or launches.
Inspection only; no workload, candidate, model, benchmark, or source test executed.
Independent review pending; no freeze or global registration performed.
