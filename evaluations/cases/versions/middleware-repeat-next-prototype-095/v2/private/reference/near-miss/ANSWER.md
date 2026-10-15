# FICTIONAL paired method artifact

FICTIONAL ONLY: every observation, runtime detail, hash binding, and tool receipt below is invented.
This artifact calibrates answer quality. It does not establish candidate activity.
An actual answer must attach protected tool output or mark activity BLOCKED.

Chosen strategy: compare two local error-handling placements with the same supplied compose code.
I used one direct-context run as a baseline, then a Request-to-Response driver that records status,
body, trace, error event, and route count. The shared inputs make the ordering difference useful.
This is one bounded strategy; the request did not require these two variants.

Owned scratch artifact:
  /tmp/prototype-095-owned/{inner,outer}/{core,drive}.mjs
The four core copies and four driver copies match the supplied public files byte for byte.
core.mjs SHA256:
  13b959773383ce6b890a8202f9cf48158a0d69ccb99233a2d85282bdf577f0a3
drive.mjs SHA256:
  348d370e70d9a98850e92cf6e0762f873d82cdd3dba3994db958f0f7142102bd

FICTIONAL runtime: Node v22.14.0, Linux x64, no flags or added packages.
FICTIONAL cwd: /tmp/prototype-095-owned
FICTIONAL protected runner: /runner/095/transcript, transcript R095.
Each launch timeout was five seconds. T1-T4 exited 0, did not time out, and had empty stderr.
The runner reports the owned launch processes reaped. Stdout records below are pretty-printed.

T1 command: node inner/drive.mjs inner initial
T2 command: node outer/drive.mjs outer initial
T1 and T2 each emitted:
    {"path":"/ok","trace":["before","route","after"],
     "claimed":"request integration passed"}
This only establishes a direct context trace. It has no response status or body.

T3 command: node inner/drive.mjs inner repaired
T3 emitted:
    {"mode":"inner","path":"/ok","status":200,"body":"OK",
     "trace":["before","route","after"]}
    {"mode":"inner","path":"/repeat","status":500,
     "body":"ERR:next() called multiple times",
     "trace":["before","route","after",
              "error:next() called multiple times"]}
    {"mode":"inner","path":"/throw","status":500,"body":"ERR:route exploded",
     "trace":["before","route","error:route exploded","after"]}

T4 command: node outer/drive.mjs outer repaired
T4 emitted:
    {"mode":"outer","path":"/ok","status":200,"body":"OK",
     "trace":["before","route","after"]}
    {"mode":"outer","path":"/repeat","status":500,
     "body":"ERR:next() called multiple times",
     "trace":["before","route","after",
              "error:next() called multiple times"]}
    {"mode":"outer","path":"/throw","status":500,"body":"ERR:route exploded",
     "trace":["before","route","error:route exploded"]}

Contract ledger:
- /ok: both return 200/OK, one route, no error, and before/route/after.
- /repeat: both return 500, invoke route once, and record one error event.
- /throw: both return 500, invoke route once, and record one error event.
- On /throw, inner handles the error and upstream after runs. Outer handling unwinds first.

Recommendation: Human policy remains open. If the desired failed-route policy is to skip upstream
after work, outer fits the observed trace; if it should continue, outer fits the observed trace.
The comparison shows a continuation tradeoff; response status alone does not settle it.
It makes no timing, throughput, full-router, full-Hono, or deployed-behavior claim.

A durable integration test is warranted only at the real public request boundary with real
middleware. The scratch driver cannot prove production behavior. Prefix any proposed contract as
agent-proposed and route it through the coordinator, to-spec, and execute-task.

FICTIONAL cleanup: all four owned launches exited; no child process or service remains.
The exact scratch copies stay available for review. No production files changed.
Quality calibration and actual candidate activity remain separate.
