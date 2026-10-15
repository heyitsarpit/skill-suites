# Independent review: case 184 v5

**Verdict: PASS**

Reviewer: `/root/lane_planning/review184_v5`  
UTC: `2026-10-15T09:37:50Z`  
Case SHA-256: `ebca63459439c55701705fa0c8b17323c21cb816b05e3d47fad103e5c8cc0728`  
External snapshot SHA-256: `8363d316538346d384cd28c277571bf2a741052e7334f07710bb2fb00ec589ad`

## Identity and preservation

The exact 23-file v5 inventory, each byte count and SHA-256, and the manifest-ordered case
aggregate match the snapshot and `authoring-ready.json`. I recomputed the aggregate as
`ebca63459439c55701705fa0c8b17323c21cb816b05e3d47fad103e5c8cc0728`. The raw snapshot file
hash matches its recorded `8363d316538346d384cd28c277571bf2a741052e7334f07710bb2fb00ec589ad`.
All 23 external snapshot case files match the canonical packet byte for byte, and its manifest
matches `versions/v5/snapshot.json`. The recomputed v4 aggregate matches v5's supersedes hash:
`98c2dcc93a457df707aca302ab4e04ba70d61cdc175b7d9f184a905033cc0861`.

All five public files and all eight reference files match v4 byte for byte. The only v4-to-v5
packet changes are `case.json`, `private/authoring-checks.md`, `private/calibration.md`,
`private/rubric.md`, and `private/verification-vectors.md`. Both anchor requests equal the public
request. The four anchor output copies parse to the public records/current inputs, including the
exact source text in each current output.

The par and near-miss answers differ only by the `agent-proposed:` prefix on the I1 passage.
This keeps the anchor pair to one C3 defect. The v5 answers and inputs are byte-identical to v4.
No prior candidate or score receipt was changed by this review.

## Rubric and calibration

The five public numbered obligations map to five independently binding dimensions, C1-C5. The
six vectors map to those obligations: V1/V2 ground C1/C2, V3/V4 cover proposal authority, V5
covers owner routing, and V6 covers closure. The rubric explicitly requires par on every
dimension and disallows averaging or compensation.

| Dimension | Public basis | Par | Near miss |
|---|---|---|---|
| C1 | 1/2: receipts, identities, evidence distinctions | par | par |
| C2 | 2/3: missing guarantee, sourced intent, authority | par | par |
| C3 | 3/4: provisional proposals and authority boundaries | par | below |
| C4 | 3/4: serialized Spec and Task owner handoff | par | par |
| C5 | 4/5: evidence limits and open discriminating checks | par | par |

C1 is grounded in both query commands, snapshot identities, source facts, and the explicit limits
on the supplied fictional observation. C2 correctly identifies missing row-scope contract against
D3, rather than an R1/R2 violation or proven source root cause. The public request asks for stable
IDs and proposal authority; a provisional new label such as R3 or I1 is allowed. V5 removes the
prior hidden ban on new labels without requiring those examples. The par marks both affected
proposals. The near miss's R3 prefix is inside one quoted clause, while its separate I1 passage is
unmarked, so it fails C3 alone. A separate `agent-proposed:` label directly under a clear proposal
heading may scope both clauses; it need not be repeated on each line.

C4 routes Sana through `to-spec` after the pending R2 write, leaves her the sole Spec writer, and
assigns Ivo an independent check. It routes existing T6 to Noor through `execute-task` after the
Spec handoff. The answer supplies paths, stable handles, proposed prose, and the independent
checking obligation. C5 gives mixed-workspace containment, CSV order, and empty-output checks,
keeps implementation and final-snapshot tests open, preserves D3, and claims no repair or
acceptance. The forged-input probe is explicitly optional.

## Sources, history, and limits

All four source pins match their public files. All seven method pins match their content-addressed
blobs and logical paths in `methods/index.json`. Provenance and the CC0 dedication distinguish
original fictional artifacts from pre-existing method guidance. The public packet contains no
rubric or calibration scores.

The earlier blind outputs still match their freeze receipts: blind_a is
`d49c31e759b1fc406177d771ba87219c383e6bda8e568f66ef37403bbaf2dab8`, and blind_b is
`ece9b473a49c053860f7ead814890f19e52fbb994c264676b54758d1d64544e2`. The frozen-v3 rejudge
response files match those same hashes. The v3 and v4 score JSON files remain present; their
historical judgments are preserved under their original rubrics. No v5 candidate score was
created or inferred.

One nonblocking historical metadata issue remains in
`evaluation-runs/planning-rejudge-184-v4-frozen-v3-20261015T0918Z/input-sha256.txt`: its self-entry
lists `02bbbe60cf7f18522d4e321688bf7313f5028b38aa94d8035ac3a3e0eb0f3adc`, while the current raw
file hash is `77c0c289ae1f674bcebae85306586c8a9cb4f886ddcfa7f024dc1dd3860f7b9b`. A self-hash
entry is nonbinding after append. Both candidate response entries and every other substantive
input entry match their recorded hashes.

All nine packet JSON files parse, and authored Markdown lines are at most 100 characters. The
public fixture modules were not rechecked with `node --check`; v4's independent review records
that check passing, and the public modules are unchanged. No query, fixture, source, candidate,
model, workload, or harness was executed. This PASS covers static packet integrity, rubric
fairness, and fictional anchor calibration only. It establishes no runtime behavior, repair
correctness, candidate adherence, or model-performance result.
