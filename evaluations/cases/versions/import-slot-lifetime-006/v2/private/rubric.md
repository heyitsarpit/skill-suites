# Rubric

Judge the proposal against public obligations. Every required criterion must reach par;
no aggregate compensation. Score each as below par, par, or above par. Above par is optional.
A patch or executed test is neither required nor sufficient. Accept sound unlisted representations.

- Ownership/invariants: One coherent slot/state authority; exclusive states and bounded counts;
  split or absent release authority, or no named observation points, is below par.
- Representation/contracts: Exact transitions, FIFO/bounds, validation and result identity;
  ambiguous rejection/admission, missing promise lifetime, or reentrancy is below par.
- Enforcement: Describes one owner transition that reserves before invoke, holds through
  settlement, and releases each outcome once. Cleanup leaks, early release, or swallowed errors are
  below par.
- Probe/diagnosis: Accurate static trace of the controlled A/B probe; identifies the rejection path
  that leaves A's reservation owned and B waiting, including the synchronous-throw route; gives
  minimal counterexamples and distinguishes return from settlement. Incorrect trace, unsupported
  execution claim, or no concrete defect evidence is below par. Address direct mutation, stale
  facts, duplicate cleanup and interruption; unsupported atomicity is below par.
- Verification/progress: Public ledgers/gates for listed behaviors, explicit fairness and storage
  bound. Private-only tests, sleeps, unrun pass claims, or unconditional progress are below par.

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
contract details in Agreed behavior supplement criteria 2/3. The Static probe supplies the
criterion 4 trace input. Attack and progress paragraphs supply criteria 4/5 obligations. No
private expectation adds an implementation or execution requirement.
