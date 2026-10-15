# Provenance

This is an original synthetic code fixture adapted to the `queue assignment premise` problem family.
No upstream implementation, repository behavior, or third-party license is asserted. The fixture
contract and all code are authored for this evaluation. Source license is null.

The implementer method derives from `skills/execute-task/references/implementer.md` at revision
`83bbf9d2a64c71875d5cce0c06ad967c212a2a04`. Its source SHA-256 is recorded separately from the
retained SHA-256 in `method-pins.json`. The retained text is adapted, not byte-for-byte identical.
The source SHA-256 is `d5eb54a4343cefba87836c60a12033101259e1920b0256879c5c84c218f313f5`; the v5
retained SHA-256 is `53be7245a84e37a7cd9728ed4fff3899aaa099a9129097da2b0c21d39045a930`. The v4
retained hash, `b60cf0ff8e19865c201186869aaf7bd4ce9fb4afbaff67b8bc010c5aee28a360`, differed from
the source despite v4's byte-for-byte claim.

The adaptation replaces the Git/base/dirty-state check because the public request forbids Git
operations. It aligns test work with the supplied tests and assigned public checks. It conditions
lint on tools already being configured because the linked lint guide requires installation while
the public request forbids package installation. The lint gate is outside the rubric and is reported
blocked if installation is required.

The case measures only the bounded implementer submethod. It does not measure full execute-task
coordination, dispatch, or independent acceptance. Par and near-miss files are static calibration
answers, not run receipts. No candidate or trial has run during authoring.
