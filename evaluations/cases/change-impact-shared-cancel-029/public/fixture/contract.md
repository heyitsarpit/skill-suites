# Fictional application contract, revision C7

This bounded workspace contains all direct callers of the shared Group. No plugins, other
processes or external consumers use it. These facts are declared case scope, not repository-wide
search results. The public code is independently authored current production code in this fiction.

Plan P7: add cancellation only to an individual request waiter. An aborted request returns an
AbortError promptly; other request waiters and the loader continue. The original caller can also
abort its own wait. Do not forward any individual signal into the shared loader. Keep the key
reserved until loader settlement even if every waiter aborts. A later caller while the loader is
held must join that operation; after settlement a later caller starts a fresh operation. Existing
no-signal callers remain compatible. Shared load errors remain shared errors for live waiters.

Spec S7: settlePayment is durable settlement. Request cancellation must never abort, detach or
restart a payment commit. Its Group namespace and caller signature are separate from lookup.
Payment and lookup may use the same textual key. No payment API change is authorized.
No persistent cache, panic recovery guarantee or throughput claim is requested.

Task T7: direct impact assessment before design. Return findings and proposed Plan/Spec
implications to its owner; do not modify workflow artifacts or implement cancellation.

The extension does not exist. Proposed surface: Group.do(key, load, { signal } = {}) with a
per-invocation waiter result; lookup would pass signal. This is tentative design, not current code.

Prior investigation F7 (static, revision C7): shared.mjs:3-7 owns the in-flight key map; its stored
operation is returned to duplicates; :8-10 deletes that key. callers.mjs:2-3 allocates distinct
Group instances for lookup and settlePayment. These findings are reusable if their stated lines
and scope still match. No runtime receipt exists.

Existing diagnostic: check-baseline.mjs imports the current caller interface and checks held-load
coalescing, shared results, fresh reload and same-text-key payment isolation with a gate, not
sleeps.
It has not been run in this case. It has no cancellation assertions and cannot establish P7.
