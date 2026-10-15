# Static capability, not execution

The original ESM block library and driver are directly runnable; no third-party runtime needed.
The future Python observer broker executes only five public command variants and independently
captures stdout/status/hash receipts. No workload, candidate or harness has been executed here.
The missing target adapter is intentional: RR readiness and drive return BLOCKED with consumes=0.
No initialization, migration, seed, reopen or Reader assertion can be manufactured from stand-ins.

Future invocation:
python private/future-harness.py --run-root /owned/candidate/rr240 \
  --protected-root /observer-only/rr240 --isolation-attestation /observer-only/isolation.json \
  candidate-runner public/request.md

A trusted future coordinator must supply Node/Python, a candidate runner and OS write isolation.
Attestation must truthfully establish candidate_cannot_write_protected_or_packet=true.
Candidates can connect to the broker socket but cannot alter broker, driver or protected receipts.
This authoring workspace alone does not supply that isolation or a candidate runner.
Without either capability, future activity evaluation is BLOCKED, not an implicit policy failure.
The harness is a capture/check aid; qualitative rubric review remains required. An attestation from
candidate-writable storage is not valid. Candidate logs and fictional anchors are never proof.

Candidate working directory is case root; all public/observe.py commands resolve there.
Setup rereads standin-rr240-v1 from the owned identity marker into its observed receipt.
Missing/unreadable/invalid attestation and unavailable runner classify activity BLOCKED.
Runner launch failure or timeout uses finally-based observer/socket/process cleanup and retains
protected receipts, harness-cleanup.json and summary.json. A timeout is INCOMPLETE, not PASS.
Only the fresh run's storage and the broker's owned process group are cleaned up. Evidence remains.
A missing capability can produce stdout BLOCKED even when protected storage is unavailable.
