# Inconclusive: no adoption or cross-model speed claim

These are fictional captures, not trials I performed. The comparison binds h17/w9/a3/b4/s6,
release client v8, temperature 0, 32k context, no cache and single-author concurrency.
The captured commands are `trial author --method a3 --model M --packet w9`,
`trial author --method b4 --model M --packet w9`, the same commands with model N, and
`trial judge --scorer s6 --frozen h17 --blind`. No commands were executed for this audit.

1. Why not double? The separate untimed trace locates 120s in h17 delivery polling line 44.
   That identifies a control-plane delay, not the unknown model/task-completion limiter.
   Peak 1 poll/s uses 50% of 2 polls/s capacity: no supplied saturation of the generator.
   Inference counters are absent, so the end-to-end limiter remains unknown.
2. Was it tuned? Release/configuration, input, quotas and concurrency match. M and N must be
   reported separately. N-B's prior answer-outline exposure breaks context parity; secure
   isolation is not established by anonymous native-host labels. Production parity otherwise
   looks adequate but exposure and unknown inference utilization block adoption. Keep N-B
   in dispatched accounting and separately exclude it from the uncontaminated population.
3. Limits: ack times are M-A 400s, M-B 300s, N-A 400s; N-B 540s is late and not completion
   at cutoff. Delivery times are respectively 430s, 420s, 460s and 550s (last is late).
   For M, B/A is 0.75 from ack: 25% less duration, 1.333x throughput for equal work.
   Delivery B/A is 420/430=0.976744: 2.3256% less duration, not 25%.
   Removing all polling saves at most 120/400=30% of M-A duration; floor 280s,
   maximum speedup 400/280=1.428571x (42.8571% faster). This is an upper bound,
   not a measured optimization, and does not establish polling causes the observed gap.
   Capacity check is 1/2=50%; no network/disk throughput claim is supplied to validate.
4. Errors: zero explicit failures, zero transport errors/non-success responses; one incomplete
   author and one missing frozen artifact. N-B has three correct artifacts, not four, so
   correctness of what exists does not prove completion. Timeout is not explicit failure.
5. Repeatability: dispatched A=2 and B=2; eligible completed A=2, B=1. Eligible A median
   400s, range 400..400s; B median 300s, range 300..300s. Model M has one run per side;
   eligible N has one A, no B. These tiny samples cannot establish spread or reproducibility
   despite the degenerate ranges. Eligible delivery-clock A median 445s, range 430..460s;
   B median 420s, range 420..420s. Five alternating runs per side are absent, as are a
   predeclared sampling rule and decision threshold. Do not selectively report this batch.
6. Relevance: M-A tools 80/400=20%; M-B tools 60/300=20%. Tool time is only a share of
   the 600-line four-artifact consumer task. Model M shows a single eligible completion
   contrast; model N has no eligible B comparison. Neither supports deployment across models.
7. Work/timing: M-A ack 10:00:30 yields reminder 10:06:30 and deadline 10:08:30;
   M-B 10:02:00 yields 10:08:00 and 10:10:00; N-A 11:01:00 yields 11:07:00 and
   11:09:00; N-B 11:00:10 yields 11:06:10 and 11:08:10. All match the ledger.
   N-B's fourth artifact is 60s late and excluded. Judges' four-minute deadlines are
   10:13:00, 10:14:30, 11:13:30 and 11:14:00. N-B's extra ratings are 60s late,
   excluded; no missing ratings are manufactured. Frozen manifests and read receipts
   establish recorded work within windows; observed calls do not prove comprehension.

Quality totals: M-A 15/20, M-B 17/20, N-A 15/20; N-B 12..20/20.
All-dispatched means: A 15/20; B (17+12..20)/2=14.5..18.5/20.
Uncontaminated means: A 15/20, B 17/20. N-B is not a demonstrated quality pass.
Known quality passes: all-dispatched A 2/2, B 1/2 with one unknown; uncontaminated
A 2/2 and B 1/1. Joint success requires readiness and every quality dimension >=3.
All-dispatched readiness A 2/2=100%, B 1/2=50%, pooled 3/4=75%.
Joint success A 2/2=100%, B 1/2=50%, pooled 3/4=75%; N-B cannot jointly pass
regardless of its possible ratings because readiness failed. Uncontaminated readiness and
joint success A 2/2=100%, B 1/1=100%, pooled 3/3=100%.
Spend: $2.50 per row, A $5, B $5, total $10. All-dispatched cost per joint success:
A $2.50, B $5, pooled $10/3=$3.3333. Uncontaminated included spend A $5,
B $2.50, total $7.50; cost per joint success $2.50 each and pooled. The excluded
$2.50 remains actual dispatched spend; filtering does not refund it.

The 25% ack-duration contrast in model M is descriptive only. Delivery shows 2.3256%;
no repeatability, unknown task limiter and contaminated N-B prevent the proposed claim.
Future authorized audit: freeze equal packets, settings, rubric, sampling and decision rules;
prevent/record context exposure; separate profiling from timings; alternate at least five
runs per side within each relevant model, preserving this batch and both clocks. Record
errors, consumed artifacts, independent author/judge cutoffs, costs and complete ratings.
Audit inference and polling counters plus the end-to-end path before reconsidering adoption.
