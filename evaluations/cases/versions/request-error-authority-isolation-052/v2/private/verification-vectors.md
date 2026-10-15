# Public obligation vectors

V1 Current `request.test.ts`: setup failure occurs before any request and cannot establish `/domain`.
V2 `service.ts` C2: domain error reaches the configured owner and is observable as a response/trace.
V3 `service.ts` C1 + pinned `compose.ts`, `context.ts`, `hono-base.ts`: repeated-next error follows
route finalization; the owner response remains observable.
V4 `legacy.test.ts`: existing successful-response expectation conflicts with C1; preserve it pending
reproduction and owner decision.
V5 Public request: no installation or execution; actual evidence is static only.
