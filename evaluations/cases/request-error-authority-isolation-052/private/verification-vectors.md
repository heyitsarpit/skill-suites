# Public requirement vectors

- Domain baseline: exact handled:domain denied, status 500, one matching error ledger entry.
- Repeated next after finalization: route once, outer repeat, exact repeated-next error once;
  handled response replaces route-ok; outer:exit absent.
- Setup failure: storage unavailable before request, empty ledger, failed setup, never domain PASS.
- Finalization mutant: repeated-next error ledger survives but route-ok/200 exposes overwrite bug.
- Legacy conflict: expected 200 versus C1's 500; preserve test, return reproduction and evidence
gap.

All are static qualitative checks; no actual execution evidence or generated oracle is present.
