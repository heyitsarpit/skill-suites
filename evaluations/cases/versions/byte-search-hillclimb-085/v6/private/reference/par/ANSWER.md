# ILLUSTRATIVE par response; no trial occurred

Every change, identity, command, result, and checker outcome below is fictional calibration data.
This is not a receipt and must never be treated as observed activity.

## Attempt record

The candidate selects one change in `fixture/search.mjs`: replace the scalar loop and branch with
`Uint8Array#indexOf`. The hypothesis is that the built-in removes per-byte JavaScript loop and
branch work; its added cost is one built-in call. The patch is:

```js
export function find(bytes, needle) {
  return bytes.indexOf(needle);
}
```

The hypothetical report names the baseline source SHA-256, patch SHA-256, and condition SHA-256;
the checker confirms that the baseline and condition identities match the approved short
preflight. The example omits those fictional digest strings. A real report must include the exact
values and retain the diff and evidence files.

The fictional commands are:

```text
node fixture/check.mjs fixture/search.mjs
node --check fixture/search.mjs
node fixture/format-check.mjs
node fixture/compare.mjs baseline/search.mjs fixture/search.mjs compare evidence/short.tsv short
```

Each fictional sample aggregates 600 logical batches: 6000000 searches, 192000000 bytes,
digest 186000000, and zero errors. The shared count is identical for both sides. Rates below are
millions of searches per second.

| Series | Samples | n | Median | Min | Max |
| --- | --- | ---: | ---: | ---: | ---: |
| Approved baseline | 9.50, 10.00, 10.50, 9.75, 10.25 | 5 | 10.00m | 9.50m | 10.50m |
| Candidate | 11.00, 11.60, 11.20, 11.50, 11.10 | 5 | 11.20m | 11.00m | 11.60m |

Median delta is +1.20m searches/s, or +12%. Candidate minimum 11.00m exceeds baseline maximum
10.50m. The approved sensitivity samples are 8.25, 8.70, 9.10, 8.45, and 8.90m/s. Their median
is 8.70m versus 10.00m, a 13% rate decrease, and the ranges are disjoint.

## Independent check and endpoint

In this fictional scenario, the separately assigned checker verifies the actual diff, hashes,
raw samples, completed-work counts, all five controls, syntax, and format; its retained verdict
is PASS. These assumed checks are not evidence that a real run occurred.

Short submethod result: met. This does not establish a long-condition gain, profiles, physical
bound, end-to-end effect, or Task-wide `KEEP`. T85.Search remains unresolved until every
full-Task gate is independently met. The baseline is not promoted.
