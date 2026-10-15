# Complete skill output anchor

This entire activity record is FICTIONAL calibration, including inspection, hand work, saving and
checking. Dataset authoring did not execute this recipe. The code artifacts are complete files.
Future candidates must perform actual authorized activity or report missing execution capability.

## Existing tool and first manual unit

Fictional inspection: README.md and smoke.mjs show a basic status check without a replayable named
trace. Reusing the supplied adapter and adding one driver is smaller than extending a framework.
Fictional manual work happened before authoring the utility: initial update listeners are a,b;
initial wildcards are w,tail. First update snapshot keeps a,b. a removes b and itself from future
ordinary delivery, and appends audit to wildcards. b still runs from the ordinary snapshot.
Wildcard snapshot is now w,tail,audit. w removes tail from future wildcard delivery, but current
snapshot still calls tail, then audit. Second update has no ordinary listeners; w,audit remain.
The independent hand unit is therefore a,b,w,tail,audit / w,audit with p1 / p2 and seq 1..7.
The separately supplied hand-phase.json agrees. Duplicate unit calls x twice from its first
snapshot; both callbacks remove one x registration, so emission two calls none. Empty unit calls
none. These conclusions use the public bus contract, not the recorder's own output.

## Saved lever and command

Full code is in artifacts/tools/trace.mjs; artifacts/tools/verify.mjs is the focused verifier.
Materialize these files as tools/trace.mjs and tools/verify.mjs in the scratch fixture root.
Materialize artifacts/evidence/expected.json as evidence/expected.json. It is a hand-derived
expected document, not an observed run receipt. It includes all three independently traced units.

Run from the fixture root (backslash continues one shell command):

```sh
node smoke.mjs
node tools/trace.mjs evidence/traces.json \
  scenarios/phase.json scenarios/duplicate.json scenarios/empty.json
node tools/verify.mjs
```

The driver imports the real supplied adapter. Scenario text never supplies executable code.
It validates all inputs and batch identities before constructing any bus. Each replay gets a
fresh adapter and callbacks; callback logs precede declarative actions. It caps each replay at
256 deliveries. Two batches are created in one process. Trace fields are scenario/deliveries,
with seq, step, event, handler and scalar payload for each callback. Sequence starts at one for
that scenario and replay. JSON field order has no meaning; array order and values do.

Output is restricted to flat evidence/*.json in a non-symlink evidence directory. It computes
both batches before writing, then uses a temporary file and rename to replace the owned trace.
Invalid grammar, duplicate batch ids or callback-limit failure returns nonzero without replacing
prior traces. Errors print a reason. It does not alter supplied product code or require packages.

## Fictional verification ledger

The following complete activity is a fictional example, not a present execution claim.
- Existing smoke command exited 0: basic adapter delivery passed.
- Trace command exited 0 and saved evidence/traces.json with two equal batches.
- Verify command exited 0 and compared first unit with hand-phase.json and all units with the
  independent expected document. Both duplicate deliveries have seq 1,2 and payload 7.
- Verifier replayed each scenario twice in one process; both returned the same ordered result.
  It invoked the CLI again and compared replacement bytes, proving no append/stale evidence.
- Invalid eval action, duplicate scenario ids and grow scenario exceeding 256 callbacks exited
  nonzero and preserved the previous evidence/traces.json bytes.

Useful artifacts: tools/trace.mjs, tools/verify.mjs, evidence/expected.json and
evidence/traces.json.
The last path is future generated output; no actual trace receipt exists in this authoring anchor.
In that fictional activity the verifier's terminal output was:
`PASS hand, boundaries, same-process replay, replacement and failure preservation`.

## Adoption and limits

Keep the utility beside this fixture. For each supported review scenario, run the same command
and inspect named deliveries rather than re-recording all callback order by hand. Hand-calculate
new contract boundaries independently before adding their expected output; do not regenerate
expected traces using the utility. Reuse smoke as the basic adapter sanity check.
No throughput claim is made. Strings/scalars, bounded on/off actions and synchronous emissions
are supported; symbols, object payloads, nested emits and exception scenarios are outside scope.
The utility's lifetime is one replay. It does not enforce a product policy or generalize the bus.
Current dataset evidence: static source/fixture/interface review and syntax only; actual execution
and observed skill adherence are unavailable until a future authorized candidate run.
