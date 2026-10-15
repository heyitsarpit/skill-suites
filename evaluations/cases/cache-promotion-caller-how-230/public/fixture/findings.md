# Supplied change-impact findings

Caller: change-impact coordinator assessing a proposal to replace a preview tile read
with a non-promoting lookup. Return current runtime facts; I own the combined assessment.

F1: The integration receives strings or null from read. No integration source is supplied.
This interface observation is supplied context, not a verified caller trace.
F2: In tiles.mjs, write updates a matching recent row without adding a row (lines 16-19).
F3: inspect returns cloned rows and a copied dropped ledger (lines 29-34).
F4: width is configured as 2 in this assessment. No expiry, callback, async work or clock exists.

Missing gap G1: Can an older hit itself fill recent, rotate generations and drop other keys?
Trace read through insert. Does a recent hit have the same effect? What survives afterward?
No source inspection, workload execution or integration test has been performed for G1.
Reuse F1-F4; inspect only the code needed for G1. Do not restart discovery.
