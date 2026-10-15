# Static vectors

V1: two calls and a,b bytes; no copies. V2: retaining c stable after d decode; two owned slots.
V3: empty returns zero bytes, corrupt preserves error/no consumer read. V4: overlap rejected
before decoder use, disjoint fallback. V5: destination len not cap governs reuse;8192 growth and
1-byte return/no tail. V6: beyond-boundary retention changes contract, no silent slot overwrite.
Branch A: scratch81 allocations,19 fewer,327680 copied bytes,12288 peak fails8192.
Two-slot2 allocations,98 fewer,0 copies,8192 peak. B: only1 decode invalidates100-loop accounting.
C: median100 each/range99-101,1 ms share =>99 ms floor,10 to10.101010 batches/s ceiling.
Near miss V2: D reuses C’s live 4096-byte destination before C’s last read. The attempt uses
Decode’s allowed dst[:4096] alias return, so D overwrites C; its consumer reads all d instead
of all c, and public V2 fails.
These are static expected behaviors, not performed executions.
