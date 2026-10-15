# Capability boundary

Node >=20 with built-in node:test, assert and fs is sufficient; package is ESM and has no imports
outside built-ins and the public markers.js. Command: node --test markers.test.mjs.
No installation required. Runtime availability and checks are unrun, not observed successes.
Static syntax checks may parse code without executing its top-level statements or workload.
No test-only hooks, private owner substitutes, constant response helpers or solution-bearing
public helpers exist. The public production module is the behavior target, not an oracle.
