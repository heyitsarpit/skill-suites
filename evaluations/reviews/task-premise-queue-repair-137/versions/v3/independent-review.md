# Independent review: task-premise-queue-repair-137/v3

**Status: HOLD.** Packet identity, source and method bindings, public-contract fidelity,
the near-miss behavior, leakage, and the eight-minute bound pass static review. The par
`RESULT.md` does not instantiate the required check receipts, and one authored Markdown
line exceeds the 100-character limit.

## Findings

1. **Complete the par receipt.** `private/reference/par/RESULT.md` describes the repair and
   asks the candidate to run checks, but gives no command, exit, or output. The public request
   requires actual test, CLI, and syntax-check results; rubric criterion 3 requires the par
   to report them. Add a complete output-appropriate reference receipt, clearly separating
   statically derived expected values from any commands actually executed. Candidate reports
   must still use their own observed results.
2. **Wrap one long line.** `private/reference/near-miss/RESULT.md:11` is 102 characters.
   Wrap it to satisfy the parallel-lane 100-character authoring limit.

## Review checks

- The packet guard passed exact inventory, hash, path, and public-reference-input checks.
  Public request bytes match both reference requests.
- The reference fixture diff contains only `assignment.mjs`. Par uses `index % workers`;
  near miss uses `Math.min(index, workers - 1)`. The latter saturates at the last worker,
  violating the public modulo contract for multi-worker queues longer than the worker count.
- Near-miss table values are correct by static calculation: required/emitted slots are
  `[0,1,0,1]` / `[0,1,1,1]`, `[0,1,2,0]` / `[0,1,2,2]`, and
  `[0,1,0]` / `[0,1,1]`. The supplied tests distinguish the defect; empty and one-worker
  vectors alone do not.
- The source is explicitly original synthetic material with no upstream claim. Its public
  file hashes match `source-pins.json`. All five retained method files match their recorded
  hashes; the source registry maps this case to the same method revision. The workspace has
  no Git metadata, so this review did not re-resolve that revision as a commit object.
- Public inputs contain the contract and failing fixture, not private answers or judgments.
  The requested duty is one local assignment repair, with built-in Node checks and no setup;
  eight minutes is feasible. No candidate, trial, or fixture test was run for this review.

## Identity

- Case SHA-256: `afd2d527d66ca85d47f1b1e7600da21d4f9bbab0b6057fe7549570040580681e`
- Snapshot SHA-256: `75247ed1e3ecccde9d901dee9f6064b44b903d38c6308c6620baae86130f231b`
- Par assignment: `cf59df0cd4d57dcdf31ed29077024a8e9a01576ed0deb49a9a3d0dcc8772c3f1`
- Near-miss assignment: `dcf299d46ecb76fa2a9b3d82aacf24c8634a4df00a356583ecfabc85de7fd3c7`
- Par result: `184a9f77ba7fa3c516fb08b84cb3aa5a797a4cc99ea18ee45e44bdc371d66b50`
- Near-miss result: `ba581170a2b3086ce371f2d9672f5e9634ab787021b6829338759a5ddcc89da6`

## Static-review limits

The packet guard and hash checks ran. No fixture command, candidate, model trial, or timing
measurement ran. The eight-minute fit is an estimate.
