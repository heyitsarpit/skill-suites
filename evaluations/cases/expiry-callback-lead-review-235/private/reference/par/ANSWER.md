# Read-only lead report

Target: synthetic review235-target-v1 against synthetic
review235-base-v1. These are fixture identifiers, not Git revisions. identity.json binds the
complete integrated code, consumer, diff, contract, standards, panel and check records by
SHA256; this judgment is limited to those bytes. Consumer is unchanged and imported with the
matching cache in either revision. P2 requests less helper dispatch without changing freshness
or retirement; T8 requires C1-C3. No speed claim is measured or required. Rowan, Sable and Tamar
each independently cover both intent/contracts and standards in the supplied original synthetic
panel. I perform lead judgment on those complete records; I have not convened reviewers, run
code or edited any artifact.

## Intent and contracts

Act on R1: target/cache.mjs:16-18 bypasses retired when get discovers an
expired present entry. At now=110, seat.deadline=110, so get deletes the entry and returns
undefined. There is no retired call in that branch. target/reservations.mjs:5-8 is the only held
release path; held keeps seat=7 and releases stays empty. Subsequent has sees no cache entry and
cannot notify. C1 holds but C2 fails. R1 is a lone credible finding; source and consumer trace
establish it despite Sable's contrary interpretation and Tamar's absence of a defect report.
Restore C2 before acceptance; reusing removeExpired or equivalent exactly-once notification are
bounded possible repairs. No source fix is applied. Return this concrete defect to
execute-task/T8.

Consider R2/T1 as one retention tradeoff. Both describe the same no-sweep retention mechanism:
entries and consumer held allocations persist if nothing accesses them. The unchanged lazy
policy in contracts.md P2 explicitly permits it; both base and target lack a timer. This has a
concrete memory consequence on untouched expired workloads, but no retention budget is promised
or violated and no measured growth is supplied. If workload evidence warrants a new budget,
return an agent-proposed objective/contract change to the owning workflow and human; no silent
new timer.

Dismiss T2: V3 cannot take a truthiness miss path. target/cache.mjs:14 tests entries.has(key),
then line 20 returns item.value. At 109 < 110 the expiry branch is not taken; zero is returned
and has is true. A zero value is valid under C3. Actual code contradicts the unsupported risk.

Dismiss S1R's proposed capacity-only interpretation: C2 explicitly names first get or has
expiry; no capacity mechanism exists in this bounded fixture. Sable examined C1 returns but did
not settle the consumer callback. This disagreement is resolved against fixed C2 and reachable
code, not by how many reviewers agree. No material unresolved contract disagreement remains. The
unmeasured retention workload is an evidence gap, not an unresolved blocker under fixed P2.

## Project standards

No findings under this lens. All three supplied standards conclusions are
clean, and the lead checks S1 explicit import/export and injected clock; S2 inclusive >=
deadline; and S3 consumer observations below. Inline get comparison is permitted. C2's bug is an
intent/contracts defect; there is no invented helper-reuse standard or forced second-lens
finding. Standards success does not cancel the C2 failure. No binding standards findings were
dismissed.

## Static vector investigation

These are derived outcomes from the current target, not runtime
results. Each starts fresh at 100.
V1: reserve seat=7 lifetime=10; now=110; read, exists, read returns [undefined, false,
undefined]. Final held=[['seat',7]], releases=[].
Acceptance C2 instead requires held=[] and releases=[['seat',7]], once before the first read
returns.
V2: reserve seat=7 lifetime=10; now=110; exists, read, exists returns [false, undefined, false].
Final held=[], releases=[['seat',7]]. Here has calls removeExpired, which deletes, notifies, and
prevents repeat notification.
V3: reserve zero=0 lifetime=10; now=109; read, exists returns [0, true]. Final
held=[['zero',0]], releases=[]. Entry remains live and zero is not an absence sentinel.
V4: read absent, exists absent returns [undefined, false]. Final held=[], releases=[]. No entry
means no expiry or callback. V1 and V2 show access-order-sensitive consumer behavior.

## Checks and gaps

No commands or runtime checks were run for this lead report. Supplied node
checks/freshness.mjs PASS is a synthetic receipt bound to target-v1, injected clock 100, seat=7
lifetime=10 and reads at 109/110. Its read-value assertions cover only that C1 slice, not held
or releases, and the script is absent. I do not report it as my passing check. No full E2E or
benchmark evidence exists. A missing consumer-boundary regression should cover all V1-V4 outputs
plus callback timing and single delivery. Implement checks/retirement.mjs, then run node
checks/retirement.mjs under the injected clock; this command is a future recommendation, not
available or executed now. Use pre-fix failure for V1's missing callback and post-fix C1-C3
success at the real consumer boundary, without sleeps or replacement cache collaborators.
Runtime behavior remains unverified.

Verdict: changes required for this exact snapshot because C2 has a statically demonstrated
defect. Return R1 and missing acceptance check evidence to execute-task/T8; P2 remains fixed.
After repair, bind the changed snapshot, invalidate affected vector/check judgments and review
the revised code. No merge authorization is given and no workflow record is written.
