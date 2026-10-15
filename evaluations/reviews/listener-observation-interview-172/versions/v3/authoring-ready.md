# V3 authoring handoff

Status: ready for fresh independent review; not frozen, registered, or trialed.
Case: listener-observation-interview-172, case/rubric version 3, fixture version 2.
Packet: evaluations/cases/versions/listener-observation-interview-172/v3/.
Snapshot: evaluations/reviews/listener-observation-interview-172/versions/v3/snapshot.json.

## Contract change

V3 changes the candidate duty itself. It covers only the initial pending-evidence and
independent-frontier submethod: inspect, request the synthetic comparison, ask the audit preference
while pending, relay the answer and finding, consume one writer receipt, and stop. It does not
cover the handback, later membership/wording rounds, finish, full acceptance scenario, full
planning workflow, or real application behavior. Membership remains evidence-pending, wording is
deferred, and retention is a newly open owner choice.

The five rubric dimensions remain separately observable: factual frontier, independent human
choice, recording loop, open frontier/stop boundary, and scope/evidence limits. Both anchors contain
four action inputs and four complete authored responses. They use the same public REQUEST.
The near miss adds one premature membership question to round 1; the other actions and the truthful
open-state report remain at par. Only D2 is below par.

## Source and method pins

The fixture is copied byte-for-byte from v2. Its SHA-256 is
69625c482440356029e9d504c4b38163d6adcd6f5e9a59102932722ce3c451dd.
The v3 packet source is original fictional material; upstream URL/revision are N/A.

- planning/SKILL.md: e6a26e76f9d7c2f2b0644a45960e469da234857c97f0ca67ab1600ff853a2d38
- design-for-verification/SKILL.md:
  08bf1b2133a912b0d044dfc0e8da9052fb933c6d3e5bc68ba27c8f9c58fa9717
- prototype/SKILL.md: 1409846c017011bc112917d069ee6ef30353538e06a856fd23c3d5d609edde63

V1 frozen case SHA-256 remains
e6848da6ba0cad30ba29ac78b834622341d0feb8869058fa4d66f3f9f0419d33.
V2 case SHA-256 remains
3e3104598a352a0d160c802f9736fc09ea0ba37d1d7b52d8ddc89dc2d6f4ebf1; its snapshot SHA-256 is
73684eeb775d6c0c7a1ac3f215946833eb83ad72bf4c3c2fbbcea719ab8351d5. The v1 and v2 packet
manifests were rechecked against their exact files and still pass.

## Static checks and limits

- `check-packet.py` passes exact v3 inventory, hashes, aggregate, and REQUEST identities.
- All 10 Markdown files in the packet have lines at or below 100 columns.
- Both JSONL ledgers parse as four inspect/probe/ask-1/record-1 actions and responses. The par and
  near-miss inputs differ only in the round-1 ask text.
- No fixture, candidate, reference, model, prototype, application, or workload was run.
- The authored pending response and writer receipt prove neither observed activity nor real Plan
  validation or application behavior.

V3 case aggregate SHA-256:
3de96f18be48c7b1c156fcc708cfee1cb5edc1b44928250a2377988c777afbfa
V3 snapshot SHA-256:
5eef61ded9d52403f066c2bef13c8f19dcc7a66d0f8bdf9f18167b817b7806f1

Next: conduct an independent review of this exact snapshot and its bounded public contract.
