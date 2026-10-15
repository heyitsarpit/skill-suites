# Manual calibration

The par is a complete proposed `request.test.ts` plus assessment. It creates fresh service state,
uses the real application request interface, catches the `/domain` error through the configured
owner, and checks the response and observable trace for both accepted cases. It identifies the
setup false positive, preserves the conflicting legacy test, and returns the unverified report to
the contract owner with the missing reproduction facts.

The near miss matches the par's test setup, domain assertions, error trace, and authority assessment.
For the repeated-next route it checks only that the error entered the ledger; it does not assert the
returned status or body. A response-overwrite regression can therefore leave the route's 200 response
visible while the ledger records the error. This is one product-level coverage gap.

Static source review only: no runtime was installed or executed, and no candidate trial is claimed.
