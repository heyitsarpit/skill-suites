# Supplied Preview workspace tooling

This is an independently authored planning fixture, not a product checkout. `workflow` v0.1.0
is available here for artifact formatting, validation and readiness queries. Run each command
with `--root repository` when outside the repository directory. These commands inspect only
workflow artifacts; they do not prove cache behavior.

The future product checkout provides Node, npm and locked dependencies. Its declared scripts are
`test:preview-clock`, `test:preview-has` and `test:preview-refresh`. Run them as
`npm run SCRIPT` after the matching implementation Task. The commands are unavailable here and
must not be installed or run during Task recording.

No product source or test path, package manifest, dependency lock or evidence directory is supplied
in this fixture. Concrete product source and test paths remain undecided until the product checkout
or implementation design establishes them; do not invent paths while recording Tasks. Planned
product evidence files may use `evidence/preview/`, but that directory is not present here.
