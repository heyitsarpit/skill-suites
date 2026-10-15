# Binding public vectors

V1 00 -> empty bytes, no error; four modes; no nil/pointer requirement.
V2 03 08 61 62 63 -> 61 62 63, no error; four modes.
V3 05 00 61 0e 01 00 -> five 61 bytes; repeated expansion, four modes.
V4 80 -> nil/ErrCorrupt, unfinished header, four modes.
V5 03 08 61 62 -> nil/ErrCorrupt, truncated literal, four modes.
V6 02 08 61 62 63 -> nil/ErrCorrupt, declared length mismatch, four modes.
V7 01 02 00 00 -> nil/ErrCorrupt, forbidden zero offset, four modes.
V8 Source unchanged; dst len governs reuse, cap alone insufficient; nonempty pointers only.
V9 Real production Decode chain; host-default or noasm path named; fetcher substituted;
stream and unselected implementation claims excluded.

All vectors derive from explicit public request commitments, not secret expectations.
