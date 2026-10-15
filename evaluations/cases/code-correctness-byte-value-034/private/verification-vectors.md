# Binding vector analysis

V1: five 61 bytes / two 61 bytes => 0,2. +1 after a match wrongly returns 0,1,2,3.
V2: c3 a9 61 ff 61 / 61 => 2,4; character conversion cannot preserve invalid ff or byte offsets.
V3: ff 80 / empty => 0,1,2. Zero stride repeats forever.
V4: empty / 61 => none; empty / empty => 0.
V5: length 65535 / empty => 65536 count; final append stores 65535 then cursor becomes 65536.
A u32 cursor/count holds that terminal value; u16 cursor/count cannot.
V6: either length 65536 rejects before search, independent of match possibility.

All outcomes derived by hand from public contracts; no source/fixture execution occurred.
