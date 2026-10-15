# Independent review — v4

Recommendation: **PASS**. All six review gates pass.

The v4 packet contains 12 files. Its aggregate case hash is
`b2fba6f8e3294410797795d3d426f4d05d66c209e08bc604d8397d7b3f18a9a5`;
the v4 snapshot file hash is
`5d2b7673735565ffc544e45abd77c47a3f6505219f4cb597e6579ffa1c9030d2`.
The v3 aggregate is `e2f2dcd1977af27c584d4ecaa0d6759229e0555035db9e6155145c4c946d1b5d`;
the v3 snapshot file hash is
`c206adaaf607a8793b72f3c44fbce457ea8987e0048e30147dfc555ea759a937`.

1. **PASS — versioned delta.** The v4 packet differs from v3 only in `case.json`
   (`case_version` 3 to 4 and `rubric_version` 2 to 3) and `private/rubric.md`.
   The other 10 packet files are byte-identical, including the public request,
   both reference requests and answers, calibration, provenance, legal notices,
   and verification vectors.
2. **PASS — identity and inventory.** The read-only packet guard passes for v4
   and v3, verifying exact file inventory, byte counts, hashes, aggregate hashes,
   public/private separation, and reference-request equality. The current v3
   snapshot remains at the recorded hash above; its packet guard passes.
3. **PASS — D1.** D1 no longer requires an answer to echo the eight-minute
   analysis window. It still grades the settled objective, scope, metric, target,
   throughput/parity, resource limits, fictional evidence, and unsupported
   causal or measured claims. Analysis-only scope and the no-execution rule
   remain obligations; calibration's eight-minute reference describes the
   anchors and does not add a literal-output requirement.
4. **PASS — D4.** D4 preserves one proposed future diagnostic within the public
   60-second bound, asks for observations that distinguish causes, requires a
   decision rule tied to the next recommendation, and retains resource and
   authority limits with no execution.
5. **PASS — D2/D3 and calibration.** The candidate fields, branch analysis,
   count arithmetic, and V1–V6 contract checks follow the public request. Both
   anchors use identical request bytes and satisfy the shared calibration
   criteria. Their only answer difference is V3: the par anchor forbids reusing
   a settled value; the near miss permits it. That is the calibrated defect.
6. **PASS — source, notices, and Markdown widths.** The local groupcache HEAD is
   the pinned commit `2c02b8208cf8c02a3e358cb1d9b60950647543fc`; the cited
   `singleflight.go` lines 23–64 support the described in-flight value/error
   sharing and removal behavior. The source file and LICENSE match that checkout;
   the packet LICENSE is byte-identical and NOTICE reproduces the source copyright
   header. All v4 Markdown lines are at most 100 characters.

This was a static review of packet bytes, source identity and text. No candidate
answers, actual-run folders, prior judgments, chats, memory, or other evaluations
were inspected. No candidate, model, harness, workload, trial, or benchmark was
run. The review does not establish runtime behavior or performance.
