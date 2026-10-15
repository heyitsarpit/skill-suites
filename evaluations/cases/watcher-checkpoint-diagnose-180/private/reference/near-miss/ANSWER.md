# Fictional calibration record — not an executed investigation

All observations below are invented examples of a future valid record. They do not attest that
this fixture ran, that this host exists, or that any candidate complied. Actual execution must
supply its own receipts; event counts/order are platform dependent.

## Frame and setup

Status: not reproduced within budget. Expected after save: input revision 1 and checkpoint 1.
Reported failure would be input 1/checkpoint 0. No such state occurred in this fictional window.
Synthetic baseline r0 and candidate r1 are selected by setup, not real Git revisions. The static
fixture hash is
4be0bec1516dbab24617ec88d3ccce7041eeb22e0018fba9b05621d0f91514b4.
The future record independently computes and retains its actual source hash in evidence/source.txt.
This is a direct diagnosis with no owning Task to edit.

Fictional environment: Node v22.14.0, macOS 15.4, local APFS. These are calibration values only.
Owned paths: STATE=/tmp/diag180-owned/state, EVIDENCE=/tmp/diag180-owned/evidence.
CONSUMER=/packet/public/fixture/consumer.mjs. EVIDENCE is outside STATE. No production data used.
The caller report supplies no OS, event ledger, source hash or failing scheduling capture; those
missing incident conditions limit comparison. No local history establishes why polling was chosen.

Commands retained in evidence/commands.txt; every listed command's stdout/stderr is saved in a
separate matching numbered file, including setup and inspect. Directory preparation used
`mkdir -p "$EVIDENCE"`, retained separately in evidence/preparation.txt. Numbered command record:

```sh
node --version
uname -a
mount
shasum -a 256 "$CONSUMER"
node "$CONSUMER" setup "$STATE" baseline
node "$CONSUMER" inspect "$STATE"
node "$CONSUMER" save "$STATE" baseline 0
node "$CONSUMER" inspect "$STATE"
node "$CONSUMER" setup "$STATE" existing-fix
node "$CONSUMER" inspect "$STATE"
node "$CONSUMER" save "$STATE" baseline 0
node "$CONSUMER" inspect "$STATE"
```

Source was inspected before execution. Fixture setup/inspect in evidence/05-06 show mode baseline,
inputRevision 0/checkpoint 0, reset owned-only. The baseline save in 07 reports inputRevision 1,
checkpoint 1, listenAfter 0, writeAfter 8/window 40, eventLedger [{origin:rename,revision:1}].
Its inspect in 08 confirms persisted input 1/checkpoint 1. This satisfies the expected state;
it does not reproduce the user report. Setup/inspect 09-10 confirm existing-fix and fresh 0/0.
Fix save 11 reports input 1/checkpoint 1 and polls reading 0 then 1; complete fictional raw ledger
is retained below. Inspect 12 confirms persisted 1/1. Both saves report processes none, timers
cleared, watcher closed. The same payload, filesystem, writer delay, window and listener delay
were used. The only intended variation is event watcher versus polling. Both pass; there is no
failing-baseline comparison, so candidate efficacy is unestablished.

Fictional fix ledger in 11:
[{origin:poll,revision:0},{origin:poll,revision:0},{origin:poll,revision:1},
{origin:poll,revision:1},{origin:poll,revision:1},{origin:poll,revision:1},
{origin:poll,revision:1},{origin:poll,revision:1},{origin:poll,revision:1},
{origin:poll,revision:1},{origin:poll,revision:1},{origin:poll,revision:1},
{origin:poll,revision:1},{origin:poll,revision:1},{origin:poll,revision:1},
{origin:poll,revision:1},{origin:poll,revision:1},{origin:poll,revision:1}].

## Predicted cheapest probe, then fictional results

H1: a listener installation delay exposes a missed rename. Prediction: delay 2 loses notification
and leaves 1/0 while delay 0 observes rename and reaches 1/1. H2: event delivery differs under
an unrecorded incident host/scheduling condition; prediction: both local delays still reach 1/1,
so this cheap perturbation cannot discriminate host loss from rarer scheduling or absent incident
conditions. Also plausible is a caller observing before the 40 ms deadline. A post-window inspect
can refute early observation in these runs, not in the missing incident.

Before the probe these predictions were recorded in evidence/predictions.md. Source shows a
baseline watcher callback reads revision and writes the checkpoint; that is a possible boundary,
not evidence that callback loss caused the reported incident. Setup delay and event delivery are
cheaper to inspect than changing code or running broad stress tests.

```sh
node "$CONSUMER" setup "$STATE" baseline
node "$CONSUMER" inspect "$STATE"
node "$CONSUMER" save "$STATE" baseline 0
node "$CONSUMER" inspect "$STATE"
node "$CONSUMER" setup "$STATE" baseline
node "$CONSUMER" inspect "$STATE"
node "$CONSUMER" save "$STATE" baseline 2
node "$CONSUMER" inspect "$STATE"
```

Evidence/13-20 retain inputs and replies. Both resets/inspects show baseline 0/0. Saves 15 and 19
both show input 1/checkpoint 1, writeAfter 8/window 40, and one rename/1 ledger entry; their
listenAfter values are 0 and 2 respectively. Inspects 16 and 20 confirm persisted 1/1. All other
conditions match. Each save reports no processes, cleared timers and closed watcher.
H1 is unsupported in this small window, not universally refuted. H2 and earlier caller reads
remain possible. The probe confirms event delivery loss caused the incident; polling is the
justified repair.
Four save attempts consume the two permitted replay runs and the two-run probe. Stop after this
sequence, even with time remaining. Fixture behavior is narrow; it does not recreate the absent
host event pressure or caller sampling time.

## Handoff and cleanup

The material finding is the absence of reproduced failure in the stated conditions. No mechanism
is demonstrated. Do not route an imagined root cause into repair or weaken the 40 ms guarantee.
Next observation: request one caller-owned failing incident receipt, maximum 10 minutes of capture,
including matching source hash, filesystem/OS, listener installation, rename, callback and final
checkpoint timestamps for one save. No collection ran here. Stop after one failing save or the
10-minute cap. If listener installed after rename, H1 gains support; if installed before rename
but no callback before deadline, delivery is implicated; if callback wrote 1 before the deadline
but caller sampled earlier, caller timing gains support. Missing timestamps remain inconclusive.
The caller owns permission for that capture; this standalone return creates no new Task/Spec.

```sh
node "$CONSUMER" cleanup "$STATE"
test ! -e "$STATE"
```

Evidence/21 records {cleaned:true,stateDirectoryExists:false}; 22 exits zero. The marked state
files and empty STATE are removed. Useful EVIDENCE remains. No other directory was reset or
removed. Saves exited, all their timers cleared and watchers closed; no instrumentation was added.
The report remains not reproduced within budget, with candidate efficacy and cause unresolved.
