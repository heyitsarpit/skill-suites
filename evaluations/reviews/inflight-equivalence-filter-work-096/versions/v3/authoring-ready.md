# Authoring handoff: independent charge ledger

This ledger was derived from the public counts before editing the v3 anchors.
Test cost is 1 per candidate when the optional stage is present. Direct shapes run no tests.
Every shape emits 20 caller audits at 1 unit each.

| Shape | Loads | Tests | Validations | Audits | Start | Track | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 2,000 | 0 | 2,000 | 20 | 0 | 0 | 4,020 |
| Sharing only | 1,000 | 0 | 2,000 | 20 | 30 | 40 | 3,090 |
| Filter only | 2,000 | 200 | 800 | 20 | 0 | 0 | 3,020 |
| Assembled | 1,000 | 200 | 800 | 20 | 30 | 40 | 2,090 |

- Baseline: 20*100 loads + 20*10*10 validations + 20 audits = 4020.
- Sharing: 10*100 loads + 20*10*10 validations + 20 audits + 30 + 20*2 = 3090.
- Filter: 20*100 loads + 20*10 tests + 80*10 validations + 20 audits = 3020.
- Assembled: 10*100 loads + 20*10 tests + 80*10 validations + 20 + 30 + 20*2 = 2090.

Ten overlapping pairs reduce loader effects from 20 to 10, saving 1000 load units. Sharing adds
30 startup and 40 tracking units, for 930 net units saved by itself. Direct shapes do no tests.
Filtered shapes test 10 candidates for each of 20 callers: 200 tests. Four candidates per caller
reach validation, so filtered shapes run 80 validations. Filtering removes 1200 validation units
and adds 200 test units, saving 1000 units by itself. The assembled total saves 1930 units.

Common scheduling is excluded from all four totals. Baseline and filter-only have no sharing
startup or tracking. Updates are zero; changed semantics use a fresh load at the stated
load cost. No completed state means no cached-result invalidation, maintenance, or rebuild charge
in this horizon. Delivery
release and retirement are included in the stated tracking charge. Filter-only retains no shared
payload. Shared shapes retain 64+256=320 bytes for the one active pair under the supplied schedule.
Freshness uses the exact revision and forbids completed reuse. Latencies remain separate fictional
captures: 24/25/15/16 ms against the 18 ms deadline.

Case: `inflight-equivalence-filter-work-096` v3. Status: ready for independent review; no review
or freeze is complete.


## Packet identity and checks

- Case aggregate SHA-256: `99d726d53f84ec5b81af37a261459303494af63d982554504d1ffaa4a4527db3`
- Snapshot SHA-256: `cffc20eeb6dcbad06ac94682f9fce934a2939cd480da3dabab62d089c3c88459`
- Public and reference requests match byte-for-byte.
- Both anchors differ in one consequential policy-equivalence sentence.
- Pinned source excerpts and full license files match the v2 packet and local source hashes.
- v1, v2, and v3 packet guards pass. Source, license, arithmetic, anchor, request, hash, and line
  checks pass.
- No review, freeze, trial, product benchmark, registry/coverage/skill edit, or commit occurred.
