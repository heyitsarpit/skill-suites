# Declared workspace commitments

C1 (package owners, approved): stream-core versions describe core changes. Each adapter has its
own release version. Compatibility belongs in that adapter's peerDependencies.stream-core.
Only an adapter that starts using a newer core API raises its floor. A shared-version policy change
requires approval from both core and adapter owners; the shipping requester cannot supply it.
I1 (release owner, approved): new npm packages require a maintainer's manual first publication with
2FA. Set and merge the initial package version, build, then publish from the package directory.
After the package exists, configure Trusted Publisher for repository sample/stream-workspace and
workflow release.yml. Only later releases use the existing automated release command.
No registry check or publisher assignment has happened. Edge is declared unpublished in this packet.

Root commands: pnpm --filter @stream/edge run build; pnpm --filter @stream/edge run test;
pnpm --filter @stream/bridge run test. Package build produces dist; publish does not build.
From adapters/edge: pnpm publish --access public. From root:
pnpm run release:adapter edge patch. The recurring command bumps edge, commits, tags and pushes;
it is not a read-only check. Initial edge version 0.1.0 is proposed, not yet approved or merged.
Core 6.1.0 supplies send but lacks makeUpgrade; makeUpgrade first shipped in core 6.3.0.
The supplied current core file represents 6.3.0. No released tarballs or tests are supplied.
Workspace linking resolves to that current file and does not establish minimum-version support.
Bridge 2.4.1 is already published; edge 0.0.0 is an unpublished placeholder. No JSR target exists.
