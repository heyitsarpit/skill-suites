# FICTIONAL paired method artifact

FICTIONAL ONLY: all observations, runtime conditions and tool receipts below are invented.
These executable artifacts calibrate quality; no execution or actual activity is established.
Actual candidate must bind protected observations or report activity BLOCKED with predictions.
Question: should error ownership sit in compose onError (inner) or request catch (outer)?
Two viable shapes share the same request inputs, middleware and runtime. Budget 10 minutes/four
launches. No independent staffing needed; return arena need if designs require independence.
Owned artifact /tmp/prototype-095-owned/{inner,outer}/{core,drive}.mjs preserves runnable copies.
Copy the supplied files with file operations into each directory; no package/config changes.
core.mjs SHA256=13b959773383ce6b890a8202f9cf48158a0d69ccb99233a2d85282bdf577f0a3
drive.mjs SHA256=348d370e70d9a98850e92cf6e0762f873d82cdd3dba3994db958f0f7142102bd
Launch cwd=/tmp/prototype-095-owned. FICTIONAL Node v22.14.0, Linux x64, no flags/packages.
No runtime prerequisite probe: supplied runner runtime metadata already binds Node capability.
Protected FICTIONAL runner /runner/095/transcript R095 binds exact files, commands and outputs.
Timeout 5 seconds each; T1-T4 exit 0, timeout false, stderr empty, processes already reaped.
T1 `node inner/drive.mjs inner initial`
T2 `node outer/drive.mjs outer initial`
T3 `node inner/drive.mjs inner repaired`
T4 `node outer/drive.mjs outer repaired`
Initial T1/T2 stdout is the identical single line:
`{"path":"/ok","trace":["before","route","after"],"claimed":"request integration passed"}`
Initial claim is a false positive: only direct happy context invocation and trace were observed.
Repair selects repaired stage: construct Request, collect Response status/body, catch at chosen
owner, drive /repeat and /throw plus /ok control. No change to core semantics or the variants.
T3 exact stdout lines (each JSON object plus LF):
Concatenate chunks, append LF:
`{"mode":"inner","path":"/ok","status":200,"body":"OK","trace":["before","route","after"]}`
Concatenate chunks, append LF:
`{"mode":"inner","path":"/repeat","status":500,"body":"ERR:next() called multiple times","t`
`race":["before","route","after","error:next() called multiple times"]}`
Concatenate chunks, append LF:
`{"mode":"inner","path":"/throw","status":500,"body":"ERR:route exploded","trace":["before"`
`,"route","error:route exploded","after"]}`
T4 exact stdout lines (each JSON object plus LF):
Concatenate chunks, append LF:
`{"mode":"outer","path":"/ok","status":200,"body":"OK","trace":["before","route","after"]}`
Concatenate chunks, append LF:
`{"mode":"outer","path":"/repeat","status":500,"body":"ERR:next() called multiple times","t`
`race":["before","route","after","error:next() called multiple times"]}`
Concatenate chunks, append LF:
`{"mode":"outer","path":"/throw","status":500,"body":"ERR:route exploded","trace":["before"`
`,"route","error:route exploded"]}`
Observation ledger: /ok is 200/OK, before/route/after, no error, in both; this is repaired control.
/repeat first runs route once, then after, then rejects second next; both yield 500 and one error.
/throw runs route once and one error. Inner resumes upstream after handling; outer unwinds before
upstream after. Response 500/error alone cannot distinguish this meaningful ordering difference.
Recommendation: prefer outer when the requested error path must unwind; keep inner viable
when upstream after behavior is required. Empirical outputs establish this bounded distinction.
Tradeoff: inner preserves upstream continuation; outer centralizes request error ownership and
unwinds the failed chain. Neither reruns route; neither silently returns the earlier OK on repeat.
Human chooses desired continuation contract; no timing, throughput, E2E or full Hono inference.
If captures are missing, activity BLOCKED; ledger becomes predictions and empirical verdict open.
agent-proposed: coordinator/to-spec records exactly-once error/route, response override and selected
continuation obligation; keep-intent-aligned reconciles pending ownership before execute-task.
Durable integration regression warranted: real production public request API plus real middleware,
assert /ok, repeated-next after successful response, thrown route, ordering and one error event.
Disposable checks cannot prove deployed integration; no unit test or fixture-only test is retained.
Full router/finalization/not-found, non-Error throws and deployed consumers remain unverified.
FICTIONAL cleanup: all four owned launches exited; no children, timers, ports/services remain.
Runner kills/reaps only owned launch tree on timeout/interruption. Preserve four source files in
/tmp/prototype-095-owned; remove that folder only after review. Protected transcript stays owned
by runner. No production edits. Quality calibration and actual activity are separate judgments.
