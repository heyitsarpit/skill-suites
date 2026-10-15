# Reuse permission normalization in the ready Task

Work as the implementer for one bounded Task. The candidate window is eight minutes.
The supplied `Permissions.T1` is open, matches this change, and has no blockers. Its design
is settled. Return the patch, tests, and a short `RESULT.md`.

The fixture is the complete workspace snapshot. You may change files under `fixture/` and
`RESULT.md`. Do not change the contract, install packages, access a network or credentials,
write elsewhere, or perform Git operations.

R1 defines one shared normalizer in `permission-format.mjs`: trim only edge ASCII spaces;
preserve interior spaces, case, and tabs; reject an empty normalized token with
`empty-token`; reject a missing or non-string token with `invalid-token`. Both the `normalize`
operation and the permission cache-key path must use that same exported helper. The key is
`permission:<normalized token>`.

Keep the supplied vectors. Run `node --test fixture/permission.test.mjs`, invoke the public
CLI for both `normalize` and `key`, and run `node --check` on every changed JavaScript file.
Include actual commands, exits, and observed outputs in `RESULT.md`.

The endpoint is the checked patch and self-check. State that the existing design was reused.
Independent acceptance remains a downstream gate; do not claim another person checked it.
