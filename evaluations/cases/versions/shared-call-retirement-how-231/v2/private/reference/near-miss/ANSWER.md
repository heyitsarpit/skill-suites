# How the service shares calls

`service.begin` asks `registry.admit` for a key. The registry's `pending` map belongs to
one service instance. If the key is absent, `admit` installs a call with one leader and
returns that call; `begin` records one start. If the key exists, `admit` appends the new
caller to its waiters and returns the same call without recording another start.

`service.complete` calls `registry.retire`, then `publication.publish`. `publish` stores
the opaque result and appends deliveries for the leader followed by the waiters. `retire`
then deletes the key. A later begin for that key creates a new call, so this registry
coalesces in-flight work but does not cache completed results. `OK` and `ERR` follow the
same publication path. The modules do not implement or establish loader timing.

These checkpoints are static predictions:

| Point | Roles and identity | Keys | Starts | Ordered deliveries |
| --- | --- | --- | --- | --- |
| 1 | A leader; B waiter; C leader; A.call = B.call | [x,y] | [x,y] | [] |
| 2 | completion of A.call | [y] | [x,y] | Ada: OK, Bo: OK |
| 3 | D leader; D.call != A.call | [y,x] | [x,y,x] | Ada: OK, Bo: OK |

In point 2, `publication.publish` records the leader before its waiters. In point 3,
completion has removed x, so D begins a fresh call. These local ledgers are not runtime
observations or proof of real concurrent execution.

Pointers: `service.begin` and `service.complete` are in `fixture/service.mjs`; keyed
admission and deletion are in `fixture/registry.mjs`; result storage and delivery order
are in `fixture/publication.mjs`.
