# Diagnostic comparison runner v2

Use `scripts/runner_v2.py` for new runs that need non-five-criterion rubrics or
arm-specific windows. The existing `runner.py` remains unchanged for runs
already in progress.

Declare the rubric count and any non-default arm windows during preparation:

```sh
python3 skills/evaluations/scripts/runner_v2.py prepare RUN_ID \
  --case CASE_DIR --freeze FREEZE_JSON --shared-dir PUBLIC_CONTEXT \
  --arm blind_a=none --arm blind_b=METHOD_DIR \
  --criteria-count 4 --window-seconds blind_b=2100
```

Rubric counts are 3–9 and default to 5. Each arm defaults to 480 seconds;
`--window-seconds LABEL=SECONDS` declares an explicit per-arm exception.
`start` records the chosen seconds with the acknowledgement and calculated
deadline. Verdicts record both expected and submitted criterion counts.

For an already frozen v1 run whose manifest has no rubric count, pass the count
to `judge` explicitly. The v2 verdict records that legacy override and its
runner version; the old manifest remains byte-identical.

```sh
python3 skills/evaluations/scripts/runner_v2.py judge RUN_ID blind_a \
  --output-sha256 HASH --judge-ack-at ACK --judge-cutoff-at CUTOFF \
  --criteria-json CRITERIA_JSON --criteria-count 4 --rating pass
```

Preparation rejects method bundles containing private material or evaluation
case, review, planning, and authoring metadata. Public method examples remain
allowed.

New freezes store compact `activity.json.gz` receipts, with an SHA-256 in the
freeze record. They retain aggregate counts and trace hash, up to eight selected
call records, and exact detected out-of-scope refs. The canonical session remains
the full source; heuristic refs can miss access.
