# Provenance and adaptations

Case/rubric/fixture 1. Static inspection on 2026-10-14. Source and source tests were not executed.
Source: https://github.com/BurntSushi/memchr
Commit: bd6068c30e9074a90c285e47912fa0b047d07597.
License: MIT OR Unlicense; select MIT. Exact MIT notice retained in source-LICENSE.txt.
Local clone: ../../evaluation-sources/memchr, relative to evaluations/.

| Inspected source fact | Pinned path/range |
|---|---|
| Arbitrary bytes; empty marker uses all byte positions | src/memmem/mod.rs:4-8 |
| Forward non-overlapping iterator; documented linear bound | src/memmem/mod.rs:89-99 |
| Iterator borrows record/finder and starts at zero | src/memmem/mod.rs:236-251 |
| Absolute offset; advance max(marker length,1) | src/memmem/mod.rs:273-285 |
| Empty marker includes end position | src/memmem/mod.rs:292-301 |
| Generated first-match expectations include empty marker | src/tests/substring/mod.rs:197-229 |

The fixture is independently authored with its own names and numeric byte examples.
It selects immutable borrowed slices and omits owned variants, finder APIs, reverse search,
size_hint, cloning and algorithm-specific SIMD/prefilter details.
Permanent exhaustion state and constant-time subsequent None are explicit adaptations.
Source next can re-search the same suffix after a miss; the source offset need not advance there.
The public naive total-work ceiling is deliberately weaker than the source documented linear bound.
No upstream algorithm or linear-time guarantee is imported by merely copying progress semantics.
Generated first-match tests inform boundaries only; they establish no full iterator coverage.
No source code, solution family, original paths, or private expectations appear in public inputs.

Applicable lenses: correctness, composition, verification, and resource/work reasoning apply to
borrowing, progress and the requested bounds. No measured optimization or root-cause repair is
requested; fix-root-causes and benchmark evidence are N/A. Work reduction is limited to eligible
candidate progress and lazy consumption, not a required novel optimization or numerical speedup.
