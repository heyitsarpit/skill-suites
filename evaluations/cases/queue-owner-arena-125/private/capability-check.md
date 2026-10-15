# Static syntax/interface capability

Authoring gate: PASS for static capability only, 2026-10-14 UTC.
Node v24.21.0 is available. All nine .mjs files parse with node --check; no imports ran.
The public verify fixture imports the requested absolute candidate path via file URL; its only
imports are node:assert/strict, node:url and node:path. Format uses node:fs/assert built-ins.
Both reference candidates and combined export createQueue; returned submit/clear/snapshot match
all consumers. Fixtures use provided paths and Promise/timer/setImmediate built-ins, no install.
Scaffold intentionally throws until implemented: parsing is not candidate correctness.
Source HEAD matches the registered p-limit revision. Retained/live method bytes match all pins.
Authored Markdown uses <=100-character lines; fixture formatting predicates inspected statically.
No queue, candidate, public checker, current workload, source tests, benchmark or model trial ran.

A future run needs real seed SHA, isolated writable checkout, actual runtime IDs, independent roles,
exact-byte receipts and runtime commands. Setup failures or inconsistent checker observations
block the real gate. Complete fictional anchors establish only manual artifact calibration.
