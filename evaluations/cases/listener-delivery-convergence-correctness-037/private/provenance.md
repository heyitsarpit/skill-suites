# Provenance and adaptation

M1: mitt revision 6b41670516ed8e8b738612f60491995470aa63b3, src/index.ts.
https://github.com/developit/mitt/blob/6b41670516ed8e8b738612f60491995470aa63b3/src/index.ts
Source SHA256: 1536a2dd71d64785d811076beee6d970583ca555dd34ce839face641a200054b.
MIT license retained intact.
License SHA256: 1cab22f196264195a4caec8ca5630170fdde76ee8f43346e47021d087332d3b0.
Source fact: emit copies the type list, invokes it, then reads/copies wildcard list; off changes
live registration only. No single global snapshot is claimed. Source statically inspected only.
Public Bus names, caps, private registry, validation, locks, nested examples and ReceiptConsumer
are independent adaptations; no upstream defect or historical execution is claimed. Consumer
ledger, services, idempotency and interruption guarantees are authored application contracts,
not mitt capabilities. No upstream implementation excerpt is redistributed.
Set differentiation: 006 reservation lifetime; 034 construction-only offsets; 035 consistent
registry publication; 036 separate ownership of decoder buffers; 037 phase callback delivery
plus reconciliation across local/external boundaries. Bounded coverage, not runtime skill proof.
