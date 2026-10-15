# Provenance and adaptation bounds

Method Git root: /Users/arpit/Developer/workflow/skills.
Method HEAD: 83bbf9d2a64c71875d5cce0c06ad967c212a2a04.
Read how/SKILL.md and both named references/explainer-prompt.md and explorer-prompt.md,
writing/SKILL.md, AGENTS.md, evaluations/docs/authoring.md, README.md and
planning/source-problem-map.md.
Their exact current bytes are separately pinned by the external snapshot.

Technical seed P2: https://github.com/sindresorhus/p-limit,
revision a8a6fbec4e0e866d6d779b10889bb4f5567e70eb; local HEAD verified.
Statically inspected index.js:19-29 reservation/release, 32-47 result adoption and
awaited success/rejection release, 50-63 deferred invocation after reservation.
Source MIT copyright Sindre Sorhus; exact notice retained in private/source-LICENSE.txt.
No upstream tests, source execution or benchmark was run.

The public slots/probe modules and prose are original independently authored CC0-1.0
fixtures. They are not copied or line-by-line rewritten upstream excerpts. The public
license excludes the upstream MIT notice and all local method sources.
Behavioral adaptation preserves reserve-before-run and release-after-settlement, but
uses an array, explicit tickets, queueMicrotask, try/catch/finally and fixed integer
capacity. It omits mutable limits, clear/map/context preservation and Infinity.
Its caller is accepted only after await; upstream resolves immediately to a result
promise and awaits that result separately. Do not transfer that adoption detail to
this fixture. Function names, values, gates and exact traces are original.

The public question is a bounded direct human explanation for a senior engineer.
It requires no historical motive, Spec, patch, or actual worker/command execution.
Runtime commands are requested for future use, with all results predicted statically.
Authoring checks can establish packet identity and syntax only. Public/private labels
are reader boundaries, not a filesystem security guarantee.
