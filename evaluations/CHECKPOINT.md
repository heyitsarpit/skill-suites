# Evaluation checkpoint — paused 2026-10-15

The user stopped this approach and requested a progress checkpoint and commit.
Do not resume audits, experiments, agent work, or registry publication without a new request.
Use file and terminal tools only. Never use desktop, screen, or browser controls for this work.

## Completed

- Audited 124 coding-focused cases with delegated Luna/xhigh authors, reviewers, and trial agents.
- Closed all candidate trials and review follow-ups: 81 valid comparisons, 27 qualified results,
  15 diagnostics/ineligible comparisons, and one environment-blocked case (239).
- Repaired method leakage, private-only grading gates, incomplete judge inputs, and unfair anchors.
  Frozen originals and original scores were retained. Corrections use separate receipts.
- Added bounded repeatable runners, compact activity receipts, and explicit criterion counts.
  Runner v2 supports 3–9 criteria; 15 combined tests and Python compilation passed.
- Stabilized case 085's benchmark sensitivity. Both tested patches regressed performance;
  independent measurements confirmed the negative result.

These are diagnostic observations. Do not infer pooled pass-rate uplift or causal skill effects.
Some prompts prescribe their method and only test protocol compliance.

## Unfinished when stopped

1. Reconcile successor selections in coverage.yaml, sources.lock.json, and methods/index.json.
   Live central registries were not updated. Existing staged copies are not final approvals.
2. Finish independent review of the refreshed registry selection and method-use classifications.
   Proposed usage-dispositions.json and preflight guidance were not published.
3. Complete the final preservation/portability/footprint pass and final findings report.
   The latest preservation check passed before shutdown; its final repeat was interrupted.

Do not publish old provisional registry copies. They contain stale version selections.
Case 089 remains on HOLD for method discovery. Case 239 lacks the protected runtime capability.
A failing trial does not invalidate an otherwise reviewed case. Authoring approval is separate.
Some supplemental approval receipts were added; verify exact inventory and review bindings.

## Saved records

- [Per-case progress](checkpoints/2026-10-15/progress.json): 124 compact case summaries.
  Version labels summarize review progress; confirm approval receipts before selecting a version.
- [Findings draft](checkpoints/2026-10-15/findings-draft.md): unfinished synthesis.
- [Hardness disposition](checkpoints/2026-10-15/hardness-disposition.md): case classifications.
- [Screen-use audit](checkpoints/2026-10-15/screen-use-audit.md) and
  [impact note](checkpoints/2026-10-15/screen-use-impact-note.md): unauthorized UI activity.

Full local evidence remains outside this Git repository:

- ../evaluation-audits/2026-10-15-quality/: detailed receipts, progress, and staged registry copies.
- ../evaluation-runs/: frozen outputs and compact activity records; not committed.
- ../evaluation-sources/: cached pinned source repositories; not committed.

## Screen incident

Four descendants made 37 desktop-tool calls. One reviewer took three VS Code screenshots.
The other attempts returned empty state or refused file URLs. No editor writes were observed.
The affected 235 judgment was replaced by a fresh files-only reassessment.
Original evidence and the incident record remain intact. Do not reuse screen tools.

## Commit scope

Preserve evaluation packets, review history, runner code, and this checkpoint as work in progress.
Do not treat every saved draft or historical version as approved or selected.
Leave preexisting skill-suite edits uncommitted. Do not commit raw runs or screenshots.
No installed skill instructions were changed by this evaluation effort.

## Saved commits and checks

- 663debd: bounded runner, tests, runner documentation, and ignored local runs.
- 0b57c56: case variants, review history, authoring guidance, and source-planning records.
- The final checkpoint commit contains this document and compact progress records.

Runner v2 SHA-256: `70ec5487dba58c6644a5e08c01091b41a844b2c05404f13837202e07b2787611`.
The 15 runner tests and Python compilation passed before shutdown; no new experiments ran.
Dataset whitespace checks reported 199 trailing-space and two blank-EOF notices.
Those packet bytes were preserved because changing them would invalidate recorded hashes.
The registry selection and portability review remain unfinished.
