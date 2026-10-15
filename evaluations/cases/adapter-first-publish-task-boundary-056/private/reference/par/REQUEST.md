# Separate the adapter's first publish from later releases

Use `to-task` to finish the active AdapterRelease Epic from the agreed Plan. Read the Plan,
current Tasks, the pinned Hono maintenance guide, and TOOLING.md. Return the complete changed
Task file, next Task, in-scope parallel frontier, and each blocker reason.

Only write `workflow/tasks/AdapterRelease/P1.task`. The synthetic `@hono/edge` package is already
merged at version `0.1.0`; it has never been published and has no npm Trusted Publisher configured.
Reuse T1 for the one-time first publication. Follow the maintenance guide: build from the root,
then publish manually from `adapters/edge` with maintainer npm 2FA, then configure the Trusted
Publisher for `honojs/hono` and `release.yml`. Make T1 the first complete path.

Keep the later patch release in a separate T2. It must wait for T1 because the package and Trusted
Publisher must exist. Use the documented adapter-wide build and test commands, then the recurring
`release:adapter` command. Record the adapter tag, staged npm publication, and maintainer approval.
Adapter versions and tags are independent of Hono core. Do not make T2 depend on the unrelated
core release T99. Preserve done T0, T99, the active Epic, and Plan. Pair each future behavior with
its command, expected result, and evidence path. Do not run product commands, publish, change
package files, or edit Plans, Specs, or any other Task.

Workflow CLI commands may format, validate, and inspect these artifacts. Report actual artifact
observations separately from future product checks; no product checkout is present in this fixture.
