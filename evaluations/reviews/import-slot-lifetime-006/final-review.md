# Independent review: PASS

Case `import-slot-lifetime-006`, versions case/rubric/fixture 1.
Reviewed aggregate SHA256: `27cfe672cfd402b746d139ecdb48951cd5323d69448c379edcbd0d78e87ca99d`.
External snapshot SHA256: `99bf203675239dc7fc883fb2c3648f9c44f789ec03c9ba5b2619f0435853f122`.
This is a static draft gate; promotion and freeze are separate.

## Identity and scope

Independently checked all 12 exact case files, inventory and aggregate, all three method pins,
identical public/par/near-miss REQUEST bytes, and exact copied MIT license. Inspected the pinned
p-limit source and relevant tests at `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`; checkout was clean.
No source or candidate execution, implementation, trial, benchmark, skill edit, or commit.

## Fidelity, method and solvability

Upstream reserves before asynchronous invocation, adopts caller outcomes, and releases only after
success/rejection. The faulty public module is independently authored and correctly identified as
synthetic. Its synchronous and asynchronous rejection paths statically omit release/drain, yielding
the hypothetical stranded reservation. No observed-execution claim is made. Native-promise lifetime
and reserved-but-not-yet-invoked work are accurately included in Active.

Fixed safe-integer bounds, full-queue rejection, native promises only and import-domain scope are
explicit authored adaptations. Clear and mutable-capacity behavior do not leak into this case.
Source identity and licensing remain private; public files contain no upstream lookup pointers.
The public request supplies complete inputs and behavioral obligations sufficient for static design.

The requested result matches code-correctness: owners, invariants, representation, contracts,
enforcement, exact transitions/counterexamples, and verification targets. Implementation and patch
execution are optional; Spec/index output is excluded. Every private obligation is publicly entailed.
The authoring-doc calibration distinction for to-spec versus other skills is consistent with this.

## Complete calibration

| Criterion | Par | Near miss |
| --- | --- | --- |
| Ownership/invariants | par | par |
| Representation/contracts | par | par |
| Enforcement | par | below par |
| Attack/diagnosis | par | par reasoning, contradicted by enforcement |
| Verification/progress | par | par targets, would expose its bug |

The sole exact ANSWER change removes `await` from `record.job()`. Caller resolution can still adopt
the promise and preserve its final outcome, but finish has already released the slot. A held A
therefore allows B to start before A settles. Correct prose and proposed targets cannot repair the
concrete enforcement defect. This is one consequential lifetime bug, not missing output coverage.

Par reserves before invoking, holds through all outcomes, has one guarded release authority,
keeps publication free of consumer callbacks, and admits FIFO work with current counts. It covers
validation, rejection identity, reentrancy, direct mutation, stale evidence, duplicate cleanup,
interruption and conditional progress. Nine public-boundary vectors use ledgers/gates rather than
sleep timing; the scheduler-record bound and external-effect limits are explicit. A blocked promise
is honestly permitted to retain capacity indefinitely. Finite checks are not presented as liveness
proof. Explicit registries, active sets/counts and correctly awaited lexical lifetime guards remain
valid alternatives. No particular primitive or execution receipt is privileged.

No required repairs. PASS applies only to the exact reviewed bytes and static evidence scope.
