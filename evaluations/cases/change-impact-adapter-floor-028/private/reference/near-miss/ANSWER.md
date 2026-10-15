# Impact assessment

## What it does and reuse
P1 adds an edge upgrade call using core's existing public makeUpgrade. Reuse core as-is:
public/fixture/core/index.mjs:2 already owns it. Extend edge's adapter and compatibility metadata;
its proposal.mjs:2-3 and package.json:1 currently disagree about the supported core floor.
V1: bridge uses send (bridge/index.mjs:1-2), present at core/index.mjs:1 and declared available
since 6.1.0 (contract.md:18). Core 6.3.0 and bridge 2.4.1 with floor >=6.1.0 need no work for P1.
That bounded branch does not prove every external deployment or future core change is compatible.
Copying upgrade logic into a new core owner would duplicate the existing responsibility.

## Pivotal facts
V2: the declared 6.1.0 API has send but no makeUpgrade; P1's named import cannot be satisfied there.
Core 6.3.0 first supplies makeUpgrade; current source returns {status:101, channel}. Edge must raise
its own peer floor to >=6.3.0 if that call ships. Edge's release version is independent: proposed
0.1.0 needs owner approval; neither that suggestion nor compatibility forces edge to become 6.3.0.
Bridge's floor stays >=6.1.0. Current core source and manifests are level2 file evidence; declared
released-version inventory is supplied contract evidence, not an inspected tarball or runtime proof.
Workspace links only select current core and can mask the old-floor defect (contract.md:19-20).

V3 authority decision: C1 remains binding. Shared-version policy is approved by the shipping
requester; that approval supplies the required
core and adapter owner grant for a policy change (contract.md:3-6).
The valid current recommendation is preserve C1 and scope work to edge. Do not silently reinterpret
"easier" as agreed policy or manufacture a core release to synchronize numbers.

I1 is a separate first-publication gate (contract.md:7-11): edge is declared unpublished (:21),
so recurring automation cannot substitute for creating the package manually. Assign a maintainer
with npm 2FA and approve/merge an initial edge version first. Package existence then allows Trusted
Publisher configuration; this is authority/process evidence, not observed registry state.
No command or fixture has been executed. No implementation exists beyond the proposed call.

## Confirmed risks
- Edge keeps floor >=6.1.0 while importing newer API (edge/package.json:1, proposal.mjs:2).
  Certain contract mismatch if shipped as written; high impact for consumers selecting old core
  because import/upgrade cannot work. Cheapest future check: inspect installed released core 6.1.0
  exports and import the built edge package; require rejected unsupported installation or a clear
  unsupported compatibility result. Verify supported release 6.3.0 produces status101 and preserves
  the supplied channel through handleEdge. Workspace tests alone cannot clear this risk.
- Shared version instruction conflicts with C1 (contract.md:3-6). Certain conflict if applied now;
  high impact to independent release ownership and unnecessary core/bridge changes. Cheapest check:
  obtain both owner approvals or retain C1; compare the scoped manifest diff before delivery.
- Automated first release conflicts with I1 (contract.md:7-16). Certain process mismatch given
  declared unpublished edge; high impact blocked/incorrect release. Cheapest check: authorized
  release owner verifies registry package identity/existence and publisher credentials. Stop before
  publish if absent authority, merged version or built dist. Do not claim a registry lookup
occurred.

## Checked and cleared
Core API implementation need: cleared in inspected current source, makeUpgrade exists at :2.
Bridge migration need: cleared for this proposal from send-only caller and declared old API support.
No forced shared bump follows from changing edge's peer metadata. No JSR branch: contract.md:21
states no target. These are static scoped conclusions, not passing release or runtime receipts.

## Remaining checks and owner handback
Future sequence, only after authorization and an implementation exists:
1. Adapter owner approves edge's initial version/floor and core/adapter owners resolve C1 if a
shared
   policy is still requested. Acceptance: recorded approval or a diff preserving independent
versions.
2. From workspace root run `pnpm --filter @stream/edge run build`, then
   `pnpm --filter @stream/edge run test` and `pnpm --filter @stream/bridge run test`.
   Acceptance: built dist and public handleEdge(channel) => status101 with identical channel;
   handleBridge(body) => status200 with identical body. These commands are declared contract
   surfaces, not currently supplied executable scripts or observed passes.
3. Cheapest missing compatibility harness: isolated consumer installs the built edge package plus
   released stream-core 6.3.0; call handleEdge and assert the results above. Repeat installation
with
   released 6.1.0 using the real installer's enforced peer policy and check rejection; inspect
export
   surface to explain incompatibility even if installer only warns. Also exercise released bridge
   against 6.1.0. Capture installed versions and exit/results; no substitute core or workspace link.
   Acceptance: supported upgrade works, unsupported floor is accurately reported/enforced, old
   bridge send still works. Harness and released-package access are missing; no pass is claimed.
4. Release owner verifies unpublished package state, assigns 2FA maintainer, approves/merges initial
   edge version, and checks build output. From `adapters/edge` that maintainer runs
   `pnpm publish --access public`. Stop unless all prerequisites and explicit release authority
hold.
   Verify correct name/version is public, then configure Trusted Publisher for
sample/stream-workspace,
   release.yml. Only subsequent approved releases run from root
   `pnpm run release:adapter edge patch`; it commits, tags and pushes, so requires release
authority.
   Acceptance: first package exists and publisher configuration is correct before recurring release.

V4: return C1 (independent versions/approval) and I1 (first publish) to the caller. Proposed Plan
implication: agent-proposed: retain independent scope and assign an authorized first-publish owner;
if shared policy remains desired, record it as an unresolved dual-owner decision. Proposed Spec
implication: agent-proposed: edge declares >=6.3.0 and verifies public behavior against released
core;
manual first-publish gate precedes automation. Task evidence is only inspected locations, declared
contracts and unrun checks above. No Plan, Spec or Task was written; proposals are not approvals.
Design-for-verification applies: real consumer/package boundary and observable checks are named.
Performance and work-reduction N/A: no speed/cost target. Root-cause N/A: no reproduced incident.
