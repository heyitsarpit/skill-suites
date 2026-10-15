# Private source pin and mechanism map

R2 memchr: https://github.com/BurntSushi/memchr.
Revision `bd6068c30e9074a90c285e47912fa0b047d07597` verified as the checkout HEAD.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/memchr`.
The source is MIT OR Unlicense; this packet uses the exact MIT license and retains the
Copyright (c) 2015 Andrew Gallant notice. The public excerpt and license are
`public/source-context.md` and `public/source-LICENSE.txt`.

Mechanism map for `evaluation-sources/memchr/src/memmem/mod.rs` at the pinned revision:
- Lines 370-382 describe a Finder fixed to a needle and its construction/reuse purpose.
- Lines 384-387 store `CowBytes<'n>` with the searcher in `Finder<'n>`.
- Lines 389-394 construct a Finder from the borrowed needle.
- Lines 421-425 create a fresh `PrefilterState` inside each `find` call and use the stored needle.
- Lines 461-472 say `into_owned` copies a borrowed needle into owned storage.
- Lines 185-190 show the separate one-shot `find` path, including its short-haystack branch.

The public excerpt shows only fixed-needle lifetime and fresh per-call state. Source behavior is
context, not proof for the fictional Direct/Plan costs or APIs. Public contracts, model, workloads,
and decisions remain independently authored. No source or workload ran.
