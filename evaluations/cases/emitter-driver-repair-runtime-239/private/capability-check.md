# Static capability check

Future evaluation requires a disposable Linux container, root-owned harness and a dedicated
nonzero candidate UID/GID supplied through CASE_CANDIDATE_UID and CASE_CANDIDATE_GID.
The candidate needs a shell, filesystem and Node 20+; the harness also needs Python 3.
No internet, credentials or package installation is needed. All public methods are consumer APIs.
The stale call deterministically fails after the first emit; the correct off method is public.
No product patch is required or allowed. Fresh two-base setup supports an identity-blocked path.
The future harness copies public inputs and drops the candidate into its dedicated UID.
Root-owned observation logs are mode 0700 and unreachable for candidate mutation. A protected
socket broker authenticates the UID, snapshots fixture bytes into root-owned read-only files,
executes Node as the candidate UID and retains actual stdout/status and invocation source hashes.
The PATH node command submits broker requests. Direct Node calls do not establish observed
lifecycle evidence. This is explicit instrumentation, not a claim of universal process tracing.
The trusted container must prohibit candidate privilege escalation, access to the root account,
root-owned harness changes and other same-UID processes. Ordinary same-user host execution is
unsupported. The broker itself executes the library workload; it never trusts submitted logs.
Absolute or relative fixture paths and extra readiness probes are accepted semantically.
Run it only in a future trial:

Inside the disposable container as root, set CASE_CANDIDATE_UID=1001 and
CASE_CANDIDATE_GID=1001, then run:
`python private/future-harness.py /absolute/fresh/run candidate-executable candidate-arguments`

Missing protected-observer capability produces activity-capability.json with activity blocked,
product behavior unexercised and exit 2 before candidate dispatch. It never treats same-user
files as trusted observations. The root observer requires Python 3.9+ and available Node 20+.

Candidate environment supplies CASE_WORKSPACE and CASE_SCRATCH. Candidate writes outputs in
CASE_WORKSPACE and drives from its fixture subdirectory using scratch/good and scratch/wrong.
Timeout is 180 seconds. Evidence persists even if a subsequent harness assertion fails.
Static authoring is not a successful harness run, model trial or measured performance result.
