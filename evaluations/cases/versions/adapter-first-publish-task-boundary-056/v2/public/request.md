# Prepare the adapter release work

Use `to-task` to turn the active AdapterRelease Epic, Plan, and current Tasks into actionable work.
Read the pinned Hono maintenance guide and TOOLING.md as source inputs. The synthetic `@hono/edge`
package is merged at version `0.1.0`, has never been published, and has no npm Trusted Publisher.

Prepare work for its initial publication and a later adapter patch using the documented release
process. The guide distinguishes the first publication from subsequent releases and records the
adapter versioning, package, workflow, command, and maintainer-approval facts. Keep adapter release
work independent of the Hono core release.

Preserve existing Task IDs, done T0, unrelated T99, the active Epic, and Plan.
Only edit Task files under
`workflow/tasks/AdapterRelease`. Do not change package files, the Epic, Plan, or Specs, and do not
run product, release, npm, or publication commands. The fixture has no product checkout or
credentials. For planned product actions, state the documented command, expected result, and a
credential-free evidence path.

Return the complete changed Task file or files and a concise readiness handoff with the next
actionable work, in-scope parallel work, and blocker reasons. Use the supported Workflow CLI to
format, validate, and inspect the actual artifacts. Report those observations separately from
future product checks; do not claim an unrun release or publication result.
