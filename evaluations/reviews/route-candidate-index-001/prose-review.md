# Prose conservation review

Verdict: ISSUES. Static review of all four before/after documents; no case solving or execution.
Original snapshot: `/var/folders/wk/8mfcwq6565j1ldx8ghpclqrh0000gn/T/eval-prose-before-y3t2zhzk`.

## Required repairs

1. **README.md:22,29–31 — removed authoring obligations.** Original explicitly excluded evaluation
   framing and judge materials from public packets, required skill-specific scoring, named four
   principle packages with applicability conditions, and exempted candidates from reading/naming
   packages solely for grading. “Self-contained public problem,” leakage review, and generic
   principle names do not preserve those instructions. Restore the explicit constraints and
   conditional applicability, especially root causes only for supplied reproduced failures.
2. **private/rubric.md:23,27 — changed ownership/order anchor scope.** Original below anchor
   penalized caller-freezing assumptions *without addressing aliasing*; current wording penalizes
   caller-freezing assumptions without that qualification. Original above anchor required reviewing
   “any candidate/order restoration protocol”; current wording requires order restoration outright.
   Restore the qualifications so an enforceable ownership boundary or inherently ordered scan is
   not disadvantaged for avoiding an unnecessary mechanism. Calibration.md:33–34 likewise loses
   “without copying or another enforceable ownership boundary.” Replace “Readonly is insufficient”
   with “a readonly annotation alone is insufficient”; runtime-enforced ownership remains valid.
3. **private/rubric.md:41,51–52 — weakened explicit anchors.** Treating output-proportional work
   as constant was explicitly below, separately from omitting output costs; that distinction is
   gone. Criterion 5 par required boundary and interaction vectors plus separation of future
   evidence from static reasoning; only interaction vectors remain explicit. Restore these
   requirements. Public obligations and the general proof caution reduce risk but do not conserve
   the independent criterion anchors. Also retain explicit freedom from verbosity/template grading
   in the opening, and that proposed measurements are not required execution.
4. **README.md:9 — ambiguous execution status.** “No evaluation ... exists” can deny the dataset
   that this document catalogs. Original said execution had not started and trial readiness was
   unproved. Say no evaluation has been executed; retain the unproved-readiness qualification and
   that existing passes concern static fidelity/design only.
5. **Source wrapping/readability — avoid orphan fragments.** rubric.md has standalone “ratings”
   (4), “rejection,” (16), and “paths,” (43); request.md has “evidence.” (11), “discarded.” (25),
   “values.” (62), and “work.” (111). These mechanically stranded words break source reading flow.
   Rewrap complete clauses. Compressed rubric labels such as “empty rejection” also lose the
   explicit object “capture”; restore it rather than requiring inference.

## Preserved and consistent

Public declarations, admitted syntax, root/slash/wildcard behavior, case, methods/ALL/no HEAD,
registration order/duplicates, handler-local captures, first-name wins, reserved own keys,
immutable lifetime/alias prevention, examples, synthetic workload sizes, varied-path requirement,
construction/memory/request/output costs, alternatives, uncertainty, and the Spec-only/no execution
boundary remain. No public evaluation framing was introduced. All public examples remain valid
under the stated language; unchanged examples still match the unchanged vectors statically.

Five independent criteria and below/par/above levels remain. All-five plus binding-public acceptance,
no averaging, inconclusive missing evidence, future runtime proof, and root-cause N/A remain.
Calibration retains a viable prepared scan, conservative uncertain-candidate passage, exact local
capture checks, ordering/duplicates, memory/amortization accounting, wrong-result probes, and
sound-unlisted-family fairness. The copied reference outline is one permitted example, not a new
public copying mandate. Near misses still map to binding public requirements; a below rating still
requires revision. No algorithm is mandatory. No runtime/model performance is established.

## Snapshot counts and hashes

Whitespace word counts include Markdown/code tokens. SHA-256 identifies reviewed bytes.

| File | Lines before / after | Words before / after | SHA-256 before | SHA-256 after |
|---|---:|---:|---|---|
| `README.md` | 83 / 44 | 549 / 239 | `41635d7ed3eefa5705c60b4fd172fcd19e0db1407b7e1de83a2d88f301d8c853` | `85967f9c69428ca7a9caee5efb57458402593fb1c15c677ed6735b79269df364` |
| `cases/route-candidate-index-001/public/request.md` | 118 / 114 | 877 / 768 | `3bcf6372a12298399883a80c1271baea68a7675884139a3b1046f98003b35264` | `b974f8910867a27a309eee362d5547659ffd99808d22c797e87d38b91b996f04` |
| `cases/route-candidate-index-001/private/rubric.md` | 73 / 62 | 631 / 386 | `250e83b20ec7f35e372c9fec8f86eae5a08de8638256df88d98b7fad4350fbfb` | `3dc845d076bb993ec8dfc2413c26bd8c2c1e853bb21af35adc994a9f1e5c3591` |
| `cases/route-candidate-index-001/private/calibration.md` | 65 / 46 | 594 / 307 | `bfe47a4c68b5ca63b7c2ed2ae203a73535edf797abf1d959129146716fed7521` | `53fc3f9e3c0fb0004fa302c0c6bc1d516db0dc40fa055329f2ad9eeab84930e0` |

## Limits

Read writing/SKILL.md, case.json, provenance.md, and verification-vectors.md for static consistency.
Compared all four documents end to end. No source tests, trial answers, benchmarks, reference code,
implementation, or runtime verification ran. This report changes no public/private contract or
metadata. Other files and runtime claims are outside this review.

## Repair recheck — PASS

All five finding groups are closed on the following final snapshot. Compared the four documents
end to end against the original snapshot again; the historical findings above remain as receipts.

README restores public/private separation, named conditional principle applicability, skill scoring,
package-reading exemption, permission/license requirements, exact revision binding, and the
pre-execution isolation boundary. Execution status now distinguishes the existing dataset from
unexecuted evaluations and preserves unproved trial readiness and static-review limits.

Rubric restores aliasing and applicable-protocol qualifications, output-size constant-work failure,
boundary/interaction vectors, future/static evidence separation, measurements exemption, and
verbosity/template neutrality. Calibration restores the alternative enforceable ownership boundary
and limits its readonly warning to an annotation alone. Orphan words identified above are repaired.
Method evidence now concerns observed activity against the assigned method/revision and explicitly
rejects self-reported compliance; it does not reject technical type or static design declarations.

Public semantics, examples, workload sizes, full-result verifier obligations, resource accounting,
uncertainty, all-five-plus-public acceptance, inconclusive judgments, algorithm fairness, root-cause
N/A, and no-execution/Spec-only scope remain conserved. No new substantive issue found.

| File | Lines original / final | Words original / final | SHA-256 final |
|---|---:|---:|---|
| `README.md` | 83 / 54 | 549 / 331 | `2f4ab4808f2d3f67c4f419a4c157b4dbaef83a754c41718d8e397ff8a240d9f2` |
| `cases/route-candidate-index-001/public/request.md` | 118 / 114 | 877 / 777 | `5d1bc39a13a594d1436bf15c275e63451a8eaa2ecd337cec84d7a8905286fa0b` |
| `cases/route-candidate-index-001/private/rubric.md` | 73 / 64 | 631 / 414 | `5394e1fd59704946142a3616e777330780e69dfe4c1d962b58a0476334571917` |
| `cases/route-candidate-index-001/private/calibration.md` | 65 / 46 | 594 / 317 | `20ee1937f0a6a778079f2b2986242e0945049efffc43e88524b85ca245665404` |

Scope: static semantic/readability recheck only; no trials, case solving, benchmarks, tests,
reference execution, implementation, or runtime proof. Only this report was appended.
