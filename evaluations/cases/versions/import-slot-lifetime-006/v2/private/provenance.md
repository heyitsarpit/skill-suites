# Provenance and adaptations

Source: https://github.com/sindresorhus/p-limit
Pin: a8a6fbec4e0e866d6d779b10889bb4f5567e70eb
Local cache: /Users/arpit/Developer/workflow/evaluation-sources/p-limit
License: MIT. Copyright Sindre Sorhus. Exact license copied to source-LICENSE.txt.
Planning source: evaluations/planning/queue-release-source-packet.md, read 2026-10-14.
Method: code-correctness/SKILL.md; relevant design-for-verification and testing-policy read.

Static evidence: index.js:19-29 reserves/releases slots; 32-47 adopts result and releases after
success or rejection; 50-63 reserves before asynchronous invocation; 70-75 exposes counts.
Planning packet records inspected test assertions at test.js:67-86,118-135,155-181. No source
application, tests, candidate, correction, or model attempt was executed for this case.

The public module and hypothetical trace were independently authored from behavioral obligations.
They are synthetic, not upstream code or an observed upstream failure. The candidate's failure
handler statically omits release and drain; this entails the described stranded-slot scenario.
The public module has no upstream name, link, implementation excerpt, or lookup path.

Adaptations: finite safe-integer capacity, finite pending bound, explicit QueueFullError, immutable
configuration, native promises only, document import domain, and a deliberately faulty module.
Upstream pending work is unbounded; these bounded obligations are authored requirements.
Clear, dynamic capacity, shutdown, persistence and cancellation are excluded. Prior queue case
concerns waiting clear-settlement; this case concerns Active lifetime across all task outcomes.

Evidence classes: source facts above are statically inspected; hypothetical trace is derived from
synthetic control flow; anchors and vectors are authored reasoning. Packet/hash checks establish
identity only. They prove no runtime correctness or model performance.

Redistribution: MIT notice retained privately even though no source implementation is public.
No copied source tests or application code are distributed. The synthetic packet and answers are
new dataset text/code; source behavior credit and licensing remain recorded here.

Version 2 replaces the public pre-interpreted failure trace with a controlled static input probe.
The expected trace remains private in the anchors and scoring material. The complete synthetic
candidate module is retained; its only source change removes an inline comment that disclosed the
defect. Executable statements, source pin, scope adaptations and license are unchanged. No
candidate, source application, test, or model trial was run while authoring v2.
