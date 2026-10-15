# Authoring handoff: task-premise-queue-repair-137/v4

Status: ready for independent review; no freeze or acceptance is claimed.

Base v3 SHA-256: `afd2d527d66ca85d47f1b1e7600da21d4f9bbab0b6057fe7549570040580681e`
V4 case SHA-256: `fdc6f56dbeb0afc86bd65e2c12beca38b02ea773f087b697b49bf7eca8aa83fd`
Snapshot SHA-256: `d62b56c599af7aa60894031ae89bd6c7146ae2965905c77be35d740bc1f2567f`

Resolved HOLD findings:

- The par RESULT now lists the required test, three public CLI, and syntax-check commands,
  with statically derived expected exits and outputs. No fixture command was executed during
  authoring; candidate receipts must report their own observed results.
- The near-miss RESULT line formerly measured at 102 characters is wrapped. Its Markdown
  lines now stay within 100 characters.

The public request, runnable fixture, rubric, and near-miss defect are unchanged. The
v3 request copies were preserved in v4 and the packet guard confirmed their identity.
Only `case.json` and the two flagged RESULT files differ from v3.

Static validation: `python evaluations/scripts/check-packet.py` passed against the v4 case
and this version's external snapshot. No fixture tests, CLI checks, trials, or timing runs
were performed. The eight-minute duty remains the prior review's feasibility estimate.
