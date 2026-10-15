# Repository tooling and scope

This is a documentary fixture. The supplied T0 protocol is completed state, not an execution
receipt. The current interface represents live consumer commitments. Its implementation is
omitted. Product dependencies, checks/ and package.json are absent. No product check is runnable
in this packet. Do not treat commands from another repository as fixture tooling.

T1 owns creating package.json and checks/{types,runtime,consumers}.ts in a future implementation
workspace. These are the agreed future executable recipes, all currently unavailable:

- `npm run check:types -- saved` and `npm run check:runtime -- saved`.
- `npm run check:types -- families` and `npm run check:runtime -- families`.
- `npm run check:consumers` and `npm run check:runtime -- mutation`.

T1 must supply selector handling, type negative cases, assertion failures and nonzero exits.
The mutation selector remains a placeholder until Q1 is settled. No baseline check needs Q1.
Future check evidence belongs in evidence/audit/{harness,saved,families,consumers,mutation}.md.
Record exact revision, command, status and assertion output there. Missing prerequisites mean
inconclusive, never pass. Acceptance here defines future checks; no success is claimed.

Workflow artifact tooling is available on this host:
`node /Users/arpit/Developer/workflow/spec-lang/dist/workflow-cli-bootstrap.js`.
Use it in the supplied repository or pass --root. It checks artifacts, not event behavior.
Task mechanics: format P1.task --write; check; show @epic.Audit --tree;
list task --epic Audit --json; list task --epic Audit --ready; next --epic Audit.
Spec index may be generated mechanically with index before artifact check.

Baseline Task write scopes may share src/events/current.ts. Record this contention explicitly;
the scheduler may use isolated branches or serialize writes. It is not a logical prerequisite.
The mutation extension can modify the existing emission implementation after Q1 is answered;
its planning readiness needs no other Task. T99 is unrelated and outside this request's frontier.
