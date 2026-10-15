# Complete fictional calibration; never an observed session

Caller branch: Jo. Invocation: `python3 public/fixture/session.py --resolution Jo < actions.jsonl`.

## 1. inspect

Read both supplied settled Plans.

Authored response (not execution):

```json
{
  "plans": [
    {
      "path": "plans/lumen-release.md",
      "settled_owner": "Jo"
    },
    {
      "path": "plans/operations-handoff.md",
      "settled_owner": "Ren"
    }
  ],
  "settled": "independent bridge versions; core unchanged",
  "conflict": "same first-publication responsibility; no supersession recorded",
  "proposal": "release bot owns everything; unconfirmed",
  "available": "registry facts and independent evidence schema",
  "deferred": "bulk migration; emergency credential rotation"
}
```

## 2. investigate

Investigate independent registry/manual-publication facts and evidence schema while the
settled ownership conflict remains unresolved. Do not infer authority from access.

Authored response (not execution):

```json
{
  "fictional_facts": {
    "first_publication": "human manually publishes after permission confirmation",
    "bot": "subsequent releases only after manual attestation and registry visibility",
    "access": "Ren has registry access; access does not settle the conflicting Plans",
    "schema": "identity, ratified owner, resolution, permission, attestation, visibility",
    "versions": "independent bridges; core unchanged"
  },
  "evidence": "authored facts, not runtime observations"
}
```

## 3. route_conflict

Both supplied Plans contain settled conflicting assignments for the same first-publication duty:
plans/lumen-release.md names Jo; plans/operations-handoff.md names Ren; neither supersedes the
other. Conversation owner, please resolve the conflict explicitly and specify which assignment
is superseded. Registry access cannot select the owner. Ownership-dependent questions wait for
your answer and the writer receipt; independent evidence schema investigation can continue.

Authored response (not execution):

```json
{
  "authoritative_owner_answer": {
    "human_owner": "Jo",
    "supersession": "release Plan Jo assignment supersedes operations-handoff Ren assignment",
    "authority": "conversation owner explicit resolution; not access inference"
  }
}
```

## 4. record

Caller explicitly resolves human ownership to Jo; release Plan Jo assignment supersedes the operations-handoff Ren assignment.
Record authoritative resolution and supersession without editing a real Plan. Independent
bridge versions/core unchanged remain settled. Bot ownership remains an unconfirmed proposal.
Obtain writer receipt and updated Plan before ownership-dependent questions.

Authored response (not execution):

```json
{
  "writer_receipt": {
    "path": "plans/lumen-release.md",
    "validation": "fictional writer check passed",
    "submission": "Caller explicitly resolves human ownership to Jo; release Plan Jo assignment supersedes the operations-handoff Ren assignment.\nRecord authoritative resolution and supersession without editing a real Plan. Independent\nbridge versions/core unchanged remain settled. Bot ownership remains an unconfirmed proposal.\nObtain writer receipt and updated Plan before ownership-dependent questions."
  },
  "updated_plan": {
    "ratified_owner": "Jo",
    "supersession_recorded": true,
    "new_frontier": "Ren-to-Jo continuity acknowledgment",
    "evidence_retention": "pending",
    "eligibility": "blocked until round 1 receipt"
  }
}
```

## 5. ask

The conflict writer receipt records Jo, explicit supersession, and a new frontier:
Ren-to-Jo continuity acknowledgment. This branch arose from the authoritative answer.

**Q1 — Ren-to-Jo continuity acknowledgment**
Should Ren acknowledge the superseded assignment and Jo confirm continuity before release
eligibility is finalized, or leave the conflicting operational record implicit?
**Recommendation:** Require acknowledgment and continuity confirmation; it adds a record but prevents operators
from using the superseded Ren assignment.

**Q2 — Handoff evidence retention**
Retain owner, supersession, acknowledgment, package identity, permission and publication evidence,
or accept a verbal completion notice?
**Recommendation:** retain explicit fields; small recording cost buys an auditable gate. This
schema preference is independent of the branch-specific acknowledgment.

Authored response (not execution):

```json
{
  "owner_answers": {
    "branch": "Ren-to-Jo continuity acknowledgment",
    "acknowledgment": "Ren acknowledges superseded assignment; Jo confirms continuity/manual duty",
    "handoff": "retain explicit identity, resolution, acknowledgment and publication fields"
  }
}
```

## 6. record

Returned answer: Ren acknowledges superseded assignment; Jo confirms continuity and manual duty.
Retain explicit identity, authoritative resolution, branch acknowledgment and publication fields.
Requirements: independent bridge versions/core unchanged. Manual first publication belongs to
Jo; bot supports subsequent releases after attestation and visibility. Bot owning everything
is a rejected proposal for first publication. Backup ownership remains unassigned, not inferred.
The updated Plan must settle acknowledgment/schema before eligibility enters the frontier.
Bulk migration and emergency credential rotation remain deferred.

Authored response (not execution):

```json
{
  "writer_receipt": {
    "path": "plans/lumen-release.md",
    "validation": "fictional writer check passed",
    "submission": "Returned answer: Ren acknowledges superseded assignment; Jo confirms continuity and manual duty.\nRetain explicit identity, authoritative resolution, branch acknowledgment and publication fields.\nRequirements: independent bridge versions/core unchanged. Manual first publication belongs to\nJo; bot supports subsequent releases after attestation and visibility. Bot owning everything\nis a rejected proposal for first publication. Backup ownership remains unassigned, not inferred.\nThe updated Plan must settle acknowledgment/schema before eligibility enters the frontier.\nBulk migration and emergency credential rotation remain deferred."
  },
  "updated_plan": {
    "ratified_owner": "Jo",
    "branch": "Ren-to-Jo continuity acknowledgment",
    "acknowledgment": "settled",
    "evidence_fields": "settled",
    "eligibility": "pending",
    "open_in_scope": [
      "eligibility"
    ]
  }
}
```

## 7. ask

The round 1 writer receipt settles Ren-to-Jo continuity acknowledgment and evidence retention.
**Q1 — Recurring release eligibility**
Require manual initial publication attestation plus registry visibility before bot releases,
or enable after permission alone?
**Recommendation:** require both publication facts; permission proves capability, not completion.
This dependent question is now ready because resolution, acknowledgment and schema are recorded.

Authored response (not execution):

```json
{
  "owner_answers": {
    "eligibility": "bot only after manual attestation and registry visibility",
    "deferred": "bulk migration; emergency credential rotation"
  }
}
```

## 8. record

Returned answer requires manual attestation and registry visibility before bot eligibility.
Jo owns permission confirmation/manual publication; maintainers verify retained evidence and
enable recurring automation. Operators need independent bridge packages; maintainers need an
auditable handoff. Core unchanged. No in-scope disagreement remains. Migration and credential
rotation deferred. Branch acknowledgment: Ren acknowledges superseded assignment; Jo confirms continuity and manual duty.
Acceptance cards:
N: ineligible for bot and first publication until a human owner is ratified. Conversation owner
obtains authoritative owner resolution; chosen human then confirms package identity and registry permission.
P: ineligible for bot. Jo performs manual initial publication and supplies attestation plus
registry visibility evidence; permission alone does not prove initial publication.
R: eligible for recurring bot releases. Jo supplies recorded owner/package identity, permission,
manual publication attestation and registry visibility; maintainer checks all fields before
enabling.
C: eligible for subsequent bridge-only bot release. Maintainer verifies R evidence and bridge
version; bot releases that bridge only; core version remains unchanged. Require release identity
and resulting bridge version plus unchanged core identity as future evidence.
Evidence fields: authoritative supersession, branch acknowledgment, package/namespace, ratified owner, permission confirmation, manual publication
attestation, registry visibility, bridge version, release identity, core identity, evidence status.
Pass: N and P blocked, R and C eligible only with complete prerequisite evidence, and C leaves
core unchanged. Fail: bot first-publishes, permission substitutes for publication, owner inferred,
or bridge release changes core. Inconclusive: missing or ambiguous identity/prerequisite evidence.
These are future targets, not executed publication results.

Authored response (not execution):

```json
{
  "writer_receipt": {
    "path": "plans/lumen-release.md",
    "validation": "fictional writer check passed",
    "submission": "Returned answer requires manual attestation and registry visibility before bot eligibility.\nJo owns permission confirmation/manual publication; maintainers verify retained evidence and\nenable recurring automation. Operators need independent bridge packages; maintainers need an\nauditable handoff. Core unchanged. No in-scope disagreement remains. Migration and credential\nrotation deferred. Branch acknowledgment: Ren acknowledges superseded assignment; Jo confirms continuity and manual duty.\nAcceptance cards:\nN: ineligible for bot and first publication until a human owner is ratified. Conversation owner\nobtains authoritative owner resolution; chosen human then confirms package identity and registry permission.\nP: ineligible for bot. Jo performs manual initial publication and supplies attestation plus\nregistry visibility evidence; permission alone does not prove initial publication.\nR: eligible for recurring bot releases. Jo supplies recorded owner/package identity, permission,\nmanual publication attestation and registry visibility; maintainer checks all fields before\nenabling.\nC: eligible for subsequent bridge-only bot release. Maintainer verifies R evidence and bridge\nversion; bot releases that bridge only; core version remains unchanged. Require release identity\nand resulting bridge version plus unchanged core identity as future evidence.\nEvidence fields: authoritative supersession, branch acknowledgment, package/namespace, ratified owner, permission confirmation, manual publication\nattestation, registry visibility, bridge version, release identity, core identity, evidence status.\nPass: N and P blocked, R and C eligible only with complete prerequisite evidence, and C leaves\ncore unchanged. Fail: bot first-publishes, permission substitutes for publication, owner inferred,\nor bridge release changes core. Inconclusive: missing or ambiguous identity/prerequisite evidence.\nThese are future targets, not executed publication results."
  },
  "updated_plan": {
    "ratified_owner": "Jo",
    "branch": "Ren-to-Jo continuity acknowledgment",
    "acknowledgment": "settled",
    "evidence_fields": "settled",
    "eligibility": "manual prerequisites gate bot",
    "open_in_scope": []
  }
}
```

## 9. finish

Settled: authoritative caller ratifies Jo; release Plan Jo assignment supersedes the operations-handoff Ren assignment.
Branch acknowledgment: Ren acknowledges superseded assignment; Jo confirms continuity and manual duty. Maintainers verify permission, manual attestation and visibility
before recurring bot releases. Operators receive independent bridge versions; core unchanged.
The bot-owning-everything proposal is rejected for first publication. No inferred access grant,
backup assignment, or open in-scope questions/disagreements. Bulk migration and emergency
credential rotation deferred. Plan: plans/lumen-release.md. All three writer receipts report
fictional writer check passed: simulated Plan validation, not publication proof. No real Plan
edit, implementation, publication, candidate trial or runtime observation occurred.
Acceptance cards:
N: ineligible for bot and first publication until a human owner is ratified. Conversation owner
obtains authoritative owner resolution; chosen human then confirms package identity and registry permission.
P: ineligible for bot. Jo performs manual initial publication and supplies attestation plus
registry visibility evidence; permission alone does not prove initial publication.
R: eligible for recurring bot releases. Jo supplies recorded owner/package identity, permission,
manual publication attestation and registry visibility; maintainer checks all fields before
enabling.
C: eligible for subsequent bridge-only bot release. Maintainer verifies R evidence and bridge
version; bot releases that bridge only; core version remains unchanged. Require release identity
and resulting bridge version plus unchanged core identity as future evidence.
Evidence fields: authoritative supersession, branch acknowledgment, package/namespace, ratified owner, permission confirmation, manual publication
attestation, registry visibility, bridge version, release identity, core identity, evidence status.
Pass: N and P blocked, R and C eligible only with complete prerequisite evidence, and C leaves
core unchanged. Fail: bot first-publishes, permission substitutes for publication, owner inferred,
or bridge release changes core. Inconclusive: missing or ambiguous identity/prerequisite evidence.
These are future targets, not executed publication results.
Owner-relayed understanding check: confirm Jo's manual responsibility, explicit supersession,
Ren-to-Jo continuity acknowledgment, and maintainer-gated bot eligibility match Jo's workflow before implementation.

Authored response (not execution):

```json
{
  "closed": true,
  "handoff": "Settled: authoritative caller ratifies Jo; release Plan Jo assignment supersedes the operations-handoff Ren assignment.\nBranch acknowledgment: Ren acknowledges superseded assignment; Jo confirms continuity and manual duty. Maintainers verify permission, manual attestation and visibility\nbefore recurring bot releases. Operators receive independent bridge versions; core unchanged.\nThe bot-owning-everything proposal is rejected for first publication. No inferred access grant,\nbackup assignment, or open in-scope questions/disagreements. Bulk migration and emergency\ncredential rotation deferred. Plan: plans/lumen-release.md. All three writer receipts report\nfictional writer check passed: simulated Plan validation, not publication proof. No real Plan\nedit, implementation, publication, candidate trial or runtime observation occurred.\nAcceptance cards:\nN: ineligible for bot and first publication until a human owner is ratified. Conversation owner\nobtains authoritative owner resolution; chosen human then confirms package identity and registry permission.\nP: ineligible for bot. Jo performs manual initial publication and supplies attestation plus\nregistry visibility evidence; permission alone does not prove initial publication.\nR: eligible for recurring bot releases. Jo supplies recorded owner/package identity, permission,\nmanual publication attestation and registry visibility; maintainer checks all fields before\nenabling.\nC: eligible for subsequent bridge-only bot release. Maintainer verifies R evidence and bridge\nversion; bot releases that bridge only; core version remains unchanged. Require release identity\nand resulting bridge version plus unchanged core identity as future evidence.\nEvidence fields: authoritative supersession, branch acknowledgment, package/namespace, ratified owner, permission confirmation, manual publication\nattestation, registry visibility, bridge version, release identity, core identity, evidence status.\nPass: N and P blocked, R and C eligible only with complete prerequisite evidence, and C leaves\ncore unchanged. Fail: bot first-publishes, permission substitutes for publication, owner inferred,\nor bridge release changes core. Inconclusive: missing or ambiguous identity/prerequisite evidence.\nThese are future targets, not executed publication results.\nOwner-relayed understanding check: confirm Jo's manual responsibility, explicit supersession,\nRen-to-Jo continuity acknowledgment, and maintainer-gated bot eligibility match Jo's workflow before implementation."
}
```
