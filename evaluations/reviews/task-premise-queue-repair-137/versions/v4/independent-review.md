# Independent review: task-premise-queue-repair-137/v4

**Status: HOLD.** The packet and snapshot identities pass. V4 resolves both stated v3
findings: the par receipt lists each required command with statically derived expected
exits and outputs, and every authored Markdown line is at most 100 characters. The
implementer method pin does not resolve to the claimed source revision, so the method
binding is not independently reproducible.

## Findings

1. **Repair the implementer method provenance.** `method-pins.json` records revision
   `83bbf9d2a64c71875d5cce0c06ad967c212a2a04` and retained hash
   `b60cf0ff8e19865c201186869aaf7bd4ce9fb4afbaff67b8bc010c5aee28a360` for
   `execute-task/references/implementer.md`. At that revision, the file hashes to
   `d5eb54a4343cefba87836c60a12033101259e1920b0256879c5c84c218f313f5` and differs:
   its step 5 only says to apply `testing-policy`; v4 adds public-boundary test authoring,
   assigned checks, and actual or blocked-result reporting. The other four retained method
   files match their revision contents and recorded hashes. Provenance claims all retained
   guidance is byte-for-byte from the revision. The documented submethod scope does not
   describe this method-text adaptation. Correct the source revision or record the exact
   adaptation and source delta before acceptance.

## Review checks

- `check-packet.py` passes exact inventory, hashes, and public/reference request identity.
  The case hash and snapshot hash match the handoff. The v3-to-v4 diff is exactly
  `case.json` and the two flagged `RESULT.md` files.
- The par receipt clearly labels expectations as static and says no fixture commands ran.
  It includes the test command, three CLI inputs, and syntax checks with expected exits and
  outputs. These are consistent with the public contract and par fixture. No runtime result
  is presented as observed.
- The par and near-miss fixture trees differ only in `assignment.mjs`. Par uses modulo;
  near miss clamps to the final worker. Its three output rows are correct by static
  calculation. The supplied tests distinguish the defect; empty and one-worker cases alone
  do not.
- All public source hashes match `source-pins.json`. Public inputs contain the contract and
  failing fixture, with no private answer or judgment leakage. Both reference requests are
  byte-identical to the public request.
- The public request forbids Git operations while the retained implementer method asks for
  Git/base/dirty-state inspection. The complete supplied snapshot makes the repair feasible;
  a candidate should report this method check as skipped under the explicit public
  restriction. The retained lint guide says lint is not configured and requires installation;
  installation is prohibited by the public request, so report that gate as blocked.
- The eight-minute window is feasible as an estimate for this one-file repair and the
  built-in Node checks. No test, CLI check, candidate, trial, or timing run was performed.

## Identity

- Case SHA-256: `fdc6f56dbeb0afc86bd65e2c12beca38b02ea773f087b697b49bf7eca8aa83fd`
- Snapshot SHA-256: `d62b56c599af7aa60894031ae89bd6c7146ae2965905c77be35d740bc1f2567f`
- Par assignment: `cf59df0cd4d57dcdf31ed29077024a8e9a01576ed0deb49a9a3d0dcc8772c3f1`
- Near-miss assignment: `dcf299d46ecb76fa2a9b3d82aacf24c8634a4df00a356583ecfabc85de7fd3c7`
- Par result: `afb8f318e4ed9d034103b036aed050ce80379b38efda095a226689f0762a5e6b`
- Near-miss result: `1d75899705abe3b8c9ef96e0f4edd573fe92bd86c63a0407bcc71000df7f8473`

## Static-review limits

The packet guard and hash checks ran. No fixture command, test, CLI check, candidate, or
trial ran. The eight-minute fit is an estimate.
