# Source fidelity review

Verdict: ISSUES. One low-risk reference issue; no semantic or fair-solving blocker found.

Reviewed on 2026-10-14. Case, fixture, and rubric version: 1.
Scope: static source and dataset inspection only. No source tests, app, evaluation, benchmark,
reference oracle, dependency installation, or solver answer ran. No investigator notes or trial
transcripts were consulted. The supplied private calibration file was reviewed as dataset content.

## Finding

1. Low risk: provenance contains non-resolving source paths.
   `private/provenance.md:11` declares that all source paths are clone-relative.
   Lines 20 and 37 use `linear-router/router.ts`; line 31 uses `hono.mts`.
   These files actually reside at `src/router/linear-router/router.ts` and
   `benchmarks/routers/src/hono.mts`. The cited facts agree with those files.
   Root cause: directory context is abbreviated despite the explicit path convention.
   Risk: a mechanical reference check or reviewer following an exact path cannot locate evidence.
   Repair: expand those paths. This affects traceability, not the public matching contract.

## Checks that pass

- Retained behavior agrees with `LinearRouter`: ordered all-match results; ALL compatibility;
  duplicate registrations; independent named captures; first repeated name wins; reserved names;
  literal equality or exactly one appended slash; nonempty named segments; global wildcards;
  terminal wildcard base and slash boundary. All public examples and private vectors are correct
  by static inspection. No HEAD fallback is imported.
- Root `//`, rejection of repeated trailing slashes, `__proto__`, and `/assets//` follow from
  the implementation. Provenance correctly separates these derivations from explicit tests.
  The common trailing-slash rejection is skipped for this router; its own test confirms acceptance.
- Excluded optional parameters, regex, middle stars, bare-prefix stars, and mixed named/star
  forms are explicit. The bounded language avoids upstream unsupported-path behavior.
  String handlers, flat output, valid-input grant, and immutable snapshots are declared adaptations.
  Source `add` remains available after `match`; no false upstream immutability claim appears.
- The public packet defines sufficient values, language, lifecycle, outputs, examples, and costs
  without the clone. It exposes no upstream brand, private scoring anchors, or required algorithm.
  Prototype-safe lookup is a necessary output guarantee; it does not force a particular encoding.
  Prepared scans and conservative selection both remain eligible designs.
- Workload sizes and mix are explicitly synthetic. No observed bottleneck, numerical speedup,
  executed proof, or production distribution is claimed. The source benchmark demonstrates
  registration before matching; it is not evidence for the synthetic sizes or performance gains.
  Source lock matches the checkout commit. The copied MIT notice matches the source byte-for-byte.

## Snapshot

Source HEAD: `588ec13fa68ea44fed1b5e1b503341db2bf09d70`.
Source checkout status was clean. SHA-256 values follow.
Case paths below are relative to `skills/evaluations/cases/route-candidate-index-001`.

```text
case.json
d17ce688b5cec308f257d7a3f2932d885e7273dd41bb5ef7b735fa5883dc1c61
public/request.md
3bcf6372a12298399883a80c1271baea68a7675884139a3b1046f98003b35264
private/provenance.md
4be87385c396773bfa89f330489acb156b77aeea2e49e4579b5fb9676d40423e
private/rubric.md
31bfae8886a7960d27b8dbbc3b2536db386bb21602dbf2808b4bb56b5c48b37b
private/calibration.md
946bdedb3ed08ced55cf38767daacce0a6d060638ff2018d4ad22eb35a357d88
private/verification-vectors.md
ba10437251bd4db8d954a2bd4331a25e3408de94601dc87d1d6a9e9a261291e7
private/source-LICENSE.txt
a6ab98e5c77b9070c443eaff2ff81034a6f8cc05a7524d5098eb0f24defa0115
skills/evaluations/sources.lock.json (repository-relative)
8c20ef90ab8403b94c885c075dd16934b2a8ebd2abcd40d40f8defa55eb5d481
```

Source paths below are relative to `evaluation-sources/hono`.

```text
src/router/linear-router/router.ts
8762fc40a0452a08fa387146a58128cacaae1cd19cd8847f19d8752b34130b2b
src/router/linear-router/router.test.ts
e20bf2e7a7af991675e78fbf43131b35d1bd40897524639e1a57edd384303d93
src/router/common.case.test.ts
b05828972eea5a9740713548176c0181d3fb66f99012ff06e4393e410bca77ff
LICENSE
a6ab98e5c77b9070c443eaff2ff81034a6f8cc05a7524d5098eb0f24defa0115
```

## Author repair recheck, 2026-10-14

Verdict: PASS. The low-risk reference finding is resolved.
This verdict supersedes the original verdict for the repaired snapshot only.

Scope: reread the changed provenance, rubric, and calibration files; verify public packet hash,
actual skills Git root, source lock path, pinned clone HEAD, and clean clone status.
No tests, trial, app, benchmark, oracle, or reviewed-file edits ran.
The original review and hashes above remain historical evidence.

The absolute clone path is correct. The skills Git root is
`/Users/arpit/Developer/workflow/skills`; `../evaluation-sources/hono` resolves correctly there.
The source lock's `../../evaluation-sources/hono` resolves correctly from `skills/evaluations`.
Provenance now expands the router and benchmark source paths. Calibration uses the full router
path, with an unambiguous subsequent `same file` reference. No unresolved source path remains.
The added rubric decision rule and static calibration probes introduce no new source claims.
The public contract is unchanged. Source HEAD remains
`588ec13fa68ea44fed1b5e1b503341db2bf09d70`; its checkout remains clean.

Rechecked SHA-256 values; case paths are relative to the case directory:

```text
private/provenance.md
d8582a8e39c28bdcd20a070cfc5fc715b64dd5931de5eb80dc127ce3d628837e
private/rubric.md
250e83b20ec7f35e372c9fec8f86eae5a08de8638256df88d98b7fad4350fbfb
private/calibration.md
bfe47a4c68b5ca63b7c2ed2ae203a73535edf797abf1d959129146716fed7521
public/request.md
3bcf6372a12298399883a80c1271baea68a7675884139a3b1046f98003b35264
```
