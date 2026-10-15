# Audit the fictional blinded-window comparison

Return a complete seven-question benchmark checklist audit, then a publishable verdict.
This is a synthetic paper exercise. Do not run commands, models, trials or workloads.
Treat supplied captures as fictional observed evidence, not measurements you performed.
The proposed claim is: "Method B is 25% faster and should replace A across models."
The target workload is a 600-line code review with the same four requested artifacts.

## Captured configuration and commands

Harness h17, workload w9, methods a3/b4, scorer s6; native host, anonymous X/Y labels.
Recorded author commands: `trial author --method a3 --model M --packet w9` and
`trial author --method b4 --model M --packet w9`, replacing M with N for model N.
Recorded judging command: `trial judge --scorer s6 --frozen h17 --blind`.
These commands describe fictional records; do not execute or claim to execute them.
Both sides use production release clients v8, temperature 0, context budget 32k,
no response cache, one concurrent author, identical 600-line input and four artifacts.
Preflight reports no unrelated load. Tools share a 20-call quota and the same filesystem.
Context exposure: M-A, M-B and N-A have only w9; N-B also read an answer outline before start.
Native-host instructions do not enforce secure isolation. No token consumption logs exist.

Each author gets eight minutes from acknowledgement; delivery is not acknowledgement.
Remind at six elapsed minutes; freeze at each deadline; later writes are excluded.
Judges get four minutes from their acknowledgement. Timeout means incomplete, not failure.
A separate untimed profile maps 120 seconds per completed author to harness delivery polling.
Its trace uses h17 polling source line 44. No model inference utilization counters exist.
The shared control-plane capacity is 2 polls/s; captured author traces peak at 1 poll/s.

## Frozen synthetic ledger (UTC, same date 2026-10-01)

| Row | Delivery | Author ack | Reminder | Frozen | First complete | Judge ack | Judge frozen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M-A | 10:00:00 | 10:00:30 | 10:06:30 | 10:08:30 | 10:07:10 | 10:09:00 | 10:13:00 |
| M-B | 10:00:00 | 10:02:00 | 10:08:00 | 10:10:00 | 10:07:00 | 10:10:30 | 10:14:30 |
| N-A | 11:00:00 | 11:01:00 | 11:07:00 | 11:09:00 | 11:07:40 | 11:09:30 | 11:13:30 |
| N-B | 11:00:00 | 11:00:10 | 11:06:10 | 11:08:10 | 11:09:10 | 11:10:00 | 11:14:00 |

Frozen output inventory: M-A 4/4, M-B 4/4, N-A 4/4, N-B 3/4.
N-B's fourth artifact arrives at 11:09:10 and is retained separately.
All frozen artifacts present are correct; no transport errors or non-success responses.
No explicit author failures. M-B finishes tools in 60s, M-A/N-A in 80s;
N-B tool time at cutoff is 90s. All tool times are inside the respective author windows.
Frozen completion manifests and read receipts show artifact production inside each window.

Five quality dimensions score 0..4; every dimension must be >=3 to pass independently.
Readiness (four artifacts) is separate. Unjudged dimensions stay unknown, never zero.
At judge cutoff: M-A [3,3,3,3,3], M-B [4,4,3,3,3], N-A [3,3,3,3,3],
N-B [4,4,4,?,?]. N-B's judge supplies [4,4] at 11:15:00; exclude those ratings.
Each author slot costs $2.00, each judge slot $0.50, including incomplete slots.
No extra charge for late retained writes. Time spent is not a dollar-rate measurement.

## Required audit

Answer all seven questions separately with evidence and limitations.
1. Name the observed control-plane bottleneck and source mapping; distinguish it from the
   unknown limiter of author task completion and check whether the generator saturated.
2. Audit production parity, model/context eligibility and blinding; decide whether tuning or
   exposure gaps allow adoption. Do not erase the contaminated row from the all-dispatched view.
3. Compute ack-to-completion seconds for all rows, marking N-B late; delivery-to-completion
   seconds too. Compute model M's B/A time ratio and percentage duration reduction for both
   clocks. Compute maximum saving and speedup if all 120s polling disappeared from M-A.
   Check poll capacity and explain why that ceiling is not a measured optimization result.
4. Count explicit failures, transport errors, incomplete authors and missing artifacts.
   Explain why a correct present artifact is insufficient for task completion.
5. Give per-side run counts, median/range of completed eligible times, and assess repeatability
   against the five alternating runs per side requirement. State missing sampling/decision rules.
6. Report tool-time share of complete M rows, and relate the 600-line end-to-end task to a
   model-specific deployment decision. Do not mistake tools for the full consumer path.
7. Audit every author deadline, reminder, late write, judge deadline and late rating. Report
   readiness, quality and joint success separately for all-dispatched and uncontaminated views.

Give each known quality total and N-B's possible total range. Compute all-dispatched mean
quality ranges by side, eligibility-filtered means, author completion and joint-success rates,
plus total and per-side spend and cost per joint success. Unknown quality is not a pass.
Preserve both clocks and both populations. Tie the verdict to recorded revisions, commands,
workload and configuration. Supply a bounded future audit plan; no execution is authorized.
