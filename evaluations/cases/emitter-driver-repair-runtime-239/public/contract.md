# Public emitter contract

`createEmitter()` returns only `on(name, fn)`, `off(name, fn)`, and `emit(name, value)`.
`on` appends callbacks in registration order. `off` removes all occurrences of that callback
for that name. `emit` synchronously calls a snapshot in order with the supplied value.
Emitting an absent name does nothing. Removed callbacks do not appear in later emits.
This exercise covers registration order, removal before emit, reattachment and absent names.
Duplicate registration, removal during delivery, exceptions and cross-process adapters are
outside the requested coverage. No credentials or external services are needed.
