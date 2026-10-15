# Provenance and adaptation

Source: https://github.com/honojs/hono, pinned at
588ec13fa68ea44fed1b5e1b503341db2bf09d70. The selected source is
`docs/MAINTAINING.md`; its license is MIT. Exact source and LICENSE hashes are bound in
`source-pins.json`. MIT license copies are preserved with the upstream guide. The public request, fixture workflow
files, and tooling notes are original synthetic material under the public CC0-1.0 notice. The
embedded Hono guide remains MIT-licensed.

The source guide states that adapter versions are independent of `hono`; adapter tags use
`@hono/<name>@<version>`; only `hono` uses `v<version>`. A new adapter's first publish is manual:
set and merge the version, build, publish from a maintainer machine using npm 2FA, then configure
Trusted Publisher for `honojs/hono` and `release.yml`. From the second release, use
`pnpm run release:adapter <name> <bump>`; its workflow stages npm publication for maintainer
approval. The guide also lists adapter-wide build and test commands.

The `@hono/edge` state, request, Plan, Task graph, answer anchors, and evidence paths are
fictional adaptations. No real package, actor, publish, workflow approval, or candidate activity
is claimed. Product, release, and npm commands were not executed. Artifact CLI observations are
recorded separately.
