spec AuditDelivery
status    proposed
basis     Agreed Audit Plan; synthetic documentary snapshot
location  src/events

requirements
    R1  Deliver a saved audit record
        source  Plan O1 and D1-D2.
        must    
                Add onAudit and offAudit using EventRecord from records.ts.
                Each saved emit invokes ordinary listeners, then audit listeners exactly once.
                For fixed listener sets, each audit listener receives the same record object.
                Narrowing record.key to saved narrows payload to the saved payload type.

    R2  Preserve event families
        source  Plan O2 and C1.
        must    
                Heartbeat emit may omit payload; audit payload is undefined.
                Symbol flush events retain symbol identity and a count payload.
                Wrong saved and flush payloads are compile errors.
                Existing on/off/emit signatures remain compatible.

    R3  Integrate public consumers
        source  Plan O3 and C1.
        must    
                Existing createEvents and EventMap exports remain.
                Export EventRecord and flush from src/index.ts.
                An ordinary consumer and an audit consumer use one assembled service.

    R4  Defer mutation extension
        source  Plan O4, D3 and Q1.
        must    
                Keep registration-during-emission behavior outside the settled baseline.
                Record extension work as draft until Q1 is resolved.

open
    Q2  Implement and verify the settled baseline; no design choice is pending.
    Q1  Audit listener registration inside an ordinary listener: this emission or next?

coverage
    @R1
        open_by      [@Q2]
        enforced_by  Proposed saved behavior and type checks.

    @R2
        open_by      [@Q2]
        enforced_by  Proposed optional and symbol behavior and type checks.

    @R3
        open_by      [@Q2]
        enforced_by  Proposed assembled consumer check.

    @R4
        enforced_by  Task readiness gate while the supplied design question remains open.
        open_by      [@Q1]

tests
    T1  Saved record narrowing, wrong payload rejection, fixed-listener order and identity.
    T2  Omitted heartbeat payload, symbol identity, offAudit and key-specific off behavior.
    T3  Public imports and assembled ordinary/audit consumer traces.
