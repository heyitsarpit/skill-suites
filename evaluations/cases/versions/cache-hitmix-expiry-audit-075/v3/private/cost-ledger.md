# Independent count and cost ledger

This ledger recomputes the answer values from public counts and timings. All captures remain
fictional. U's rates use intended counts and are nominal because its completion receipts
are withheld. MB uses decimal units.

## Inputs and formulas

Each intended sample has 100,000 calls and 1,600,000 accounted bytes. For a median of
`t` milliseconds: calls/s = 100,000 / (t / 1,000); bytes/s = 1,600,000 / (t / 1,000).
For A/B medians: speed ratio = A / B; duration reduction = (A - B) / A. A reported
consumer micro share = micro median / consumer median. These formulas are private audit
work, not public task instructions.

## Micro views

| Branch | A/B medians ms | A/B ranges ms | Calls/s A/B | MB/s A/B |
| --- | --- | --- | --- | --- |
| O | 40 / 20 | 38–42 / 19–21 | 2.5M / 5M | 40 / 80 |
| F | 40 / 30 | 38–42 / 29–31 | 2.5M / 3.333333M | 40 / 53.333333 |
| U | 40 / 30 | 38–42 / 29–31 | 2.5M / 3.333333M nominal | 40 / 53.333333 nominal |

| Branch | Median gap | Range widths A/B | Ratio | Duration reduction |
| --- | --- | --- | --- | --- |
| O | 20 ms | 4 / 2 ms | 2x | 50% |
| F | 10 ms | 4 / 2 ms | 1.333333x | 25% |
| U | 10 ms | 4 / 2 ms | 1.333333x | 25% |

Each view has five samples per side. O/F/U gaps exceed both range widths. U's separation
does not supply its withheld completion or correctness receipts.

## Consumer views

| Branch | A/B medians ms | A/B ranges ms | Calls/s A/B | MB/s A/B |
| --- | --- | --- | --- | --- |
| O | 200 / 180 | 198–202 / 179–181 | 0.5M / 0.555556M | 8 / 8.888889 |
| F | 200 / 190 | 198–202 / 189–191 | 0.5M / 0.526316M | 8 / 8.421053 |
| U | 200 / 190 | 198–202 / 189–191 | 0.5M / 0.526316M nominal | 8 / 8.421053 nominal |

| Branch | Median gap | Range widths A/B | Ratio | Duration reduction | Micro share A/B |
| --- | --- | --- | --- | --- | --- |
| O | 20 ms | 4 / 2 ms | 1.111111x | 10% | 20% / 11.111111% |
| F | 10 ms | 4 / 2 ms | 1.052632x | 5% | 20% / 15.789474% |
| U | 10 ms | 4 / 2 ms | 1.052632x | 5% | 20% / 15.789474% |

The unchanged median consumer work is 160 ms on each side. Removing all 40 ms of the
baseline micro component from a 200 ms consumer gives a 20% duration ceiling and a
1.25x speed ceiling. Removing a 50% component from baseline micro time gives a 2x
maximum speed ratio. F's profile change is 10 ms; the baseline component is 20 ms.

## Optional setup-inclusive consumer arithmetic

These totals add the supplied setup observation once to each consumer median. They are
conditional arithmetic, not collected end-to-end windows. U values also assume its
intended 100,000 calls completed.

| Branch | Setup A/B ms | Totals A/B ms | Shifted ranges A/B ms |
| --- | --- | --- | --- |
| O | 4 / 5 | 204 / 185 | 202–206 / 184–186 |
| F | 4 / 4 | 204 / 194 | 202–206 / 193–195 |
| U | 4 / 4 | 204 / 194 | 202–206 / 193–195 |

| Branch | Calls/s A/B | MB/s A/B |
| --- | --- | --- |
| O | 490,196.078 / 540,540.541 | 7.843137 / 8.648649 |
| F | 490,196.078 / 515,463.918 | 7.843137 / 8.247423 |
| U | 490,196.078 / 515,463.918 nominal | 7.843137 / 8.247423 nominal |

| Branch | Ratio | Duration reduction | Micro share A/B |
| --- | --- | --- | --- |
| O | 1.102703x | 9.313725% | 19.607843 / 10.810811% |
| F | 1.051546x | 4.901961% | 19.607843 / 15.463918% |
| U | 1.051546x | 4.901961% | 19.607843 / 15.463918% |

## Outcome and decision cross-check

- O expects 50,000 hits, 50,000 misses, sum 350,000 and 25,000 callbacks. H1 records
  these totals. H2 records 75,000 hits, 25,000 misses, sum 525,000 and no callbacks.
  Its expired get returns and separate expired has receipt both retain expired entries.
- F records 50,000 hits, 50,000 misses, sum 350,000 and 25,000 callbacks on both sides.
  Exact per-result and callback receipts match; separate expired get and has each return
  absent after one callback.
- U supplies no error, oracle, outcome/effect, completion/consumption, or independent
  get/has receipt. Matching F values do not change U's evidence.
- Bounded judgments: O does not compare equivalent required work; F supports only a
  conditional claim for W075 and the supplied consumer; U's performance conclusion is
  unresolved. None describes executed performance or authorizes adoption.
