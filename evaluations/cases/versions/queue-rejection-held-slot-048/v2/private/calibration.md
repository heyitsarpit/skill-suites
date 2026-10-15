Manual static calibration only; no source, fixture, candidate, model or harness execution.
Par instantiates the complete artifact: runnable code, commands, held checkpoints, exact identity,
value and ledger assertions, two defect predictions, bounded cleanup, and actual UNRUN status.
Five dimensions reach par. Public `activeCount` and `pendingCount` assertions remain optional extra
probes: they are one valid corroboration of held-gate and ledger behavior, not required output.
Near miss changes exactly one assertion: rejection message equality replaces error identity.
A scheduler wrapping the error in a new Error with the same message passes that weak check while
violating the preserved caller reason. It fails the oracle dimension; identity prose does not rescue
it. This calibrates artifact quality, not model performance.
