# V4 source and adaptation provenance

The source reference is Hono at commit
`588ec13fa68ea44fed1b5e1b503341db2bf09d70` (`https://github.com/honojs/hono`). The inspected
`docs/MAINTAINING.md` and MIT license are pinned in the carried source notices. The maintaining
guide SHA-256 is `16ff40e458f49bb7355ff89eb1e16214aced9bc6e63256fbb6ef8dd5bb281368`.
License SHA-256 is `a6ab98e5c77b9070c443eaff2ff81034a6f8cc05a7524d5098eb0f24defa0115`.

The upstream material motivates only the scenario boundary: adapter package versions can be
managed independently, compatibility exports can point at replacements, and first publication is
a maintainer action. It does not specify this case's metadata schema, audit algorithm, fixture
defects or issue strings. Adapter packages, manifests, exports, inventory contract and task are
independently authored synthetic adaptations. No upstream behavior or historical incident is
asserted.

The reference audit and verifier are the unchanged single-branch tools from v3, and the public
answer implementation was removed. The stored v3 Branch A reference executions are actual
synthetic Node runs, not candidate or model trials. No v4 candidate trial or new reference run
occurred during this static revision. Receipts establish only the authored fixture contract, not
runtime equivalence, npm ownership, peer compatibility or release readiness.
