# Verdict: inconclusive for adoption; advertised completion claim invalid

These are fictional C077 records, not runs I performed. A=q-a17, B=q-b18, H=enqueue-h3,
P=prof-p2, E=export-e4, W=ordered-1200-v1. W IDs 1..1200 each require one correct 1000-byte
object and a fulfilled promise. Commands identifying the supplied records:

- `node H.js --packet C077 --sides A,B --work W --endpoint enqueue`
- `node P.js --packet C077 --sides A,B --work W --separate-profile`
- `node E.js --packet C077 --sides A,B --work W --endpoint validated`

1. Why not double? Separate P maps admission handling to submission/enqueue: A 9 ms handling
   plus 3 ms other, B 3+3 ms. H measures admission, not writes. Removing A's 9 ms caps H
   reduction at 75%, rate at 4x; halving duration fits that bound but proves no export gain.
   A's validated path is limited by serialized acquire/write/settle service: pool=1 continuously
   occupied, 1200 ms service plus 20 ms validation/other. B underfills its pool after dropping.
   Generator <25% of one core is not saturated. Profiles are separate from reported timings.
2. Was it tuned? Both release, node-22, 4 idle cores, concurrency=12, warmed identical W,
   no cache, 3 ms setup excluded, one untimed full warmup each. A pool=1 default versus B pool=4
   production is unfair. A can be tuned; today's settings do not justify adoption. Clear also
   differs. Missing matched-pool E evidence prevents choosing a winner.
3. Did it break limits? Later H A median 12 ms, range 11..13; B median 6 ms, range 5.5..6.5.
   Advertised admission rates are 100000 and 200000 submissions/s: +100000/s, +100%, 2x;
   time falls 6 ms, 50%. H completed-object rates are 100000 and 200000 objects/s; durable-byte
   rates are 100000000 and 200000000 bytes/s: +100%, 2x, since created promises count as completion.
   Counting 1200000 nominal input bytes would print
   100 MB/s and 200 MB/s, but neither is durable/physical throughput. No disk/network counters
   or CPU cost per operation permit a physical ceiling check. Do not infer traffic from objects.
4. Did it error? At H each side submitted 1200, started 12, fulfilled/rejected 0/0, unresolved
   1200, correct durable objects/bytes 0/0. A pending1188; B pending0 after dropping1188;
   active12 both. At 2000 ms A started/fulfilled1200/1200, rejected/unresolved0/0, correct
   objects/bytes1200/1200000; B12/12, 0/1188, 12/12000. Both have zero writer errors,
   duplicates/wrong objects and cache hits. Zero errors hides omission, not equal success.
   B has 1188 missing required objects and permanently unfulfilled caller promises.
5. Does it reproduce? Earlier three alternating pairs: A median12 range11..13; B median12
   range10..14; gap0 fails widths2/4. Retain this inconclusive batch. Later five alternating
   pairs have gap6 exceeding widths2/1 under the rule fixed before those samples. Admission
   timing separation clears that rule, not correctness/tuning gates. Do not pool changed
   protocols or select only favorable results. Warmup was equal and host idle; no extra runs.
6. Does it matter? A E median1220 ms range1218..1222, five supplied pairs. A validated rate
   1200/1.220=983.6066 objects/s; 1200000/1.220=983606.56 bytes/s (0.983607 MB/s).
   H12/1220=0.983607% of A path as an upper bound from separate captures; saving all12 ms
   can reduce at most0.983607%, speed at most1220/1208=1.009934x (+0.993377% rate).
   Saving handling9 ms alone bounds reduction at0.737705%, rate1220/1211=1.007432x.
   B E does not complete by2000 ms: no validated latency/rate ratio or percent gain exists.
   Deadline counts imply A1200 and B12 objects, 1200000/12000 bytes: B is1188 objects and
   1188000 bytes fewer (99% fewer), solely diagnostic totals, not completed-batch throughput.
7. Did it even happen? Timer stops after promise creation, before writes. Promise adoption
   waits for underlying write settlement; active slots remain until then. Empty waiting queue
   is not all-promises completion. Drop removes1188 callbacks and leaves their caller promises
   unresolved; reject would settle them as errors without satisfying required exports either.
   E's all-promises plus exact-output gate is the consumer endpoint. H's zero completed ledger
   explicitly disproves using its submitted counter as completed throughput.

Corrected gate, proposed only:

- `node H.js --packet C077 --sides A,B --work W --endpoint settled --pool 4 --clear none`
- `node P.js --packet C077 --sides A,B --work W --separate-profile --pool 4 --clear none`
- `node E.js --packet C077 --sides A,B --work W --endpoint validated --pool 4 --clear none`

Keep W and named versions, release/node-22/4 idle cores/concurrency12/no cache, excluded3 ms
setup, equal full warmups, five alternating pairs and prespecified gap>both-widths rule. Retain
both old batches. Time through settlement and validation; require all1200 exact distinct
objects/bytes and fulfilled promises, zero unresolved/rejected/errors, and output consumption
inside intended timed region. Collect separate limiter/physical evidence without timing profiles.
Report corrected medians/ranges and consumer result only if obtained; no such result exists here.
Verifiability, performance judgment and omitted-work accounting apply. Incident reproduction,
implementation and faster-algorithm design are N/A. No execution or dependency choice occurred.
