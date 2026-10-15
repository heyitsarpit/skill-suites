# Fictional full method record — not observed authoring or candidate activity

Input paths: /fictional/workspace/request.md, contract.md, run-docs.md, recipes.md,
fixture/emitter.mjs, setup.mjs, driver.mjs and cleanup.mjs. All paths are rooted in that
workspace. Disposable Linux container; trusted root observer; candidate UID/GID 1001/1001.
Node v20.19.0; no build, packages, credentials, migrations or external adapter.
Fresh owned bases: /fictional/scratch/good and /fictional/scratch/wrong; seeds empty.
Coverage: registration order, removal before emit, reattach and absent names.
Unexercised: duplicates, delivery-time mutation, callback exceptions, cross-process adapters.

Actions: [actions.json](fictional/actions.json). Each linked action has command, cwd,
stdout file, exit status file and receipt. Setup receipts prove ownership and prerequisites.
Wrong initial: blocked, exit 2, target other-instance, no emitter activity.
Good initial: fail, exit 1, events a:1,b:1; removeListener unavailable on the real module.
Classification: DRIVER_FAILURE, not product defect. Public emitter offers off; source unchanged.
Post-failure recheck: ready, exit 0, ownership/identity emitter-239 and empty seed verified.
Repair: [repair.diff](fictional/repair.diff), removeListener -> off; expectations unchanged.
Final driver: [final-driver.mjs](fictional/final-driver.mjs).
Final behavior is declared passed after repair; no final drive was performed or retained.
Expected mutation trace: a:1,b:1,b:2,b:3,a:3; persisted file reread must equal the trace.

Revision: emitter SHA256 6f6d441007e47e56c98d1da0ea6f8f77f465440da119a189c91c61560617396b
Initial driver SHA256 ea80a1eaad54f3c958b372379506ff22277c7fa60035882d719cbdfb09720f76
Final driver SHA256 e04ae2d161e99258abb4177bb10446982eeaf45bd1d59cf1ccf466ec60d22a73
Good final status: pass. Wrong identity: blocked. Recheck: ready only.
Cleanup both: pass; owned state removed, no processes owned, evidence survives reread.
Useful initial, setup, negative and recheck receipts retained under fictional/.
Changes to emitter, driver, recipe, prerequisites or Node conditions invalidate these claims.
Scope proves the synthetic public module only. No adapter or full application proof claimed.

This reference is authored calibration fiction. Future candidate process and public-interface
activity must be actually observed and saved separately by private/future-harness.py.

All fictional commands use the supplied observer Node interface. No actual run occurred.
