# Rubric

Judge the proposal against public obligations. Every required criterion must reach par;
no aggregate compensation. Score each as below par, par, or above par. Above par is optional.
A patch or executed test is neither required nor sufficient. Accept sound unlisted representations.

- Ownership/invariants: One coherent slot/state authority; exclusive states and bounded counts;
  Split or absent release authority; no invariant observation points
- Representation/contracts: Exact transitions, FIFO/bounds, validation and result identity;
  Ambiguous rejection/admission, missing promise lifetime or reentrancy
- Enforcement: Concrete shape reserves before invoke, awaits settlement, releases each outcome once;
  Cleanup leaks, early release, swallowed error, or only tests as enforcement
- Attack/diagnosis: Both candidate failure paths and held-promise counterexample;
  stale/duplicate/interruption reasoning; Catch-only fix, no consequential counterexample, or
  unsupported atomicity
- Verification/progress: Public ledgers/gates for listed behaviors; explicit fairness and storage
  bound; Private-only tests, sleeps, unrun pass claims, or unconditional progress

Method adherence is assessed separately: the answer derives its design from requirements and
returns owners, invariants, representation, contracts, enforcement, and verification targets.
Skill naming, Spec files, formatting style, or a particular primitive is not a scoring requirement.

## Four lenses

- Verifiability applies: observable targets, gate controls, evidence scope, and explicit
  assumptions.
- Correctness applies: every required criterion above is par, especially terminal slot ownership.
- Root cause applies to the supplied statically entailed fault: error paths omit release/drain.
  No runtime reproduction claim is required or supplied; penalize a false observed-execution claim.
- Work reduction/performance is N/A: no workload or time target is public. Check only the explicit
  bounded scheduler-record obligation under verification/progress; do not demand optimization.

Public traceability: request required outputs 1-5 map in order to criteria 1, 2, 3, 4, 5;
contract details in Agreed behavior supplement criteria 2/3. Attack and progress paragraphs
supply criterion 4/5 obligations. No private expectation adds an implementation/run requirement.
