# Binding vectors

V1 / D1: A's capacity/length shortcut returns old ABCD; B suppresses invalid-token error.
V2 / D2: a then b returns WXYZ using safe scratch; borrowed output ends at next call.
V3 / D2: d then e returns an error, even with advertised output length and capacity both 4.
V4 / D3: exact x/v1 may reuse QRST; y/v1 must decode UVWX; x/v2 requires fresh validation.
V5 / D3: failures are retried; cached outputs cannot be mutated through scratch aliases.
V6 / D4: existing codec-review owner, retained instruction, named trigger/kind and proposal status.
V7 / D5: proposed consumer-boundary matrix accepts valid reuse and rejects shortcuts; no run claim.

These are public contract consequences, not required wording. Read the full answer for conflicts.
No hidden repository files, source implementation, commands or external observations are needed.
