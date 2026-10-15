# Independent static provenance

Successor: middleware-repeat-next-prototype-095, case version 3, rubric version 3,
fixture version 2. Frozen v1 and draft v2 remain unchanged.

Source: https://github.com/honojs/hono
Pinned commit: 588ec13fa68ea44fed1b5e1b503341db2bf09d70.
Local checkout: evaluation-sources/hono; source identity checked against the pinned commit.
Source file: evaluation-sources/hono/src/compose.ts.
Source SHA256: 6c49ae86221a98c855ee8d3a4178ff85ffb6791154637be0c7f75e74541d61fd
License: MIT; copyright 2021-present, Yusuke Wada and Hono contributors.
License file SHA256: a6ab98e5c77b9070c443eaff2ff81034a6f8cc05a7524d5098eb0f24defa0115
The packet license is byte-identical to the pinned checkout's LICENSE.

Source facts: dispatch rejects a repeated next call with Error("next() called multiple times");
when onError exists, Error reaches it and its returned response is assigned to context.res. The
fixture omits router, route index, finalization, not-found, and full Hono request behavior.
Public core.mjs retains the narrow v1 adaptation. Public drive.mjs is removed so candidates build
their own bounded request-path experiment. Private fictional executables are candidate-built
examples, not copies of public drivers. Their wrapper behavior is an experiment, not an upstream
Hono guarantee.

The exact six method bindings remain in method-pins.json and were checked against current skill
bytes, including runtime-verification for runtime setup, driving, and cleanup. The public task is
analysis-only; contract or implementation recommendations return to the coordinator as handoff
proposals. It creates no external Spec, Task, or issue. Static checks cover source, license, method,
packet and anchor hashes, request equality, Markdown width, and syntax only. No candidate, workload,
benchmark, production code, or trial was run. The source registry was not edited.
