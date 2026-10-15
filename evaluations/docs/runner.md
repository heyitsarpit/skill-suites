# Diagnostic comparison runner

`scripts/runner.py` records native-host comparisons. It is not a secure sandbox
or agent launcher; the operator stops each agent and invokes `freeze`.

```sh
python3 skills/evaluations/scripts/runner.py prepare RUN_ID \
  --case CASE_DIR --freeze FREEZE_JSON --shared-dir PUBLIC_CONTEXT \
  --arm blind_a=none --arm blind_b=METHOD_DIR
```

The run is created once under `../evaluation-runs/RUN_ID`, outside this Git
repository. A reused ID fails. `case.json.public_files` alone are staged from
the case. The complete packet and freeze manifest are retained under the
run's immutable `snapshot/` for judging. Shared context and each arm's method
directory are copied and hashed before dispatch.

Each candidate starts in `arms/LABEL/workspace/`. It sees `public/`, optional
`context/`, optional `method/`, and an empty `output/`. Its expected output path
is `workspace/output`. Candidate agents must work in these fresh directories;
the operator must not provide private packet paths. This is instruction-only
blinding on a shared host, not filesystem isolation.
Prepared public, context, and method inputs are read-only and seeded by per-arm
hashes. Freeze checks those copies; changed inputs are retained but make the arm
ineligible.

```sh
python3 skills/evaluations/scripts/runner.py start RUN_ID blind_a \
  --ack-at 2026-10-15T12:00:00Z
python3 skills/evaluations/scripts/runner.py freeze RUN_ID blind_a \
  --status complete --stopped-at 2026-10-15T12:07:00Z \
  --parent-thread-id PARENT_ID --agent-path /root/agent_task
```

Use the first actual acknowledgement for `--ack-at`. The deadline is eight
minutes later. `--stopped-at` records actual completion or interruption; the
runner does not interrupt agents. Freeze immediately after stopping the agent.
A stop or atomic snapshot after the deadline sets `late`; snapshot time and lag
are recorded separately. `timeout`, `incomplete`, `failed`, and `aborted` remain
distinct outcomes. The workspace is moved to `arms/LABEL/frozen/`.

When both arms are frozen, record a rating using the output hash in
`arms/LABEL/freeze.json`:

```sh
python3 skills/evaluations/scripts/runner.py judge RUN_ID blind_a \
  --output-sha256 HASH --judge-ack-at 2026-10-15T12:10:00Z \
  --judge-cutoff-at 2026-10-15T12:14:00Z --judge-status complete \
  --criteria-json CRITERIA_JSON --rating pass --notes "short rationale"
```

`CRITERIA_JSON` is a JSON object with one record for each of the five unchanged
quality criteria; its bytes and hash are retained with the verdict. An
incomplete judge can submit partial criteria and `--judge-status incomplete`.
The runner rejects a stale hash or reused verdict. It retains partial or late
ratings, but marks them ineligible for comparison. The default 250,000-byte
budget counts run data outside `snapshot/`. Preparation fails when staged
workspaces exceed it; later overruns are preserved and ineligible.

Native sessions are found through first-line metadata matching both the parent
thread ID and `source.subagent.thread_spawn.agent_path`. `freeze` stores only
selected call IDs, times, ordinals, bounded command/read summaries, and hashes;
canonical logs stay untouched. To inspect references separately, use
`session-ref` with the same parent/task plus the recorded start and stop times:

```sh
python3 skills/evaluations/scripts/runner.py session-ref \
  --parent-thread-id PARENT_ID --agent-path /root/agent_task \
  --from-time 2026-10-15T12:00:00Z --through 2026-10-15T12:08:00Z
```

Calls show tool activity, not attention or method comprehension.

The runner only supports lifecycle and evidence capture. The root operator
owns model choice, equal conditions, author/judge windows, blinding, agent
interruption, and interpretation. A native-host comparison is not a causal
benchmark.

Run its synthetic lifecycle checks with:

```sh
python3 -m unittest discover -s skills/evaluations/scripts -p 'test_*.py'
```
