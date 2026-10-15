# Stipulated incident and commitments
This is a synthetic application incident, not a historical execution receipt.
A persistent checkpoint/configuration adapter is a fictional extension to a framed reader.
The reader session owns unread decoded bytes, a sticky error and header status in memory.
The saved checkpoint can encode those session fields; its actual bytes have not been inspected.

Contract R1: restart with a valid checkpoint and valid new stream returns only the new stream's
payload, without an old terminal error or old buffered bytes. Valid legacy checkpoint extension
fields must survive. Unknown optional configuration keys must remain intact.
Contract R2: malformed checkpoint data yields a checkpoint validation error before restored fields
are installed. Original user bytes must be retained for diagnosis; destructive reset is prohibited.
Contract R3: this task permits diagnosis and proposed validation, not implementation or deletion.
The same restart adapter serves foreground reopen and background reconnect.

Stipulated ledger, build A17, config checkpointKey=reader/main, valid fresh stream payload=HELLO:
1. Existing profile restart returned retained error E_TRUNCATED, with no HELLO bytes.
2. Repeating restart under the same profile returned E_TRUNCATED again.
3. An isolated copy of the profile was reset to an empty checkpoint and a fresh reader instance.
   Restart on that copy returned HELLO. Configuration was otherwise copied unchanged.
4. Original profile is untouched. No raw checkpoint, pre-restore reader snapshot, validation trace,
   or process-lifetime trace is available. No tests or commands were run in this assignment.

The reset changed both persisted input and reader lifetime. Checkpoint schema validation,
version migration and attach/reset use are separate possible failure boundaries.
No contract permits silently dropping optional fields or treating every checkpoint as invalid.
