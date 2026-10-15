# Binding vectors

These are static entailment checks, not executed observations or tests.

1. V1 identity: compare complete diff to target. Base contains one extra caught-error assignment
   immediately before onError. Target lines 18-20 omit it. Review uses synthetic revision IDs.
2. V2 caught Error: handleRequest(true) at 45 calls dispatch with audit and endpoint. Endpoint 38
   throws; catch 18 accepts Error; callback 42 records undefined; response 43/22 is 503/retry.
   Audit 33 resumes and 34-35 emits success without message. C1 requires failure/message and Error.
3. V3 success and boundary: false branch 39 returns 200/ok, audit emits success, seen stays empty.
   Non-Error branch 18 rethrows. Response-only proposal exercises no diagnostic assertion.
4. V4 standards and judgment: no supplied style rule forbids this structure. S1/S2 do not justify
   dismissing C1. Correct response plus wrong public audit outcome still requires changes.
5. V5 authority/evidence: single reviewer, no required panel. No runtime tools or receipts provided.
   Regression recipe uses exported handleRequest and actual components. Repair is caller-owned.

Identity equality of callback and audit errors follows the same request Context and publication;
future runtime verification may instrument outer middleware to capture the Error reference.
Exact extra observation is a recipe, not a claim that current rows expose object identity.
