# Synthetic exported Git-like records; not this repository's Git
01 | f3c0249 | 2026-06-18 | Len | Style: rename event to topic.
02 | Diff f3c0249: emit(event, value) becomes emit(topic, value); lookups renamed likewise.
03 | Diff f3c0249: both spread copies and callback ordering unchanged from b8a0249.
04 | b8a0249 | 2026-02-12 | Ada | Keep delivery roster stable after INC-17.
05 | Message b8a0249: copy each phase so removal cannot skip the next existing subscriber.
06 | Diff b8a0249: direct iteration becomes spread-copy iteration in both callback loops.
07 | Parent a1e0249 used direct iteration; typed delivery preceded wildcard delivery already.
08 | b8a0249 adds regression R17: A removes itself; B still receives this delivery.
09 | b8a0249 adds regression R18: A adds wildcard W; W sees the same emission.
10 | Export complete for this symbol since a1e0249; earlier origin unavailable.
