# Supplied Preview workspace tooling

This is an independently authored planning fixture, not a product checkout. `workflow` v0.1.0
is available here for artifact formatting, validation and readiness queries. Run each command
with `--root repository` when outside the repository directory. These commands inspect only
workflow artifacts; they do not prove cache behavior.

The future product checkout provides Node, npm and locked dependencies. Its declared scripts are
`test:preview-clock`, `test:preview-has` and `test:preview-refresh`. Run them as
`npm run SCRIPT` after the matching implementation Task. The commands are unavailable here and
must not be installed or run during Task recording.

Future paths are bounded by the Plan and Task descriptions. Evidence belongs under
`evidence/preview/`. No product source, test file, dependency lock or evidence directory is
supplied in this fixture.
