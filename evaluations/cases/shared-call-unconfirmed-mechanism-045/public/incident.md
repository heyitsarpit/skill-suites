# Supplied fictional incident
This is stipulated evidence for a static diagnostic exercise, not an executed capture.
Task CATALOG-17 authorizes diagnosis of reported duplicate loads only. Its existing commitment:
within one SharedCalls instance and exact key, calls admitted while a load is pending share the
same result or error. A completed load is retired; subsequent calls may start fresh work.
A 120 ms dashboard bucket shows catalog(9), preview(9), catalog(9), and two load(9) starts.
One load succeeded and one failed with E_BACKEND. The dashboard says "duplicate work".
It has no Group identity, request-to-load correlation, key-admission order, or settlement
timestamps.
The three requests are in the same bucket; their actual overlap is unknown. The supplied gateway
code is deployed, but whether catalogGroup and previewGroup are the same object is unknown.
No prior trace, production error detail beyond E_BACKEND, or deployment factory is available.
One operator suggests putting a value cache in SharedCalls. Another suggests moving deletion.
Neither proposal has been approved. Preview is owned by PREVIEW-4; CATALOG-17 may inspect that
caller family and report findings but may not repair preview or redefine cross-owner sharing.
