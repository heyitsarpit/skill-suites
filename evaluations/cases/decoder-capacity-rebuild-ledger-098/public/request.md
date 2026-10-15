# Reduce rebuild work without changing decoded output

Prepare a work-reduction decision memo for the fictional block-index builder below.
Do not implement, execute, benchmark, or change its API or data format.
All IDs, bytes, transitions, counters, and budgets are synthetic design inputs.
They are not Snappy encodings, execution traces, measurements, or performance claims.

This original request and its fictional inputs are CC0-1.0.
That grant does not cover third-party source or workflow method text.

## Supplied decoder contract

The builder calls the block API Decode(dst, src), which returns decoded bytes or an error.
When the decoded length fits in len(dst), the returned bytes may use dst's backing storage.
Capacity alone does not make storage available: len(dst) must expose the required bytes.
Passing nil dst allows a new output allocation. Source and destination must not overlap.
The block API does not decode framed streams.

Each source version names one exact immutable input byte sequence.
The pinned decoder revision is the same for all three generations.
A Decode call must produce the exact oracle for that input version.
Reuse a prior decoded output only when its exact input version, decoder revision,
and full dependency provenance are proven unchanged.
Equal output lengths do not establish equal input bytes or equal decoded results.
A returned view into reusable storage is borrowed until the next write to that storage.
A published snapshot must stay unchanged while any reader holds it.
On any decode error, discard the tentative segment and keep the last complete snapshot.

## Synthetic records and expected outputs

Each encoded input occupies a distinct two-byte backing allocation.
The encoding bytes are opaque and are not supplied.
The table gives the exact output oracle and decoded length for each named input.
Every destination is disjoint from every encoded input.
One worker owns an eight-byte scratch buffer with cap=8 and len=0.

| Input version | Decoded bytes | Length |
|---|---:|---:|
| A1 | AAAA | 4 |
| B1 | BBBB | 4 |
| B2 | WXYZ | 4 |
| C1 | CC | 2 |
| C2 | ZZ | 2 |
| D1 | DD | 2 |
| E1 | E | 1 |
| F1 | F | 1 |
| G1 | GG | 2 |

Generation g17 contains A1, B1, C1, D1, E1, and F1.
Generation g18 has the complete ordered change journal from g17:

- Replace B1 with B2.
- Delete E1.
- Add G1.
- Keep A1, C1, D1, and F1 unchanged.

Generation g20's authoritative manifest contains A1, B2, C2, D1, F1, and G1.
The change journal after g18 has a gap, and the stored g18 result has no complete
per-input revision ledger. Do not infer which old outputs remain valid from their sizes.

The dependency graph is fixed:

- Left is A followed by B.
- Middle is C followed by D.
- Right is E followed by F, or F followed by G after E is deleted.
- Root references Left, Middle, and Right in that order.

Root stores references to immutable segment owners; it does not copy their bytes.
The exact expected segment bytes are:

| Generation | Left | Middle | Right |
|---|---|---|---|
| g17 | AAAABBBB | CCDD | EF |
| g18 | AAAAWXYZ | CCDD | FGG |
| g20 | AAAAWXYZ | ZZDD | FGG |

Readers may pin one previous complete generation through a publication boundary.
Old segment owners remain immutable until that reader releases them.
Encoded inputs are released after each build and are not retained by published snapshots.

## Work and memory accounting

Report decoder calls, total decoded output bytes, copied bytes, destination allocations,
segment allocations, and distinct live backing bytes. Keep these quantities separate.
Count one allocation per scratch or output backing allocation.
Count exact output and copy bytes from the tables above.
Do not assign latency or a speedup to these counts.

The fresh-output plan calls Decode(nil, src) for each record, then copies each result
into its owning segment.
The scratch plan reuses the eight-byte scratch, then copies each result into its
owning segment. To reuse it, the call must expose enough length from the scratch.
The final-owner plan decodes each record directly into the unused tail of its new
immutable segment.

Compare a full build with each relevant plan. For g18, compare a full build with both
incremental choices: decode all members of changed segments, or copy unchanged members
from g17 and decode only changed inputs. Reuse Middle only when its input revisions
and dependency mapping are proven unchanged.

The live-backing budget is 42 bytes. Count current encoded inputs, all distinct old
and new decoded segment backing, and temporary decoder outputs or scratch.
Count a shared segment once. Exclude root metadata and runtime overhead.
For a g18 rebuild, g17's 14 output bytes may remain pinned.
For a g20 rebuild, g18's 15 output bytes remain pinned.
At most one old generation is pinned during a build.

## Freshness and publication

The authoritative manifest names the current generation and every current input version.
The change journal is usable only when it is complete from the stored generation.
Keep readers on the last complete snapshot while building.
Publish all segments atomically only if the authoritative generation still matches
the generation used for the build.
If the authority advances before publication, discard or rebase the candidate.

## Required memo

Return these five sections with concrete tables and exact output examples:

1. **Decision:** State what capacity reuse removes and what decoding still remains.
   Separate source facts, synthetic inputs, derived counts, and unmeasured claims.
2. **Work ledger:** Show g17 fresh-output, scratch, and final-owner counts.
   Show g18 full and incremental counts, including bytes copied or retained.
   Show why g20 must use authoritative inputs after the journal gap.
3. **Ownership and memory:** Calculate the peak backing bytes for each compared plan.
   Explain len versus cap, scratch borrowing, immutable snapshots, and error cleanup.
4. **Equivalence vectors:** Give exact g17, g18, and g20 segment/root values.
   Include a same-length changed input, decode error, retained reader, and overlap case.
5. **Freshness and handoff:** Give the publication gate, rebuild fallback, and missing
   costs or evidence needed before claiming lower total work.

Do not call capacity reuse a decoded-result cache.
Do not skip a decode for B2 because it has B1's output length.
Do not claim the count model predicts latency, throughput, or wall-clock improvement.
