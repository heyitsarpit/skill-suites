# Source pin, license and adaptation boundary

Source: https://github.com/sindresorhus/quick-lru
Revision: a2190ebdf8e455b95a7138803d274ff5ed57ebcd.
Local cache: /Users/arpit/Developer/workflow/evaluation-sources/quick-lru.
Local HEAD equals the pin. The exact public excerpt is index.js lines 40–50, 105–118 and
137–147. It covers expiry callback/deletion and the get/has paths. The public and private
MIT license files match the pinned `license` bytes. The excerpt is not a complete source
file, and no upstream performance claim is supplied.

Static source inspection confirms that #deleteIfExpired checks expiry <= Date.now(),
calls onEviction when configured, then deletes. get and has invoke expiry checking for
resident entries. A get can consume an expired entry before a later has, so the public
has probe has a separate resident instance. No source tests, source benchmarks, workload,
candidate or model execution occurred. No upstream defect is asserted.

Adaptation boundary: C1's bounded partitioned cache contract, fixed clock, harness expiry
rewrite, commands/revisions, consumer, resource/profile/work receipts and every number are
authored fiction. The source excerpt supports only the selected expiry semantics. It does
not supply the fictional cache implementations, captures, or performance data. The public
task states this boundary. The benchmark-checklist and explain-the-number methods own the
audit method; the public task does not provide its answer sequence.

V3 adds a narrow licensed source excerpt and moves derived calculations/conclusions into
private anchors and the cost ledger. V2 and original v1 remain immutable. The par and
near-miss remain complete outputs; their only consequential difference is U's imported F
receipts in the near-miss. Static reading and arithmetic establish packet consistency only,
not candidate method, actual measurements or runtime adherence.
