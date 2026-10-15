# Authoring handoff: pinned source correction

Case: `inflight-equivalence-filter-work-096` v4. Independent review is pending.

Both public source links now target files at pinned commit prefixes; each full commit is shown
beside its link and verified against the local checkout. Byte comparison found the v3 memchr
excerpt omitted the outer brace on line 979. V4 restores it; the excerpt now exactly matches
contiguous lines 965–992. `case.json`, provenance, public request, both reference requests, and
the source snapshot record the same range. Groupcache remains lines 23–63. Source and included
license bytes match their pinned checkouts.

The corrected optional-filter charge semantics and four-shape ledger are preserved:

| Shape | Loads | Tests | Validations | Audits | Start | Track | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 2,000 | 0 | 2,000 | 20 | 0 | 0 | 4,020 |
| Sharing only | 1,000 | 0 | 2,000 | 20 | 30 | 40 | 3,090 |
| Filter only | 2,000 | 200 | 800 | 20 | 0 | 0 | 3,020 |
| Assembled | 1,000 | 200 | 800 | 20 | 30 | 40 | 2,090 |

Independent formulas from the public counts:

- Baseline: 20*100 loads + 20*10*10 validations + 20 audits = 4020.
- Sharing: 10*100 loads + 20*10*10 validations + 20 audits + 30 startup + 40 tracking = 3090.
- Filter: 20*100 loads + 200 tests + 80*10 validations + 20 audits = 3020.
- Assembled: 10*100 loads + 200 tests + 80*10 validations + 20 audits + 30 + 40 = 2090.

Direct shapes run zero tests and validate all 200 candidates. Filtered shapes test 200 entries and
validate 80 survivors. The fixture, fictional latencies, memory/freshness/lifecycle limits, anchors,
calibration, rubric, and vectors are unchanged from v3.

- Case aggregate SHA-256:
  `0f968533d201173d6ef2187b45acd9f703baed4f30d55fbecf5652fd2e4ec9db`
- Snapshot SHA-256:
  `a4bfe5bab39091210e2ee06d784072c79ff02ac692efdcba98babcde6e813571`
- v1–v4 packet guards, source and license checks, anchor/request identity, range checks, and
  authored Markdown 100-column checks pass. v1–v3 packet bytes remain unchanged.
- No independent review, freeze, trial, benchmark, skill/registry edit, or commit occurred.
