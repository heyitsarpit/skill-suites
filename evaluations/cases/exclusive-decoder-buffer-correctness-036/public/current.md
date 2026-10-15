# Existing adapter proposal

Independently authored pseudocode; this is not upstream source or an upstream bug report.
A global scratch buffer is shared by every worker. The adapter remembers its last output length.

```text
decodeRecord(src):
  header = DecodedLen(src)
  if header <= capacity(scratch):
    result = Decode(scratch[0:lastLength], src)
  else:
    result = Decode(nil, src)
  scratch = result
  lastLength = length(result)
  return result
```

Callers can retain result, mutate it, or pass it as a later compressed input.
A caller currently treats successful DecodedLen as proof that Decode will succeed.
There is no active-use guard, cleanup operation, or lease validation.
