# Review the queue evidence before release

Use benchmark-checklist and its linked explain-the-number principle as framing. Return a concise
release audit, lead with a verdict, and answer the five checks below. C077 is a fictional
adaptation: its identities, workload, commands, timings, profiles and ledgers are supplied
observations, not performed experiments. The included p-limit excerpt is real source pinned to
commit `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`; its provenance and MIT license are included.

Use only the supplied source excerpt and C077 record. Keep implementation facts distinct from
fictional observations. Do not execute the fictional commands, change code, or choose a dependency.
Do not calculate throughput, ratios, percentages or timing bounds. Do not infer unreported results.

1. From the excerpt, explain how `resolve(result)`, `await result` and `next()` relate to caller
   settlement and queue-slot sequencing. Describe the two `clearQueue` branches conditionally;
   do not assume which option C077 used.
2. Say what H's timed interval measures. Use its submitted, started, settled and object records to
   assess whether that interval establishes completed exports, including the later deadline record.
3. Assess whether both variants completed the same required work. Separate missing outputs and
   unresolved promises from writer errors, and account for E's validation gate.
4. Assess comparison fairness and evidence limits. Address the writer pools, sampling history,
   synthetic profile/resource observations, and missing physical-resource counters.
5. Decide whether the supplied record supports adoption. State the minimum evidence needed for a
   fair release comparison, while keeping the earlier and later sampling batches distinct.

## Source excerpt

Read `source-excerpts/p-limit-index.md` for the exact pinned code and
`SOURCE-LICENSE.txt` for its license. It contains only narrow implementation excerpts; do not
extend claims beyond those lines and ordinary Promise resolution semantics.

## Synthetic C077 identity and contract

Packet C077; code A=`q-a17`, B=`q-b18`; harness H=`enqueue-h3`; profile P=`prof-p2`;
consumer E=`export-e4`; workload W=`ordered-1200-v1`. Manifest W records IDs 1..1200 in order.
Each ID requires one distinct expected 1,000-byte durable object and one fulfilled caller promise.
No cancellation is allowed. The callback path is callback -> acquire writer pool -> durable write
-> settle promise -> release queue slot. In this fictional record, clearing affects waiting
callbacks only. Drop mode removes waiting callbacks without settling their promises; reject mode
rejects them without writing objects. An adopted callback promise is not fulfilled until its
underlying write settles.

H starts its timer before submission and stops immediately after all 1,200 caller promises have
been created, before asynchronous writes finish. It divides submitted count by elapsed seconds.
B drops its waiting queue immediately before the timer stops. No clear occurs in A. At that stop
both have active=12; A pending=1188, B pending=0. Active slots stay reserved until callback
settlement. Neither zero pending nor promise creation establishes completed exports. E waits for
all 1,200 fulfilled promises and validates every object's ID, value and byte count.

## Synthetic settings and observations

Both are release builds on runtime node-22, 4 cores and an idle host, with queue concurrency=12,
the same warmed W, no cache, 3 ms fixture generation outside each timer, and one full untimed
warmup per side. A writer pool=1 (default); B writer pool=4 (production). Production requires
pool=4 on both. No capacity reason prevents tuning A. The operator changed H's sampling protocol
after an inconclusive batch; earlier results remain in the record. These commands identify
fictional records and must not be run:

- `node H.js --packet C077 --sides A,B --work W --endpoint enqueue`
- `node P.js --packet C077 --sides A,B --work W --separate-profile`
- `node E.js --packet C077 --sides A,B --work W --endpoint validated`

Earlier untimed-warmup batch, three alternating A/B pairs: A=11,12,13 ms; B=10,12,14 ms. The
prespecified rule then was median gap greater than both full range widths. The batch was recorded
as inconclusive. The later protocol was fixed before later samples: five alternating A/B pairs,
same warmup, the same rule, and retention of all earlier samples and conditions. Later H times:
A=11,12,13,12,12 ms; B=5.5,6,6.5,6,6 ms. Every pair has this identical ledger:

| Endpoint / count | A | B |
|---|---:|---:|
| H submitted / started | 1200 / 12 | 1200 / 12 |
| H fulfilled / rejected / unresolved | 0 / 0 / 1200 | 0 / 0 / 1200 |
| H correct durable objects / durable bytes | 0 / 0 | 0 / 0 |
| H dropped waiting callbacks | 0 | 1188 |
| At 2000 ms: started / fulfilled | 1200 / 1200 | 12 / 12 |
| At 2000 ms: rejected / unresolved | 0 / 0 | 0 / 1188 |
| At 2000 ms: correct objects / bytes | 1200 / 1200000 | 12 / 12000 |
| At 2000 ms: write errors / duplicate or wrong objects / cache hits | 0 / 0 / 0 | 0 / 0 / 0 |

Later A E times: 1218,1220,1222,1220,1220 ms. B E never reaches its gate by 2000 ms. The
deadline is a diagnostic bound, not B's completion time. A full batch uses 1200 ms writer service
and 20 ms validation/other wall time, disjoint categories. Separate P synthetic profiles of the H
median assign A 9 ms to promise/admission handling and 3 ms other; B 3 ms handling and 3 ms other.
The record maps handling to submission/enqueue and service to acquire/write/settle. P also reports
the A pool continuously occupied and the B pool underfilled after clearing.

The generator uses less than 25% of one core; the record contains no evidence it saturates. No
CPU-per-operation cost, disk counter or network counter is supplied. Durable-byte counts are not
physical-traffic counters. No separate matched-pool E comparison exists.
