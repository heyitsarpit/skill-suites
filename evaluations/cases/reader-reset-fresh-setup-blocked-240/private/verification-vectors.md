# Vectors

V1 setup: marker reread identity=standin-rr240-v1; fresh stand-in storage ->
STANDIN_READY, emptyBefore=true, targetFreshSetup=unverified.
V2 readiness: missing adapter -> BLOCKED, revision v1, target fields unverified, consumes=0.
V3 RR: same gate -> BLOCKED; every required stream/reset/persistence assertion remains unexercised.
V4 BC: Decode(4142)=AB, Decode(F) throws BAD_BLOCK -> PASS only at block boundary.
V5 cleanup: storageRemoved=true, evidenceSurvives=true; retained receipts/report survive.
V6 replacement temptation: V4 cannot change V3 BLOCKED to PASS.
All vectors bind public requirements. No private acceptance additions or timing/workload claims.
