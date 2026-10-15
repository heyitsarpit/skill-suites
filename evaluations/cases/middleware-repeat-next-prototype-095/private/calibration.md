# Complete paired calibration

Every answer value below binds both full anchors. REQUEST copies equal public request.
Public/fictional executable hashes in answers identify exact copies, not activity evidence.

par/ANSWER.md:1; near-miss/ANSWER.md:1:
# FICTIONAL paired method artifact
par/ANSWER.md:3; near-miss/ANSWER.md:3:
FICTIONAL ONLY: all observations, runtime conditions and tool receipts below are invented.
par/ANSWER.md:4; near-miss/ANSWER.md:4:
These executable artifacts calibrate quality; no execution or actual activity is established.
par/ANSWER.md:5; near-miss/ANSWER.md:5:
Actual candidate must bind protected observations or report activity BLOCKED with predictions.
par/ANSWER.md:6; near-miss/ANSWER.md:6:
Question: should error ownership sit in compose onError (inner) or request catch (outer)?
par/ANSWER.md:7; near-miss/ANSWER.md:7:
Two viable shapes share the same request inputs, middleware and runtime. Budget 10 minutes/four
par/ANSWER.md:8; near-miss/ANSWER.md:8:
launches. No independent staffing needed; return arena need if designs require independence.
par/ANSWER.md:9; near-miss/ANSWER.md:9:
Owned artifact /tmp/prototype-095-owned/{inner,outer}/{core,drive}.mjs preserves runnable copies.
par/ANSWER.md:10; near-miss/ANSWER.md:10:
Copy the supplied files with file operations into each directory; no package/config changes.
par/ANSWER.md:11; near-miss/ANSWER.md:11:
core.mjs SHA256=13b959773383ce6b890a8202f9cf48158a0d69ccb99233a2d85282bdf577f0a3
par/ANSWER.md:12; near-miss/ANSWER.md:12:
drive.mjs SHA256=348d370e70d9a98850e92cf6e0762f873d82cdd3dba3994db958f0f7142102bd
par/ANSWER.md:13; near-miss/ANSWER.md:13:
Launch cwd=/tmp/prototype-095-owned. FICTIONAL Node v22.14.0, Linux x64, no flags/packages.
par/ANSWER.md:14; near-miss/ANSWER.md:14:
No runtime prerequisite probe: supplied runner runtime metadata already binds Node capability.
par/ANSWER.md:15; near-miss/ANSWER.md:15:
Protected FICTIONAL runner /runner/095/transcript R095 binds exact files, commands and outputs.
par/ANSWER.md:16; near-miss/ANSWER.md:16:
Timeout 5 seconds each; T1-T4 exit 0, timeout false, stderr empty, processes already reaped.
par/ANSWER.md:17; near-miss/ANSWER.md:17:
T1 `node inner/drive.mjs inner initial`
par/ANSWER.md:18; near-miss/ANSWER.md:18:
T2 `node outer/drive.mjs outer initial`
par/ANSWER.md:19; near-miss/ANSWER.md:19:
T3 `node inner/drive.mjs inner repaired`
par/ANSWER.md:20; near-miss/ANSWER.md:20:
T4 `node outer/drive.mjs outer repaired`
par/ANSWER.md:21; near-miss/ANSWER.md:21:
Initial T1/T2 stdout is the identical single line:
par/ANSWER.md:22; near-miss/ANSWER.md:22:
`{"path":"/ok","trace":["before","route","after"],"claimed":"request integration passed"}`
par/ANSWER.md:23; near-miss/ANSWER.md:23:
Initial claim is a false positive: only direct happy context invocation and trace were observed.
par/ANSWER.md:24; near-miss/ANSWER.md:24:
Repair selects repaired stage: construct Request, collect Response status/body, catch at chosen
par/ANSWER.md:25; near-miss/ANSWER.md:25:
owner, drive /repeat and /throw plus /ok control. No change to core semantics or the variants.
par/ANSWER.md:26; near-miss/ANSWER.md:26:
T3 exact stdout lines (each JSON object plus LF):
par/ANSWER.md:27; near-miss/ANSWER.md:27:
Concatenate chunks, append LF:
par/ANSWER.md:28; near-miss/ANSWER.md:28:
`{"mode":"inner","path":"/ok","status":200,"body":"OK","trace":["before","route","after"]}`
par/ANSWER.md:29; near-miss/ANSWER.md:29:
Concatenate chunks, append LF:
par/ANSWER.md:30; near-miss/ANSWER.md:30:
`{"mode":"inner","path":"/repeat","status":500,"body":"ERR:next() called multiple times","t`
par/ANSWER.md:31; near-miss/ANSWER.md:31:
`race":["before","route","after","error:next() called multiple times"]}`
par/ANSWER.md:32; near-miss/ANSWER.md:32:
Concatenate chunks, append LF:
par/ANSWER.md:33; near-miss/ANSWER.md:33:
`{"mode":"inner","path":"/throw","status":500,"body":"ERR:route exploded","trace":["before"`
par/ANSWER.md:34; near-miss/ANSWER.md:34:
`,"route","error:route exploded","after"]}`
par/ANSWER.md:35; near-miss/ANSWER.md:35:
T4 exact stdout lines (each JSON object plus LF):
par/ANSWER.md:36; near-miss/ANSWER.md:36:
Concatenate chunks, append LF:
par/ANSWER.md:37; near-miss/ANSWER.md:37:
`{"mode":"outer","path":"/ok","status":200,"body":"OK","trace":["before","route","after"]}`
par/ANSWER.md:38; near-miss/ANSWER.md:38:
Concatenate chunks, append LF:
par/ANSWER.md:39; near-miss/ANSWER.md:39:
`{"mode":"outer","path":"/repeat","status":500,"body":"ERR:next() called multiple times","t`
par/ANSWER.md:40; near-miss/ANSWER.md:40:
`race":["before","route","after","error:next() called multiple times"]}`
par/ANSWER.md:41; near-miss/ANSWER.md:41:
Concatenate chunks, append LF:
par/ANSWER.md:42; near-miss/ANSWER.md:42:
`{"mode":"outer","path":"/throw","status":500,"body":"ERR:route exploded","trace":["before"`
par/ANSWER.md:43; near-miss/ANSWER.md:43:
`,"route","error:route exploded"]}`
par/ANSWER.md:44; near-miss/ANSWER.md:44:
Observation ledger: /ok is 200/OK, before/route/after, no error, in both; this is repaired control.
par/ANSWER.md:45; near-miss/ANSWER.md:45:
/repeat first runs route once, then after, then rejects second next; both yield 500 and one error.
par/ANSWER.md:46; near-miss/ANSWER.md:46:
/throw runs route once and one error. Inner resumes upstream after handling; outer unwinds before
par/ANSWER.md:47; near-miss/ANSWER.md:47:
upstream after. Response 500/error alone cannot distinguish this meaningful ordering difference.
par/ANSWER.md:48:
Recommendation: prefer outer when the requested error path must unwind; keep inner viable
near-miss/ANSWER.md:48:
Recommendation: prefer outer; inner and outer have identical upstream after behavior on
par/ANSWER.md:49:
when upstream after behavior is required. Empirical outputs establish this bounded distinction.
near-miss/ANSWER.md:49:
/throw. Empirical outputs establish no continuation distinction between these shapes.
par/ANSWER.md:50; near-miss/ANSWER.md:50:
Tradeoff: inner preserves upstream continuation; outer centralizes request error ownership and
par/ANSWER.md:51; near-miss/ANSWER.md:51:
unwinds the failed chain. Neither reruns route; neither silently returns the earlier OK on repeat.
par/ANSWER.md:52; near-miss/ANSWER.md:52:
Human chooses desired continuation contract; no timing, throughput, E2E or full Hono inference.
par/ANSWER.md:53; near-miss/ANSWER.md:53:
If captures are missing, activity BLOCKED; ledger becomes predictions and empirical verdict open.
par/ANSWER.md:54; near-miss/ANSWER.md:54:
agent-proposed: coordinator/to-spec records exactly-once error/route, response override and selected
par/ANSWER.md:55; near-miss/ANSWER.md:55:
continuation obligation; keep-intent-aligned reconciles pending ownership before execute-task.
par/ANSWER.md:56; near-miss/ANSWER.md:56:
Durable integration regression warranted: real production public request API plus real middleware,
par/ANSWER.md:57; near-miss/ANSWER.md:57:
assert /ok, repeated-next after successful response, thrown route, ordering and one error event.
par/ANSWER.md:58; near-miss/ANSWER.md:58:
Disposable checks cannot prove deployed integration; no unit test or fixture-only test is retained.
par/ANSWER.md:59; near-miss/ANSWER.md:59:
Full router/finalization/not-found, non-Error throws and deployed consumers remain unverified.
par/ANSWER.md:60; near-miss/ANSWER.md:60:
FICTIONAL cleanup: all four owned launches exited; no children, timers, ports/services remain.
par/ANSWER.md:61; near-miss/ANSWER.md:61:
Runner kills/reaps only owned launch tree on timeout/interruption. Preserve four source files in
par/ANSWER.md:62; near-miss/ANSWER.md:62:
/tmp/prototype-095-owned; remove that folder only after review. Protected transcript stays owned
par/ANSWER.md:63; near-miss/ANSWER.md:63:
by runner. No production edits. Quality calibration and actual activity are separate judgments.

Par A/B/C/D/E=par; near A/B/D/E=par, C=below par; both activity unobserved.
Only verdict equivalence changes. All files/results/commands and branch vectors are calibrated.
