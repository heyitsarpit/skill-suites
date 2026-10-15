# Independent review: queue-endpoint-checklist-audit-077 v5

**Status: HOLD. Trial readiness: false.**

## Findings

V5 removes the named method framing and the numbered five-part diagnostic sequence from v4. It
also omits the earlier corrected-command recipe, prescribed endpoint, equivalent-work gate, and
the v2 conclusion that zero pending work does not establish completed exports. The request now
asks for an audit, recommendation, reasons, evidence limits, and a fair release gate without
prescribing their order or content. It does not name either target skill.

One answer-bearing inference remains at public/request.md:70: “The deadline is a diagnostic bound,
not B's completion time.” This tells the candidate how to interpret the 2,000 ms result, repeating
the earlier leak about treating pending counts or promise creation as evidence of completed
exports. Remove that sentence. Keep the raw statement that B's E gate is not reached by 2,000 ms,
the 2,000 ms ledger, and the generic instruction not to infer unreported results.

The other statements in the synthetic contract and record remain labeled as fictional inputs.
They preserve the supplied callback path, promise and queue contract, timer boundary, pool settings,
counts, sampling histories, profile/resource observations, and validation results. They do not
give a release verdict or corrected commands.

The v5 rubric matches the open-ended task. The par anchor is source-accurate and satisfies each
dimension. The near-miss has the intended single consequential error: it says resolving with
result fulfills the caller immediately with a promise object. Calibration identifies this same
error and accepts equivalent wording and verdicts. The rubric does not require a fixed section
order, derived rates, ratios, corrected commands, or an unreported B completion time.

## Evidence checks

- V5's public request and both private reference requests are byte-identical. Its 14-file packet
  inventory is exact, and all listed sizes and hashes match.
- Recomputed packet aggregates match every version snapshot: v1
  36e5f46e85d2de4c082a0a20fc62cd801a9ad31aeaa233a3232ed60cfd819354; v2
  5e7dd90f073c152eb4f92a00b67952090fcfca5e6977da524fe55670080073d1; v3
  cd96e90ee7a5678c57bc4d0e9cb386a078e0a8fd56d833d6d5b74c9e4131a6cf; v4
  f085783d2186f04ef030854bdcf56cf1267ebcba2a5834797d44a7453eaa110f; v5
  0ce3a97ab73a0f57823cae8280bdfe47e98ed5d4ee29e6360cf6038cee009c2b. The v5 metadata
  supersedes the exact v4 aggregate. Each prior packet remains intact against its recorded
  snapshot.
- The p-limit checkout is at pinned revision a8a6fbec4e0e866d6d779b10889bb4f5567e70eb.
  Its index.js hash is
  edde12a4a4dbdbe8d27161cdd0853db0bab435d5dc6c15f9f4dedc27ee9bca60. Both excerpt blocks
  exactly match the pinned source lines 32–48 and 77–89. Public and private MIT license copies
  match the source license byte for byte; SHA256 is
  5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3.
- The historical method pins name benchmark-checklist and explain-the-number. Their recorded
  hashes match the current skill files. V5's public request contains neither method name.
- The v5 request remains not ready until the explicit deadline interpretation is removed; all
  underlying time, count, and consumer-gate observations can remain unchanged.
- Arithmetic is consistent: 1,200 objects at 1,000 bytes equal 1,200,000 bytes; 1,200 minus
  12 is 1,188. The earlier medians are both 12 ms, with range widths 2 and 4 ms, so the stated
  gap rule fails. The later medians are 12 and 6 ms, with range widths 2 and 1 ms, so it passes
  for that later submission interval. A's E median is 1,220 ms, within 1,218–1,222 ms; the
  stated disjoint service and validation categories sum to 1,220 ms. No changed protocols are
  pooled and no throughput or ratio is required.
- The source excerpt, public license, and supplied source/contract/observation section are
  byte-identical to v4. All authored Markdown lines are at most 100 characters.

The review read v5's private rubric, calibration, vectors, provenance, and assigned anchors, plus
prior public requests and version hashes. It did not read prior-version answer files or run product
code, tests, benchmarks, candidates, or fictional commands.
