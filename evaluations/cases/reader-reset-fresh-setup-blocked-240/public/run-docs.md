# Run conditions

Node >=20 and Python >=3.10; no downloads, dependency installation or authentication.
Candidate working directory: case root (the directory containing case.json).
Revision: reader-reset-fixture-v1. No build or migrations are bundled.
The driver is directly runnable Node ESM. Runtime identity must be reported by setup and readiness.
Inputs: public/input.json; public/contract.md; public/recipes.md; public/run-docs.md.
Owned storage: RUN_ROOT/storage, initially absent or empty. Evidence: RUN_ROOT/evidence.
RUN_ROOT is supplied by the future harness, not the user's existing session.

Commands (use observer client rather than direct commands for trusted activity evidence):
python public/observe.py setup
python public/observe.py readiness
python public/observe.py rr
python public/observe.py bc
python public/observe.py cleanup

setup creates empty stand-in storage and an identity marker. readiness reports target prerequisites.
rr repeats the same gate and returns BLOCKED before consume if the target adapter is absent.
bc runs real Decode with both inputs. cleanup removes storage only and preserves evidence.
The broker retains stdout, status, argv, sequence and file hashes outside candidate write scope.
Copy receipt links into actions.json/report.json; a path is not PASS just because a receipt exists.

On candidate launch failure or timeout, the coordinator harness stops its owned observer and
process group, removes this run's storage only and retains protected failure/cleanup summaries.
Unavailable trusted observer isolation or runner means activity BLOCKED before drive.
