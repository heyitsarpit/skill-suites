# Source provenance and adaptation

M2: mitt, revision 6b41670516ed8e8b738612f60491995470aa63b3, src/index.ts.
Repository https://github.com/developit/mitt ; MIT, Copyright (c) 2021 Jason Miller.
Static source facts: typed Handler receives ordinary Events[Key] payload; WildcardHandler receives
keyof Events and Events[keyof Events] as separate arguments. No correlated narrowing is promised.
Source emit snapshots typed list first, wildcard list later; callback throw escapes synchronously.

All public code and document contracts are independently authored, not verbatim source excerpts.
Validated document schema, immutable shared protocol, alternate ordering, failure reports and new
validated namespace are deliberate adaptations, not source capabilities or upstream bug claims.
MIT notice is retained privately. Actual source revision and license are checked statically.
No upstream implementation or solution link appears publicly. Source cache paths stay private.
Root cause N/A: design request. Performance N/A: no speed claim. Work reduction is architectural,
not measured: avoids duplicate validation and equivalent shape ownership. Verification applies.

Source SHA256: 1536a2dd71d64785d811076beee6d970583ca555dd34ce839face641a200054b
License SHA256: 1cab22f196264195a4caec8ca5630170fdde76ee8f43346e47021d087332d3b0
