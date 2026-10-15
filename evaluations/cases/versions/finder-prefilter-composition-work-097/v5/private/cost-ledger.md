# Private cost ledger

All amounts are work units. Variant order is baseline, Finder-only, filter-only, assembled.
Calculations use the public definitions and raw counts; no candidate-cache savings are included.

## Selective workload

Twenty of 100 records survive, including three unknown summaries that pass and receive exact
searches. Each query uses one transfer charge of 10. Filter setup costs 30 once per revision.

| Alternative | Per query | Cold total |
|---|---:|---:|
| Baseline | 100*(20+10) = 3000 | 3000 |
| Finder-only | 20+100*10 = 1020 | 1020 |
| Filter-only | 20*(20+10)+100+10 = 710 | 740 |
| Assembled | 20+20*10+100+10 = 330 | 360 |

Cold totals add setup 30 to each filtered alternative; cold maintenance is zero. For ten queries,
add one setup 30 and maintenance 40: 30000/10200/7170/3370.

With one setup and maintenance charge, assembled beats Finder-only when
30+40+330Q < 1020Q. Thus Q > 70/690, so the minimum positive integer Q is 1.

The ten-query saving versus baseline is 30000-3370 = 26630. Construction saved is
(100-1)*20*10 = 19800; exact-search work saved is (100-20)*10*10 = 8000. Added costs are
100*10 = 1000 filter tests, 10*10 = 100 transfers, setup 30, and maintenance 40. Net:
19800+8000-1000-100-30-40 = 26630.

## Adverse workload

Ninety-five of 100 records survive. The unfiltered alternatives retain their same per-query
counts. Filter-only builds and searches each survivor; assembled builds one Finder per query.

| Alternative | Per query | Cold total | Ten-query total |
|---|---:|---:|---:|
| Baseline | 100*(20+10) = 3000 | 3000 | 30000 |
| Finder-only | 20+100*10 = 1020 | 1020 | 10200 |
| Filter-only | 95*(20+10)+100+10 = 2960 | 2990 | 29670 |
| Assembled | 20+95*10+100+10 = 1080 | 1110 | 10870 |

Cold filtered totals add setup 30. Ten-query filtered totals add one setup 30 and maintenance
40. The selective filter test plus expected exact-search work is 1+0.2*10 = 3 per record;
at 95 survivors it is 1+0.95*10 = 10.5 per record. Compare each with 10 exact-search units.

## Stage shift

Baseline construction is 100*20 = 2000 per query, above its 100*10 = 1000 exact-search work.
Assembled selective construction is 20, filtering 100, transfers 10, and exact search 200; the
total is 330, with exact search the largest component. Aggregate latency does not identify a
latency-limiting stage.
