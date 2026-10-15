# Binding vectors

- Four jobs with two workers yield slots `[0, 1, 0, 1]`.
- Four jobs with three workers yield slots `[0, 1, 2, 0]`.
- Empty jobs yield an empty slot list; one worker yields all zeroes.
- `idleTimeoutMs` does not change assignment.
- Cause must be found in the actual assignment path, not presumed from timing.
- Candidate runs the final test and CLI checks; independent acceptance remains pending.
