# Independent cost ledger

This ledger recomputes the public fictional inputs. It is not measurement or upstream data.
Use 1 KiB = 1,024 bytes. Successful A-sized Decode work is 2 + 40 = 42 us.
Consumption costs 20 us. A 64 KiB allocation costs 12 us. A 64 KiB copy costs 18 us;
an output copy that needs allocation costs 30 us. A 16 KiB input copy costs 5 us;
its reusable ingress allocation costs 3 us.

## A: 100 serial items

- Horizon: 100 x 16,384 = 1,638,400 compressed bytes; 100 x 65,536 = 6,553,600
  output bytes. Each output is consumed before the next admission.
- Direct: 100 x (42 + 12 + 20) = 7,400 us warm; +100 startup = 7,500 us cold.
- Reuse: 12 + 100 x (42 + 20) = 6,212 us warm; 6,312 us cold.
- Savings: 1,188 us; 16.0541% of direct warm, 15.84% of direct cold.
  Direct misses each work target by 1,000 us; reuse has 188 us margin.
- Both peaks: 16 + 64 = 80 KiB = 81,920 bytes; margin 16 KiB = 16,384 bytes.
  Direct allocates 100 outputs; reuse allocates one scratch; neither copies output.
- Reuse removes 99 allocations and 1,188 us of allocation work. Both decode 100 times.
- Strict break-even: 12 + 62N < 74N iff N > 1. First integer win is N=2;
  N=1 ties at 74 us.
- Owning-copy reuse: 12 + 100 x (42 + 18 + 12 + 20) = 9,212 us.
  That is 3,000 us over reuse and 1,812 us (24.4865%) over direct.
  Peak is 16 + 64 + 64 = 144 KiB; it misses the 96 KiB budget by 48 KiB.

## B: one four-item retaining wave

- Horizon: 4 x 16,384 = 65,536 input bytes; 4 x 65,536 = 262,144 output bytes.
- Direct: 4 x 74 = 296 us; margin 14 us against 310 us.
  Peak: 64 input + 256 outputs = 320 KiB = 327,680 bytes; margin 16 KiB.
- Four-slot pool: 4 x 12 + 4 x (42 + 20) = 296 us; peak 320 KiB.
  It has no one-wave work or memory advantage over direct allocation.
- Shared scratch plus owning copies: 12 + 4 x (42 + 18 + 12 + 20) = 380 us.
  It misses work by 70 us and costs 84 us (28.3784%) more than direct.
  Five allocations, four output copies totaling 262,144 bytes.
  Peak: 64 input + 64 scratch + 256 outputs = 384 KiB = 393,216 bytes.
  It misses memory by 48 KiB and adds 64 KiB (20%) over direct.
  Without the one-time scratch setup, work is 368 us, still 58 us over target.

## C: ten serial items with source inside a 64 KiB backing slab

- Horizon: 10 x 16,384 = 163,840 compressed bytes; 10 x 65,536 = 655,360 output bytes.
- The public setup timing for the source backing slab is implicit. If its initial 12 us
  allocation is inside this import, direct work is 12 + 10 x 74 = 752 us and ingress-copy
  work is 12 + 3 + 10 x (5 + 42 + 20) = 685 us. The direct branch misses the 750 us
  target by 2 us; ingress has 65 us margin.
- If the source backing slab already exists outside the measured import, omit that shared
  12 us: direct is 740 us (10 us margin) and ingress is 673 us (77 us margin).
  Do not charge the setup to only one branch. The direct/ingress difference is 67 us
  (8.91% of 752 us when setup is charged; 9.05% of 740 us otherwise).
- Direct peak: 64 source backing + 64 distinct output = 128 KiB = 131,072 bytes.
  It misses the 96 KiB budget by 32 KiB and makes ten output allocations.
- Ingress peak: 64 source/destination slab + 16 ingress = 80 KiB = 81,920 bytes;
  margin 16 KiB. It allocates one ingress buffer and copies 163,840 bytes total.
- Either ingress cost overwrites the original source slab before Decode returns. It violates
  the supplied source-immutability contract. The numbers do not establish a current-contract fit.
- Under the current contract, the source backing and disjoint 64 KiB decoded output must
  coexist through Decode return: 128 KiB > 96 KiB. No stated C choice fits.

## D: 20 serialized variable-size items

- Direct work: sum(H_i + K_i + C_i + A(d_i)). Costs are symbolic.
- With exposed 128 KiB scratch and no replacement, work is
  sum(H_i + K_i + C_i) when every d_i <= 128 KiB; otherwise include each fallback
  allocation cost A(d_i). Reslicing cap=128 KiB to len=128 KiB is required for reuse.
- Existing compressed backing + scratch: 32 + 128 = 160 KiB = 163,840 bytes;
  margin 32 KiB. With len=0, every positive d_i makes Decode allocate a result.
- Retain-old fallback condition: 32 + 128 + d_i <= 192 KiB, so d_i <= 32 KiB.
  At 32 KiB peak is 192 KiB; at 33 KiB it is 193 KiB.
- Retain-old replacement capacity must be <=32 KiB. This cannot grow beyond the
  existing 128 KiB scratch. Releasing old scratch first permits at most 160 KiB new
  capacity (32 + new_capacity <=192); that changes the supplied lifetime.
- Example: retained-old 129 KiB output peaks at 289 KiB; release-old-first peaks at
  161 KiB if replacement capacity is 129 KiB. Neither is a measured result or winner.
- With N items, successful decode work grows O(N); serialized reusable storage is O(M),
  where M=max(d_i). q simultaneously retained outputs need sum(live d_i), bounded by
  qM when each is at most M. Replacement can transiently add old + new allocations.
- D's 2,000 us target remains unproved without size bounds, A(x)/copy costs, and lifetime
  evidence. Do not select a winner or certify fallback before admission enforces bounds.
