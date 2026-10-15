# Public entailment vectors

V1 invalid opened revision -1: zero effects; InvalidEvent. Public validation and failure obligation.
V2 valid opened d/0: T,A vs A,T. Public ordering and shared-fact obligation.
V3 T1 throw, T2 registered: stop skips audit; continue calls audit, never T2; phase cause retained.
V4 A1 throw reversed order: stop skips typed; continue invokes typed; dual causes ordered by policy.
V5 source object id changes after validation: observer still sees original id. Public immutability.
V6 wildcard kind opened with raw union: no automatic payload.revision narrowing. Public type caveat.
V7 typed callback adds audit registration: typed-first later audit sees it; audit-first completed
   snapshot does not. Public phase-local rule. Raw emit keeps old exception and ordering behavior.
V8 register raw opened R, validated opened T and audit A. offValidated(opened, T), then
   notify({kind: 'opened', payload: {documentId: 'd', revision: 0}}, typedFirst).
   Expected callback trace A; reached phases typed-success then audit-success.
   Raw emit(opened, {documentId: 'd', revision: 0}) adds R to trace. Raw R remains registered.
   Public distinct namespace obligation.

These are proposed checks via notify/on/off/emit public surfaces, not executed fixture tests.
