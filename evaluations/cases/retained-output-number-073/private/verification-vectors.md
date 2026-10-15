# Public binding vectors and completeness inventory

Public outputs contain no commands to execute; command count is zero.
All required outputs are instantiated in par: three median/range/ratio/reduction/throughput rows;
three decode-removal floors/ceilings; profile explanation; eight exact inputs and retained vectors;
two boundary results on all paths; three allocation/copy/peak ledgers; rivals; decision and gate.

- Numeric: medians [100,60,100], ranges [98..102,58..62,98..102], ratios [1,5/3,1],
  reductions [0,40,0] percent, throughput [80,400/3,80] MiB/s. Paired gaps [40,40,40,40,40]
  for A-B and [0,0,0,0,0] for A-B-own.
- Decode removal: floors [60,20,60] ms; speedup ceilings [5/3,3,5/3]. No allocator/copy split.
- Ordered valid points: A,B,C,D,E,F,G,H each count 1048576; full output same repeated byte.
  Required/A/B-own deferred vector A..H; B vector eight H. Each has eight calls and 8 MiB lengths.
- Boundary points: (0,0) empty success; (1) corrupt/no output, all paths, outside retained batch.
- Resources: timed owner allocations [8,0,8] MiB; scratch [0,1,1] MiB; explicit B-own copy 8 MiB;
  peaks [8,1,9] MiB. Zero dispatch allocations. No old batch or extra temporary.

Near miss has identical calculations/ledger and only endorses B retention despite its aliasing.
Vectors are static audit premises; no decoder, benchmark, candidate or model was executed.
