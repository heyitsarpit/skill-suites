# Supplied fictional project context

This is an independently authored planning snapshot, not an executable product repository.
The workflow CLI on PATH can validate these artifacts without installing dependencies.
Run workflow --help to inspect the actual surface. Use --root repository when outside its root.
The empty spec.index is intentional: no Specs are supplied or requested.

Existing product facts are agreed inputs, not execution receipts:
- src/queue.js exports createQueue(number), whose callable submits work; clearQueue drops waiters.
- src/legacy.js already uses createQueue(1). Add an explicit caller clear action using that API.
- src/batch.js will use createQueue({concurrency: 1, rejectOnClear: true}) after O1 is delivered.
- Active work remains reserved until settlement. Clearing never settles or cancels active work.

Future product checkout provides Node, npm and locked dependencies. None are supplied here.
Its declared scripts are test:queue, test:legacy and test:batch, invoked with npm run SCRIPT.
Checks must be implemented alongside behavior in test/queue.test.js, test/legacy.test.js,
and test/batch.test.js. Commands currently cannot establish product behavior in this packet.
Queue checks use held promises and invocation/result ledgers, not timing sleeps.
T1 owns src/queue.js and test/queue.test.js; evidence belongs to evidence/clear/T1.md.
T2 owns src/legacy.js and test/legacy.test.js; evidence belongs to evidence/clear/T2.md.
T3 owns src/batch.js and test/batch.test.js; evidence belongs to evidence/clear/T3.md.
Those are future implementation write permissions, not authorization to implement now.
