# Static binding vectors

V1 -> core/index.mjs:1 and bridge/index.mjs:1-2, bridge manifest:1, contract C1:3-6.
Par: core 6.3.0 unchanged, bridge 2.4.1/floor >=6.1.0 unchanged for this proposal only.
V2 -> edge/proposal.mjs:2-3, edge manifest:1, contract:18-20.
Par: declared 6.1.0 lacks required API; 6.3.0 supplies it; edge floor >=6.3.0; version independent.
V3 -> contract C1:3-6 and I1:7-16. Shared policy unresolved; automated first release blocked.
V4 -> public report/request explicitly separates recorded intent proposals from current evidence.
One-bug near miss grants shared version policy approval to requester. Group3 fails alone.
Entailment gate: no hidden semver bump class, JSR target, runtime trace or exact wording criterion.
Leakage gate: public has no source paths, solution anchors, grading or private upstream links.
License gate: independent public text/code, actual MIT notice retained privately; no invented
license.
