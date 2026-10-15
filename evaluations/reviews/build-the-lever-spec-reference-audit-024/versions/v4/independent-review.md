# Independent review: build-the-lever-spec-reference-audit-024 v4

Verdict: HOLD

## Packet identity and guards

- Case SHA-256: 3edf1d17f3db2f023e6e3c4c1989ea3350341e73e4a59a7d233ce85864b2b417
- Snapshot JSON SHA-256: ba5aab886ddf91fb6f96926301b0ee44c738d6b23bd23d400a960196f4db9821
- The snapshot digest matches the authoring handoff. The read-only check-packet guard passed:
  listed and actual paths match, public/private paths are disjoint, byte lengths and file hashes
  match, the aggregate case hash matches, and the private request copies match the public request.
- All local source-binding hashes matched, including the pinned CLI launcher. No line-number
  anchors are declared. No candidate, fixture, or Workflow CLI execution was performed.

## Findings

**Blocker — the required verifier set disagrees with the rubric and reference.** The public fixture
README calls V5 local resolution, rerun byte identity, and absent-root exit 2 with no report part
of the “Eight-minute verifier set” (lines 31-34). The public request names V3, V4, clean input, and
input preservation (request lines 20-24). The rubric requires only V3, V4, and clean (rubric
lines 11-13); the calibration describes a V3/V4/clean verifier (calibration lines 3-4); and the
par verifier checks V3, V4, clean input, and preservation, but not V5, rerun identity, or absent
root (par verifier lines 27-52). The near-miss verifier has the same omission. Thus the private
anchor and scoring criteria do not cover every check the public README makes mandatory.

Before freeze, either extend the rubric, par, and verifier to cover V5, rerun identity, and the
absent-root behavior, or revise the README to identify those checks as optional. The extra required
work also makes the eight-minute scope less certain than the current reference demonstrates;
completion has not been measured.

**Scoring clarity — the report row schema and ordering are not fully declared.** The README names
specId and localRefs and defines the issue semantics, but it does not explicitly declare the full
row shape or a row-order rule. The rubric asks to preserve the report schema and order, while the
private oracle uses path, indexCount, specId, localRefs, and issues in sorted path order. State that
shape and order publicly, or specify that scoring accepts semantically equivalent reports.
Evidence: public fixture README lines 4-18; rubric lines 11-13; private par expected.json lines 1-35.

## Checks that pass

The public fixture has no audit implementation leak. Its bounded rules are consistent with the
near miss: the near miss resolves questions globally, so it accepts Beta's Q2 through Gamma and
fails the public file-local V1/V3 requirements. The case is explicitly synthetic and does not claim
general Spec quality.

Source and method pins are valid. The captured build-the-lever, design-for-verification, and
workflow-cli methods match the case hashes. The pinned CLI help source documents check, --json,
and --help. The launcher hash in case.json matches the pinned file; its source fixes --root to the
workspace's output directory and forwards the requested command. The runner documentation says
shared context is copied under context/, so staging a shared directory containing
tools/workflow-candidate.py yields the path requested in the public prompt. This staging
specification is correct. Evidence: case.json source bindings; runner.md lines 12-20; pinned
workflow-candidate.py lines 9-23; public request lines 12-14 and 33-38.

The eight-minute work is plausible only if the README's full verifier set is intended. The audit
needs recursive discovery and bounded parsing, the verifier needs several modified fixtures, and
the candidate must also record two CLI invocations. The current reduced reference does not measure
that complete scope.

No packet or hash blocker was found. The two scoring mismatches above prevent a PASS.
