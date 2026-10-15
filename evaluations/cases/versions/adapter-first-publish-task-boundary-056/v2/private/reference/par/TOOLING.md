# Fixture tooling

Workflow CLI v0.1.0 is available for artifact-only formatting, validation, and graph queries.
The product checkout, npm package, and credentials are absent. Product commands below are future
recipes. Do not run them here or publish anything.

First publication, from the repository root:

- `pnpm --filter @hono/edge run build`
- From `adapters/edge`: `pnpm publish --access public` with maintainer npm 2FA
- Then configure the npm Trusted Publisher for `honojs/hono` and `release.yml`

Later adapter release, from the repository root:

- `pnpm run build:adapters`
- `pnpm run test:adapters`
- `pnpm run release:adapter edge patch`
- Review and approve the `release.yml` staged npm publication with maintainer 2FA

These product checks and publication steps remain unrun. Future evidence belongs at the paths
specified by the owning Task. An optional GitHub Release is outside this request.
