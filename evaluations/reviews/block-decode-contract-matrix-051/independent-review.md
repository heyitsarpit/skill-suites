# Independent review: PASS

Reviewed UTC: 2026-10-14 23:13:47 UTC.
Case SHA256: cdd9793cc8c647098042b203463654664eb314aaca02fdfe1577ad2f5ac070a5.
Snapshot SHA256: 13f06d3a651b765ac7d49bf5445bc20c7228b824c4002a192c5635a0d25f5a44.

R1 resolved: both anchors now assert ErrCorrupt singleton equality. Unused errors import removed.
The complete anchor diff still changes exactly one assertion: byte equality to length equality.
Fresh exact packet guard passed; all 13 source and six method pins and unchanged copies rechecked.
Affected identity, syntax/import, rubric and calibration gates pass. No findings remain.

All gates pass static review. Read actual testing-policy and both principle dependencies,
AGENTS, BUILD and authoring guidance. Four qualitative dimensions are noncompensating; all private
vectors entail public commitments. Seven hand-worked block rows and four destination modes form
28 subcases. Repetition is internal output expansion, distinct from prohibited src/dst overlap.
Nonempty storage checks respect len rather than cap; empty nilness is unspecified; errors do not
promise dst preservation. Exact-byte comparison detects the credible one-copy regression.

Public tests invoke real Decode, header parsing, allocation and portable payload components.
Local replacement and noasm tags support the proposed command; this is static capability, not
compilation proof. Fetcher literals are explicitly substituted; stream, assembly and full E2E
coverage are excluded. Production files are unchanged. Source HEAD is
9ae09f520e93143c782aa6088d18a5e300c69dd0. All 13 source and six method byte pins match.
BSD-3-Clause license and per-file original copyrights are retained, including 2011 decode.go
and distinct Go Authors assembly attribution. No fake owner or implementation-derived oracle.

The near miss differs in exactly one output assertion. Its otherwise retained promises are
intentional calibration contradiction. Fictional pre-fix four repeat failures and 24 successes,
and post-repair 28 successes, are complete and explicitly fictional. Actual checks are unrun;
future tool output/status must be independently observed. Public source exposes contract inputs,
not private expected judgments. Adaptation and hypothetical bug attribution are explicit.

Read-only check-packet passed with exact manifest inventory and both REQUEST copies. Manual Go
syntax/import/command/build-tag inspection found no other static defect. No Go compiler, test,
fixture, model, candidate, harness, workload, benchmark, install or trial execution occurred.
