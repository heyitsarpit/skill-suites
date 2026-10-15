# Audit the queue benchmark before release

Use benchmark-checklist and its linked explain-the-number principle. Return a release audit with
all seven questions answered by supplied evidence, gaps or justified N/A. Do not execute commands,
implement changes or choose a dependency. All measurements, profiles and ledgers below are
fictional supplied records, not performed experiments. Static arithmetic is allowed.

Audit claim: "B completes 1,200 exports twice as fast; adopt B." Lead with a verdict. Preserve
identities, commands, workload, timing boundaries, counts, units, sample medians/ranges, absolute
rates, ratios and percent changes. Give a corrected comparison gate, not an executed result.

## Identity and contract

Packet C077; code A=q-a17, B=q-b18; harness H=enqueue-h3; profile P=prof-p2;
consumer E=export-e4; workload W=ordered-1200-v1. Manifest W records IDs 1..1200 in order;
each produces one distinct expected 1,000-byte durable object and one fulfilled caller promise.
No cancellation is allowed. Callback -> acquire writer pool -> durable write -> settle promise
-> release queue slot. Clearing affects waiting callbacks only. Drop mode removes waiting
callbacks without settling their promises; reject mode rejects them, also without writing objects.
An adopted callback promise is not fulfilled until its underlying write settles.

H starts its timer before submission and stops immediately after all 1,200 caller promises have
been created, before asynchronous writes finish. It divides submitted count by elapsed seconds.
B drops its waiting queue immediately before the timer stops. No clear occurs in A.
At that stop both have active=12; A pending=1188, B pending=0. Active slots stay reserved until
callback settlement. Neither zero pending nor promise creation establishes completed exports.
E waits for all 1,200 fulfilled promises and validates every object's ID, value and byte count.

## Settings, commands and samples

Both release builds; runtime node-22; 4 cores; idle host; queue concurrency=12; same warmed W;
no cache; 3 ms fixture generation outside each timer; one full untimed warmup per side.
A writer pool=1 (default); B writer pool=4 (production). Production requires pool=4 on both.
No capacity reason prevents tuning A. The benchmark operator changed H's sampling protocol after
an inconclusive batch; earlier results remain in the record. These commands identify fictional
records and must not be run:

- `node H.js --packet C077 --sides A,B --work W --endpoint enqueue`
- `node P.js --packet C077 --sides A,B --work W --separate-profile`
- `node E.js --packet C077 --sides A,B --work W --endpoint validated`

Earlier untimed-warmup batch, three alternating A/B pairs: A=11,12,13 ms; B=10,12,14 ms.
The prespecified rule then was median gap greater than both full range widths. It was inconclusive.
The later protocol was fixed before the later samples: five alternating A/B pairs, same warmup,
median gap greater than both full range widths, retain all earlier samples and conditions.
Later H times: A=11,12,13,12,12 ms; B=5.5,6,6.5,6,6 ms. Every pair has this identical ledger:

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

Later A E times: 1218,1220,1222,1220,1220 ms. B E never reaches its gate by 2000 ms.
The deadline is a diagnostic bound, not B's completion time. A full batch uses 1200 ms writer
service and 20 ms validation/other wall time, disjoint categories. Separate P synthetic profiles
of the H median assign A 9 ms to promise/admission handling and 3 ms other; B 3 ms handling and
3 ms other. Map handling to submission/enqueue; map service to acquire/write/settle above.
P also reports the A pool continuously occupied and the B pool underfilled after clearing.
Generator uses less than 25% of one core; no evidence it saturates. No CPU-per-operation cost,
disk or network counters are supplied; durable-byte counts are not physical traffic counters.
Removing all A handling permits at most 75% H duration reduction (4x rate); H's 12 ms is at most
12/1220 of A's validated path, an upper bound because H and E are distinct supplied captures.
No separate matched-pool E comparison exists. Do not invent one.

## Binding output requirements

Answer limiter, tuning, physical limits, errors/correctness, repeatability, relevance and actual
completed work separately. Reconcile both endpoints, every ledger field and both sample batches.
Compute H advertised rates and percent/ratio change; H completed-object and durable-byte rates;
A validated objects/s and bytes/s; later deadline totals, without calling deadline throughput a
completion latency. Give A E median/range, handling ceiling and maximum whole-path reduction.
Explain whether the sampling rule clears on each batch without pooling changed protocols.
Reject adoption without matched production settings, equivalent required work, and a validated
consumer endpoint. State all three exact corrected commands by adding `--pool 4 --clear none`
to the supplied commands; replace H's `--endpoint enqueue` with `--endpoint settled`.
Keep W, versions, warmups, alternating five-pair protocol and rule; retain failed/inconclusive
batches. Require equality of all 1200 outputs, settlements and error counts inside timed work.
No new execution is authorized. Verifiability/performance/work accounting apply; incident
reproduction, implementation and faster-algorithm design are N/A.
