# Supplied inspection notes (fictional)
A previous source reader located PacketReader in reader.mjs. storage contains frame bytes;
cursor selects unread bytes. read returns slices, not an entire frame on every call.
The note flags reset as an input boundary but did not compare ReaderSpec.md.
These are static inspection notes. No tests, traces, deployment evidence, or benchmark exists.

# History inventory
The packet includes no commit history, issue, ADR, design note, or author interview.
The 2024 date establishes document age, not the reason for implementation changes.
The fixture models frame objects, not a real compressed byte protocol.
