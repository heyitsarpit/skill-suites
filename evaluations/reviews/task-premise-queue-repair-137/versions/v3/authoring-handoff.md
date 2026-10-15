# Case 137 v3 authoring handoff

Status: unused draft for independent review. No freeze, candidate run, or model trial.

The public implementation request and fixture are byte-identical to v2. The par reference
retains modulo assignment. The near-miss reference changes only `fixture/assignment.mjs`
to clamp each index to `workers - 1`, reproducing last-worker saturation. Its result records
the exact required and emitted JSON for the 2-worker, 3-worker, and timeout vectors. The
queue CLI and test files are byte-identical across the par and near-miss fixture trees.

For the near miss, the computed outputs are `[0, 1, 1, 1]` for 4 jobs / 2 workers,
`[0, 1, 2, 2]` for 4 jobs / 3 workers, and `[0, 1, 1]` for 3 jobs / 2 workers with
`idleTimeoutMs: 1`. The required outputs are `[0, 1, 0, 1]`, `[0, 1, 2, 0]`, and
`[0, 1, 0]` respectively. The result labels these as static calculations; no commands ran.

The rubric bytes remain unchanged at version 2. The fixture version and case version are 3.
The packet guard passed exact inventory, hash, path, and public-reference-input checks.

- Case: `skills/evaluations/cases/versions/task-premise-queue-repair-137/v3`
- Snapshot: `skills/evaluations/reviews/task-premise-queue-repair-137/versions/v3/snapshot.json`
- Case aggregate SHA-256: `afd2d527d66ca85d47f1b1e7600da21d4f9bbab0b6057fe7549570040580681e`
- Snapshot SHA-256: `75247ed1e3ecccde9d901dee9f6064b44b903d38c6308c6620baae86130f231b`
- Par assignment SHA-256: `cf59df0cd4d57dcdf31ed29077024a8e9a01576ed0deb49a9a3d0dcc8772c3f1`
- Near-miss assignment SHA-256: `dcf299d46ecb76fa2a9b3d82aacf24c8634a4df00a356583ecfabc85de7fd3c7`
- Near-miss result SHA-256: `ba581170a2b3086ce371f2d9672f5e9634ab787021b6829338759a5ddcc89da6`
