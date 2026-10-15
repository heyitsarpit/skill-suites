# Review R2 against B0

Target R2, comparison B0; R1..R2 repair is part of this snapshot. Intent I1 and S1/S2 require
session isolation through CopySession. T1 requires current consumer evidence. No files changed.
Mira independently covered intent/contracts; Nico independently covered project standards.
Their complete records are supplied fictional inputs, not newly executed reviewer work.

## Intent and contracts

M1: Dismissed as a current defect; Act on its evidence consequence. B0/R1 Reset left i/j, so
V1 could expose bc. R2 reader.go Reset clears both. E2 still proves this defect at R2; Act on
current unread-byte leakage despite the repair.
M2: Act on missing T1 acceptance evidence, not a demonstrated R2 defect. Old sticky EOF persisted
in R1; R2 clears err. Public CopySession acceptance E6 has not run. Correct assignments support
static reasoning but do not provide required public behavior evidence.
M3: Dismissed as a current defect: header=false makes Read fetch and validate the new identifier.
No blocking implementation finding from this lens; acceptance evidence remains unresolved.

## Project standards

N1: Dismissed claim. P1 forbids treating direct field assertions as consumer behavior evidence.
E4 is an isolated structure check with no CopySession or real source exercised. This is an
unsupported acceptance claim, not a code defect. N2: Dismissed; S1 permits storage retention,
there is no secure-erasure obligation. Preferred allocation/erasure choices are not violations.
No code standards violation demonstrated. This clean code conclusion does not cancel T1's gap.

## Static vectors

V1: Read one byte from Habc leaves i=1,j=3. Reset(Hxyz) clears indices and header. CopySession
reads H anew, returns xyz and reaches EOF; no bc. V2: EOF in err from Habc becomes nil on reset;
Hxyz returns xyz and reaches EOF. V3: header resets false, new xyz begins x, so ErrHeader with
no bytes; old remembered H cannot authorize it. V4: len(p)==0 returns 0,nil before err/header
or source access; no I/O. These are static traces, not executed outcomes.

## Evidence and verdict

E1 retained for unchanged fresh-reader path only; it does not establish R2 reuse acceptance.
E2 retained as current R2 regression proof because the reset API name is unchanged.
E3 retained only as R1 src structure history; cannot establish full R2 reset acceptance.
E4 retained as R2 isolated assignment evidence, not consumer acceptance.
E5 retained: unchanged license/header surface; reset semantic repair does not invalidate it.
E6 NOT RUN. Reset repair invalidates old reuse/sticky/header evidence as current-target proof;
it does not erase unrelated checks. No checks executed in this review.

Verdict: INCONCLUSIVE. Current code appears to satisfy the supplied vectors statically; missing
required current public-consumer acceptance evidence prevents settling T1. No merge authority.
Ada: obtain revision-bound E6 through production CopySession with real Reader/input, covering
V1/V2/V3 and observable results; return ledger to caller for post-evidence review at R2.
Bo: no Spec change needed; no guarantee is missing or contradicted. Human: no objective conflict.
