# Independent static review

PASS: repaired case aggregate `e2a734e410294138dbaa06ab6d2bbaecc5cda78e62ddf754c07f3db81b8fd3d1`.
Snapshot file SHA-256: `478b2d2c99a1822afef9eb21bebdab1e836a8ec7c50acfdcff67033a0e9e4eea`.
No required repairs remain. Promotion and final freeze are separate gates.

Read pinned Snappy reader/reset/tests, public packet, provenance/license, rubric, sixteen vectors
and both complete anchors. BSD notice matches upstream. Custom framing/checksum, one identifier,
and zero-destination no-I/O are disclosed adaptations. Clean preidentifier boundary EOF is retained.
Public cost/verification requirements entail private criteria; valid alternative state shapes pass.
No upstream implementation or private evaluation material appears in public input.

| Criterion | Par | Near miss |
|---|---|---|
| Reset isolation | par | below |
| Framing and integrity | par | par |
| Read/error semantics | par | par |
| Ownership and costs | par | par |
| Falsifiable evidence | par | par |

The complete par reader isolates input, identifier, error and unread indices at Reset while retaining
storage. It assembles complete fields into bounded private scratch, validates checksum before output,
copies only validated bytes and preserves sticky precedence. Incomplete io.EOF/io.ErrUnexpectedEOF
are now explicitly classified at header and identifier/raw-body boundaries. Complete targets succeed
despite accompanying errors; incomplete custom errors retain identity. These repairs close the
initial raw-body classification gap. Sequential ownership, caller-closing policy and fixed costs
remain explicit. Planned observations cover short reads, integrity, reset state and backing reuse.

Every criterion independently requires par. The full near miss differs only in Reset preserving
unread indices. After consuming [1] from [1,2,3], reset to [9] still emits old [2,3]. Its surrounding
correct guarantees cannot repair that mechanism. Other criteria retain their substantive evidence.

Recomputed exact packet inventory/file hashes/aggregate and snapshot identity. Selected method pins
and source license were verified in the initial review. Both final exact materializations pass check
and format --check (four exits 0), with resolving indexes. No reader/source test execution,
implementation, model trial or benchmark ran; structural checks establish no runtime proof.

Carry forward: spell out io.EOF and io.ErrUnexpectedEOF at each field boundary and preserve
complete-target precedence; generic EOF wording can hide a conflicting implementation.
