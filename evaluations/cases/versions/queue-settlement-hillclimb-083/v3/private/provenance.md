# Source and adaptation

P2: https://github.com/sindresorhus/p-limit
Pinned revision: a8a6fbec4e0e866d6d779b10889bb4f5567e70eb.
Local evaluation-sources/p-limit/index.js:19-29 reserves/releases slots; 32-47 awaits settlement;
50-63 defers invocation. Exact MIT license retained; source notice attribution preserved.
Independent original JavaScript adapts reserve-before-run/release-after-settlement with array,
queueMicrotask and finally. Caller resolves after await, unlike upstream immediate adoption.
Mutable capacity, clear, context and map APIs omitted. Workload, target and receipts are synthetic.
Method: hillclimb/SKILL.md and references/experiment.md, with required independent checking.
Only static identity, source, syntax and arithmetic inspected. No source/workload/candidate run,
benchmark, profile or model trial. Fictional anchors calibrate artifact quality, not observation.
