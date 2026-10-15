# Independent static provenance

Authoring actual UTC: 2026-10-15 10:36:15 UTC.
Successor: middleware-repeat-next-prototype-095, case version 2, rubric version 2,
fixture version 1. V1 packet and review receipts remain unchanged.

Source: https://github.com/honojs/hono
Pinned commit: 588ec13fa68ea44fed1b5e1b503341db2bf09d70.
Local checkout: evaluation-sources/hono; HEAD matched the pinned commit and status was clean.
Source file: evaluation-sources/hono/src/compose.ts.
Source SHA256: 6c49ae86221a98c855ee8d3a4178ff85ffb6791154637be0c7f75e74541d61fd
License: MIT; copyright 2021-present, Yusuke Wada and Hono contributors.
License file SHA256: a6ab98e5c77b9070c443eaff2ff81034a6f8cc05a7524d5098eb0f24defa0115
The packet license is byte-identical to the pinned checkout's LICENSE.

Source facts: compose rejects a repeated dispatch, catches Error through onError when provided,
and assigns a returned handler response. The fixture omits router and finalization behavior.
The outer request boundary is an experimental wrapper, not an upstream Hono guarantee.

Public core.mjs and drive.mjs are byte-identical to v1. All private fictional executable copies
are byte-identical to those public files. The anchors show one possible bounded experiment; they do
not establish actual execution.

Method bindings are in method-pins.json. Pins match the archived method bytes and inspected live
skill bytes. Static checks cover source identity, packet and method hashes, Markdown width, and
syntax guards. No candidate, workload, benchmark, source test, or production code was run or
changed. The source registry was not edited.
