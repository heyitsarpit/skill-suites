# Private provenance and adaptations

Source: https://github.com/BurntSushi/memchr
Pinned revision, independently read from local HEAD:
bd6068c30e9074a90c285e47912fa0b047d07597.
Local source: /Users/arpit/Developer/workflow/evaluation-sources/memchr.
Cross-section: `src/memchr.rs`, lines 5–9, copied exactly to `public/source-excerpt.md`.
The source declares `Unlicense OR MIT`; this packet uses MIT. `LICENSE-MIT` was read at the
pin and copied exactly to `private/source-LICENSE.txt`. The source file has no leading
copyright header. Andrew Gallant's attribution appears in the excerpt metadata and notice.

The excerpt supports the first-byte contract: return the first matching index or `None`, and
any returned index is below the slice length. C076's invalid-UTF-8 wording is an explicit byte
adaptation. No Unicode text semantics or upstream speed claim is imported.

Scalar/vector fictional implementations, manifest loading and relocation, profiles, resources,
commands, revisions, oracle records, consumer work, measurements, and physical probe are
independently authored fiction. No upstream implementation code is copied. No source tests,
candidate, workload, model, benchmark, or profiling execution occurred.

The case assesses a benchmark claim with the current `benchmark-checklist` method. The public
task asks for an evidence-based assessment of both supplied captures; it does not prescribe a
question sequence or corrected-run recipe. The adaptation and fictional-evidence boundaries
are stated in the public packet.

The v2 packet and freezes remain historical and unchanged. This v3 adds only a short licensed
documentation excerpt and removes supplied analysis recipes and calculated answers from the
public request. All expected calculations are recorded privately in `cost-ledger.md`.
