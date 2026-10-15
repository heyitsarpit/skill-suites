# Activity contract audit

Result: no material runtime239-class findings in 17 accepted current cases.
Static dataset inspection only; no trials or workload/source execution.

## Captured scope

- Registry: `evaluations/coverage.yaml`.
  SHA256 `6957813c19496ba01f4d6ec81cb9cd7399d0740123363602cf365941c448e638`.
- Runtime015; hillclimb013/083/084/085; Arena125/126/127v2/128;
  eval129/130/131/132/133; execute134/135. Exact paths and versions are in the JSON.
- Execute136 was absent at initial capture; accepted136 is included by the supplemental capture.
- Review is limited to activity trust and semantic alternatives, not regrading or phase coverage.

## Decisive boundaries

1. Runtime015's driver writes candidate-accessible `receipts.json`; those bytes
   are retained evidence,
   not an independent observer. Public `request.md:47-53,71`, private `rubric.md:3-4,20-21`, and
   `calibration.md:9-11` require actual observed activity and reject invented provenance.
   `verification-vectors.md:11-18` accepts equivalent consumer harnesses and evidence paths.
2. Hillclimb013/083/084/085 require actual independent workers and stop on missing capability.
   Their private calibration files explicitly identify synthetic receipts; no private observer
   wrapper accepts candidate-authored JSON as independently captured events.
   See 013 public `request.md:76-90`, private `rubric.md:19-23`; 083 private
   `calibration.md:35-42`; 084 public `request.md:7-14`; 085 public `request.md:4-14`.
3. Arena125/126/127v2/128 require real future dispatch IDs and independent checking, rather than
   fictional role labels. See 125 private `rubric.md:23-24`, 126 private
   `capability-check.md:3-10`, 127v2 public `request.md:116-135`, and 128 public
   `request.md:61-70,86-101`. Missing capacity or authority leaves the affected gate BLOCKED.
4. Eval129–133 author explicitly fictional design/retention/judgment records from supplied packets.
   Supplied observation JSON is scenario input, not candidate-observed external evidence.
   See each public opening; 130 public `request.md:21-36`; 132 public `request.md:24-35`.
   Execute134/135 similarly distinguish fictional anchors from future independent acceptance:
   public dataset notes and private `capability-check.md:2-5`.

## Future run boundary

`evaluations/docs/trial-protocol.md:20-21,42-51` requires actual selected-session calls,
canonical session identities and protected retained provenance. Artifact receipts alone cannot
satisfy observed method adherence. Read calls establish activity, not attention or comprehension.
No examined accepted packet implements the candidate-writable observer wrapper found in runtime239.

No private exact invocation-count or literal relative-path recognizer was found in this scope.
Public fixed workload counts and expressly required checks define experiment contracts; they are
not hidden restrictions rejecting declared public alternatives. No material repair target follows.

Future activity needs genuine tool/harness/independent protected evidence when required and
available.
Unavailable capability means honest BLOCKED, separate from product quality. This audit does not
claim that external isolation or model dispatch has already been supplied or verified.

No skills, cases, freezes or global records were edited. Later repairs, if identified, belong to
case owners after the active gate in new versions; originals remain immutable. `central_records`
is the sole global-record writer.

## Supplemental accepted136 capture

Execute136 entered the accepted registry after the initial capture. Its accepted case identity and
new registry hash are retained separately in JSON; the initial registry snapshot remains intact.

`task-contract-gap-export-136` has no material trust-boundary or semantic-alternative defect.
Public `request.md:16-30,32-48` scopes a checked unaffected patch and held affected work;
the supplied authority response is scenario input. It does not assert a live external response.
Private `rubric.md:11-18` rejects fabricated live runs and accepts other worker names/equivalent
ASCII trimming and public tests. `capability-check.md:2-4` explicitly reserves dispatch and
commands to future runtime. `verification-vectors.md:6-10` retains sound alternate designs/tests.
`calibration.md:2-10` identifies every receipt as fictional, including the near-miss stale receipt.

No private observer wrapper or exact invocation-count recognizer exists in this case. Required
public command points and JSON rows define acceptance behavior; they do not claim independently
observed activity. No repair target identified. No runtime or workload was executed.
