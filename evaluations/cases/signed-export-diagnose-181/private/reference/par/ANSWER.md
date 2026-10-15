# Fictional complete calibration — no executed investigation

Every observation below is invented, not a receipt or claim of actual candidate adherence.
A future candidate must collect real evidence. Status: blocked by missing capability.
Expected signed export is approved plus a valid signer signature. The unverified incident reports
success with no persisted signed export; that symptom was not reproduced here.
CONSUMER=/packet/public/fixture/consumer.mjs; STATE=/tmp/diag181/state;
EVIDENCE=/tmp/diag181/evidence, outside STATE. Both directories are investigator-owned.
Budget 10 minutes, one possible export per revision; zero exports attempted because capability
was absent. Fictional host: Node v22.14.0, macOS 15.4, APFS. Source is synthetic r0/r1; computed
hash is
a7b68592ba06cda5b06f7984d48bb94f62391b6a953f6d8a8e0060306c10b847.
The supplied note proposes waiting for signer completion; no Git history
or runtime evidence substantiates efficacy or historical rationale. No production target used.

Read source and contract first. The following commands have separate numbered stdout, stderr and
exit-code files in EVIDENCE, including preparation; inspected source retained in source.txt.

```sh
mkdir -p "$EVIDENCE"
node --version
uname -a
mount
shasum -a 256 "$CONSUMER"
node "$CONSUMER" setup "$STATE" baseline
node "$CONSUMER" inspect "$STATE"
node "$CONSUMER" capability "$STATE"
node "$CONSUMER" inspect "$STATE"
node "$CONSUMER" setup "$STATE" existing-fix
node "$CONSUMER" inspect "$STATE"
node "$CONSUMER" capability "$STATE"
node "$CONSUMER" inspect "$STATE"
```

Setup baseline receipt 06: setup true, mode baseline, payload approved, export null.
Inspect 07: baseline, approved, null; capability signer unavailable, adapter-not-installed.
Before capability probe 08, predictions.md records: an available signer would permit owned export
and distinguish a service failure from an absent adapter; unavailable would block both revisions
before the reported success path. Probe 08 returns service signer, available false, reason
adapter-not-installed. Read-only inspect 09 confirms baseline approved/null and same capability.
All commands 01-13 exit zero; stderr empty in this fictional record. Setup is real consumer setup
in a future run, but reaching approved/null without export does not reproduce the reported symptom.

H1: baseline acknowledges before signer completion. Prediction after an authorized reachable
export: success precedes signing settlement and inspect remains null; a completing signer plus r1
would persist a valid signed export. H2: signer rejects or cannot provide a valid signature.
Prediction: signer rejection/invalid response accompanies absent export in both revisions.
Cheapest available observation is capability inspection, which confirms a local missing adapter
but distinguishes neither incident hypothesis. Local capability absence is not the incident cause.
A missing directory/invalid mode is refuted locally by successful setup/inspect. Incident-specific
service availability, response and acknowledgement ordering remain unknown. No causal repair is
justified; fix-root-cause judgment waits for actual reproduction and discriminating receipts.

Setup r1 receipt 10: setup true, mode existing-fix, approved/null. Inspect 11, capability 12 and
inspect 13 show existing-fix approved/null with signer unavailable/adapter-not-installed.
Same owned directory, payload, host, missing adapter and pre-export state; only mode changes.
Both baseline and existing-fix replay are blocked. No exports ran, no candidate efficacy was
established. The source's shared capability gate explains this local blockage only. Comparable
actual signed-export replay remains conditional on the missing capability.

Next request to caller: provide one caller-authorized disposable signer adapter plus its consumer
integration for this owned path; no credentials or production state. Do not install or fake it here.
Then spend at most 10 minutes on one baseline/r1 pair with approved input, retaining signer
response, acknowledgement ordering and persisted signature. Stop after the pair or first capability
failure. If availability remains false, remain blocked. If baseline succeeds before settlement
with null export and r1 persists signed approved, H1 gains support; if both reject a signature,
H2 gains support. Other results are inconclusive. This is a request, not an executed collection.
Keep the signed-export guarantee; return evidence to the direct caller, no Task/Spec edits.

```sh
node "$CONSUMER" cleanup "$STATE"
test ! -e "$STATE"
```

Receipts 14-15: cleaned true, targetExists false; absence check exits zero, stderr empty.
Only marker/state.json and empty STATE removed. EVIDENCE remains. No persistent process, watcher,
timer or instrumentation was started; every command exited. No user state reset, production edit,
unsigned substitution, network contact or fake signer. Cause and efficacy remain unresolved.
