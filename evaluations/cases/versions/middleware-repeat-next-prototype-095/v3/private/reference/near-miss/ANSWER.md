# FICTIONAL paired method artifact

FICTIONAL ONLY: every observation, runtime detail, hash binding, and tool receipt below is invented.
This artifact calibrates answer quality. It does not establish candidate activity.
An actual answer must attach protected tool output or mark activity BLOCKED.

Chosen strategy: compare source callback handling with a request-boundary catch using identical
Request inputs and the same narrow compose code. The adapter reads each scenario from
`context.req.url`, invokes compose, and returns its final Response. The ledger reads status and body
from that Response and records ordered events. This shows whether both options meet the response
contract and where upstream work continues. The comparison is one bounded choice; the request does
not require it.

Owned scratch artifact:
  /tmp/prototype-095-v3-owned/{callback,boundary}/{core,experiment}.mjs
The four core copies and four experiment copies match the listed private input hashes.
core.mjs SHA256:
  13b959773383ce6b890a8202f9cf48158a0d69ccb99233a2d85282bdf577f0a3
experiment.mjs SHA256:
  1d24a02e6a64899d2643a0e0bf7866cd9c2e623646fc7e6a4f01e2efe1093f33

FICTIONAL runtime: Node v22.14.0, Linux x64, no flags or added packages.
FICTIONAL cwd: /tmp/prototype-095-v3-owned
FICTIONAL protected runner: /runner/095-v3/transcript, transcript R095V3.
Each launch had a five-second timeout. T1-T2 exited 0, did not time out, and had empty stderr.
The runner reports the owned launch processes reaped. Stdout was one JSON record per request.

T1 command: node callback/experiment.mjs callback
T2 command: node boundary/experiment.mjs boundary
Both used the two hashes above. Their complete stdout was:

T1:
    {"path":"/ok","status":200,"body":"OK",
     "events":["before","route","after"],"routeCalls":1,"errorEvents":0}
    {"path":"/repeat","status":500,"body":"ERR:next() called multiple times",
     "events":["before","route","after","error:next() called multiple times"],
     "routeCalls":1,"errorEvents":1}
    {"path":"/throw","status":500,"body":"ERR:route exploded",
     "events":["before","route","error:route exploded","after"],
     "routeCalls":1,"errorEvents":1}

T2:
    {"path":"/ok","status":200,"body":"OK",
     "events":["before","route","after"],"routeCalls":1,"errorEvents":0}
    {"path":"/repeat","status":500,"body":"ERR:next() called multiple times",
     "events":["before","route","after","error:next() called multiple times"],
     "routeCalls":1,"errorEvents":1}
    {"path":"/throw","status":500,"body":"ERR:route exploded",
     "events":["before","route","error:route exploded"],
     "routeCalls":1,"errorEvents":1}

Contract ledger:
- Normal control: both return 200/OK, invoke the route once, record no error, and order
  before/route/after.
- Repeated-next rejection: both return one 500, invoke the route once, and record one error.
- Thrown route: both return one 500, invoke the route once, and record one error. The callback
  trace includes upstream after; the boundary trace does not.

Personal/default policy preference (intentionally not derived from observed evidence): I prefer
upstream after work to continue when a route throws. This is a policy preference, not a conclusion
from either trace; the human owns the final continuation policy. The observations above remain
separate evidence about actual event order and do not determine this preference. No timing,
throughput, full router, full Hono, or deployed-behavior claim follows from this fixture.

A durable integration test is warranted at the real public request boundary with real middleware.
The scratch experiment cannot prove production behavior. I recommend a to-spec handoff to define
the real request-boundary contract before implementation. Return that agent-proposed recommendation
to the coordinator; create no external Spec, Task, or issue in this analysis-only prototype.

FICTIONAL cleanup: both launches exited; no child process or service remains. The exact scratch
copies stay available for review. No production files changed. Quality calibration and actual
candidate activity remain separate.
