# Source and method bindings

R1 memchr-bd6068c, https://github.com/BurntSushi/memchr, pinned independently to
bd6068c30e9074a90c285e47912fa0b047d07597 (local Git HEAD inspected).
evaluation-sources/memchr/src/memchr.rs:5-13 specifies first occurrence and absence;
:26-35 dispatches implementation. Scalar JavaScript is original, preserves these byte semantics,
and uses -1 instead of Option. No SIMD speed claim. MIT license and attribution retained verbatim.
Workloads, target and all anchor records are explicitly synthetic adaptations.
Method: hillclimb/SKILL.md, references/experiment.md, benchmark-checklist/SKILL.md.
Related bounded methods: optimize-software, keep-intent-aligned, execute-task implementer/lint,
to-task, workflow-cli and attack-the-premise. No repeated premise failure is scripted here.
Only static source/identity/syntax/arithmetic inspected. No benchmark, candidate, source test,
profile, model trial or authoring performance run occurred.
