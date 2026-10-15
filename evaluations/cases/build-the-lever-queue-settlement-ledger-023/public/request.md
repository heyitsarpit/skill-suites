Build a small rerunnable queue settlement ledger from this synthetic fixture.
Use build-the-lever and design-for-verification. Scope is this fixture only: preserve all supplied
files. Add tools/ and evidence/ only; no dependencies, source repair, commits or network.

1. Inspect list.mjs and drive.mjs; explicitly decide what to reuse and why a new wrapper is needed.
2. Before the wrapper, hand-derive drop-ok's five exact rows in evidence/hand-drop.json.
   Also independently derive all three scenarios in evidence/expected.json. Each row must contain
   label, active, waiting, invocation order, and every submitted job's caller state.
3. Deliver runnable tools/ledger.mjs and tools/verify.mjs. Replay each scenario once per ledger
   generation; save evidence/report.json in deterministic scenario/checkpoint/job order.
   Include counts of fulfilled, aborted, rejected and still-pending callers at finished for each
   scenario. Do not treat removal as settlement or await abandoned promises indefinitely.
4. Verify exact hand-unit parity, full-ledger parity, active-slot retention while D waits,
   B/C non-invocation, task rejection release, and unchanged fixture/oracle bytes. A mismatch must
   exit nonzero. Run list, ledger, verify, ledger, verify in that order; give exact run commands,
   all expected outputs/exits, numerical counts, and byte-identical rerun evidence.
5. Preserve the tool beside the work. Give concrete fresh-copy materialization commands and
   adoption commands for a future authorized scenario edit, including independent oracle refresh
   before replay. State invalidation conditions, scope, and evidence limits.

Return complete artifacts and a concise method record. Do not invent actual historical runs.
If execution is unavailable, label the entire worked method record fictional and separate it
from future actual commands. Runtime execution/adoption remains future until receipts exist.
Performance and root-cause repair are N/A: this request observes supplied semantics, fixes none.
Work reduction is repeatable bounded verification, with no speed or savings claim required.
