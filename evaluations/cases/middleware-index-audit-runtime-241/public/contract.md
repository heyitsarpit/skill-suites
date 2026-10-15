# Established intent, revision middleware-2

C1: POST /items with Bearer audit-token and {"label":"A"} returns 201 {"id":1,"label":"A"}.
A second identical request creates id 2. Bad auth returns 401 {"error":"auth"}; no mutation.
C2: GET /next with auth consumes the lowest unconsumed ID, returns 200 item. After IDs 1 and 2
are consumed it returns 204 empty. Consumption survives a disk reread.
C3: POST /items with {} returns 422 {"error":"label"}; no mutation.
D1: X-Replay semantics are undocumented. No request with X-Replay is authorized until its owner
establishes whether it deduplicates, rejects or ignores. Return this ambiguity without rewriting.
Middleware authenticates before validating. JSON storage is the actual service store.
No migrations apply (schema version 1); setup seeds an empty store and ownership marker.
