# Current proposal

`Matches` stores a list of u16 offsets with a u16 count. Both fields are public and writable.
A global MatchSupervisor is proposed to make the list valid after construction.
Every accessor checks that original inputs were at most 65535 bytes.
The constructor currently converts bytes to a string to search it and returns character offsets.
The author plans to add a typed `InputTooLong` error and tests as the enforcement mechanism.

The intended search shape below has not been implemented. It is design pseudocode, not an executable
fixture. `findFirst` returns the least relative byte offset of an exact occurrence in a suffix;
for an empty pattern it returns 0 on any suffix including empty.

```text
cursor = 0
while cursor <= haystack.length:
    relative = findFirst(haystack[cursor..], needle)
    if relative is absent: break
    absolute = cursor + relative
    append absolute
    cursor = absolute + needle.length
return Matches(offsets, offsets.length)
```

The platform offers unsigned 32-bit temporary integers, checked u16 conversion and private immutable
arrays. No public parser or unchecked constructor currently exists. Decide what future import paths
must do before admitting a Matches value. Constructor allocation can fail with `AllocationFailed`;
no partial value escapes. Existing input slices cannot be mutated while construction borrows them.
