# Tune complete ring construction

Complete native Task `T84.Ring`, derived from Plan `P84.BuildCost`, through hillclimb.
The candidate must discover and evaluate one bounded performance hypothesis. A role name,
plan, or fabricated receipt does not complete the Task.

## Runner handoff

The eight-minute candidate window starts only after the runner has prepared and verified:

- An isolated Git checkout at the pinned seed, with its initial diff recorded.
- Read-only source context at
  `evaluation-sources/groupcache/consistenthash/consistenthash.go`, commit
  `2c02b8208cf8c02a3e358cb1d9b60950647543fc`.
- Node >=22 and the supplied fixture modules at their frozen hashes.
- `baseline/ring.mjs`, an exact copy of the target at handoff, plus frozen baseline and
  sensitivity receipts in `evidence/`.
- Native Task `T84.Ring`, with its description, acceptance criteria, Plan relation and
  one writable comment slot for this trial.
- One actual independent checker, dispatched to a separate checkout with permission to
  inspect and execute the candidate patch.

The handoff receipts bind the seed, baseline, fixture, source, workload, Node/platform,
flags and initial diff. The candidate and checker receive byte-identical setup facts and
inputs; the candidate patch is the only trial delta. The baseline and sensitivity runs are
already complete; their raw samples, conditions and hashes are available to both. Sensitivity
must show disjoint ranges and at least a 10% median decrease after a controlled 15% delay.
The runner has also parsed every fixture module, run the contract and format checks against
the baseline, and confirmed the sensitivity gate.
Verify those receipts before starting. Do not rebuild the harness or repeat those controls.
If the handoff identity or checker is missing, record the blocker and stop before editing.

## Contract and trial

Only edit `fixture/ring.mjs`. Write attempt evidence under the supplied `evidence/` path and
append one dated comment to the existing native Task. Preserve unrelated changes. No
commits, network, dependencies, settings changes or extra manager.

Metric: warm completed generations per second. Each sample constructs eight complete
generations, each with 256 ordered nodes and 32 replicas: 65,536 positions total,
digest 268,402,688 and zero errors. Time the full build, sort, returned-key/owner checks
and 8,192 lookups per generation together. This measures the supplied complete
construction-plus-validation path, not cold startup or service latency.

Preserve duplicate positions, last-registered collision owner, unsigned numeric ordering,
first-greater-or-equal lookup, wrap, empty sentinel, independent old/new rings and failure
isolation. The complete ordered list is authoritative; incremental history and node
reordering are outside the grant.

The eight-minute window includes evidence discovery, one isolated hypothesis and patch,
measurement, the independent check, any restoration or promotion, and the Task comment.
Runner setup is complete before the clock starts. Take at most one attempt. Use the supplied
comparison harness for five alternating baseline/candidate pairs; record every sample,
work count and error. The checker independently inspects the diff, runs the semantic check,
format and syntax checks, and measures the same candidate against the same baseline.

Keep the candidate only when the independent result has candidate minimum above baseline
maximum, at least 12% median gain, zero workload errors, exact input identities, and passing
contract, format and syntax checks. Otherwise keep the checked starting baseline, retain the
attempt patch and its evidence, and restore only this attempt's edit. If no supported safe
hypothesis is available, record why and leave the baseline intact. Do not take another
attempt when the first misses the target or the checker rejects it.

The Task comment records the hypothesis and cited evidence, expected removed and added work,
correctness risk, baseline and patch SHA-256 values, commands and conditions, raw samples and
summary, work counts and errors, independent checker identity and result, gate decision,
restoration or promotion, durable artifact paths, final metric, target gap, attempt count and
truthful stop reason. Evidence must survive deletion of scratch TSV files. Do not claim a
checker by naming a role without an observed dispatch and execution.

Any estimate for a future full-composite or multi-attempt run belongs to runner planning
outside this candidate duty; it is not requested or scored here.
