# Source provenance and adaptation

M2: mitt, revision 6b41670516ed8e8b738612f60491995470aa63b3, src/index.ts.
Repository https://github.com/developit/mitt; MIT, Copyright (c) 2021 Jason Miller.

The source establishes that typed handlers receive the ordinary `Events[Key]` payload and
wildcard handlers receive `keyof Events` and `Events[keyof Events]` as separate arguments. The
wildcard payload union is not correlated by checking the kind argument. Emit is synchronous,
snapshots typed handlers before delivery and wildcard handlers afterward, and lets callback
throws escape.

The public code and document contracts are independently authored adaptations. Schema validation,
immutable validated notifications, selectable phase order, failure reports and a separate
validated subscription namespace are not claimed as upstream capabilities or upstream bug fixes.

Source SHA256: 1536a2dd71d64785d811076beee6d970583ca555dd34ce839face641a200054b
License SHA256: 1cab22f196264195a4caec8ca5630170fdde76ee8f43346e47021d087332d3b0
