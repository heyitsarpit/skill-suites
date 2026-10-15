# Complete manual calibration and exact output bindings

Both ANSWER anchors are complete fictional reports,  with byte-identical public REQUEST copies. No
model trial,  decoder execution or benchmark. C1/C2/C3/C5 reach par in both;  C4 reaches par in
par and fails in near solely its B shared-view publication sentence. All other bytes match,
including correct future oracle. Noncompensating: every required dimension must pass.

Every public statistic/result/decision/procedure maps to BOTH ANSWER sections and exact values:
- Workload/budget -> section1: A100/1, 638, 400 input/6, 553, 600 output;  B4/65, 536/262, 144;
  C10/163, 840/655, 360;  D20/sum(d_i)/32 KiB residency. A6, 400warm/6,
  500cold/100startup/96KiB98, 304;  B310additive/336KiB344, 064/live4;  C750/96KiB98, 304;  D2,
  000/192KiB196, 608/existing128KiB131, 072;  original-source immutability,  serialized release
  and B retaining schedule explicit.
- A arithmetic -> section2:42decode/20consume, 74direct/62reuse; 7, 400/7, 500 vs6, 212/6, 312; 1,
  188 saved/16.0541%warm/15.84%cold; direct miss1, 000/reuse margin188; alloc100->1/work1,
  200->12/99 removed/zero copies; 80KiB81, 920/16KiB16, 384 margin; 12+62N<74N, N>1, integer2,
  N1tie74. Section3 copy alternative9, 212/add3, 000 vsreuse/1, 812 or24.4865% vsdirect; 144KiB
  peak/miss48.
- B arithmetic -> section2: direct296/margin14, 320KiB327, 680/margin16KiB16, 384;
  pool4alloc48/296/320/0us0%saving; copy380/miss70/5alloc/4copies256KiB262, 144; extra84/28.3784%;
  peak384KiB393, 216/miss48KiB49, 152/+64KiB20%; steady368/miss58. Section3 chooses direct or
  leases;  serial wait deadlocks due release-after-wave,  copy fails both budgets.
- C arithmetic/conflict -> section2: direct740/margin10/10alloc/128KiB131, 072/miss32KiB32, 768;
  proposed673/margin77/67saved9.0541%/1ingress allocation3/10copies160KiB163, 840/zerooutputcopy;
  80KiB81, 920/margin16KiB16, 384/48KiB37.5% backing reduction; new scratch
  alternative685/144KiB/miss48. Sections3/4/5 bind673/80 to unaccepted source-lifetime change,  no
  current-contract fit;  direct correct but exceeds memory. Copying ingress alone does not
  authorize original mutation.
- D arithmetic/unknown -> section2: sum(H+K+C+A(d)) direct; sum(H+K+C)+insufficient/replacement A
  reuse; M<=128 and expose len128; 160KiB163, 840/margin32KiB32, 768; len0alloc; retained-old
  peak160+d<=192, d<=32KiB32, 768; newcapacity<=32 with old, <=160 if old released first.
  Sections3/5 no winner or fit;  capacity/release/cost missing; 129KiB retained-old peak289 vs192;
  oldrelease161proposed; 32fallback192/33fallback193; 2, 000work still unproved;  admission must
  enforce bounds. Section2 O(N)actualdecodes/copies, O(M)serial, O(qM)retained, old+new transient
  and unknown error costs/waits.
- Ownership/vectors -> section4: exactABCD/WXYZ, 2decodes,  heldfirst unchanged,
  release-before-reuse,  overlap rejection/disjoint fallback,  original source unchanged,  empty
  success,  corruption/too-large no publication/stop admission,  cancellation awaits release,
  4heldleases/zero fifthdecodes/unblock after1release;  sole differing B publication sentence.
  Sections3/4 retain block API/format,  no result cache/retry/ISA change.
- Future verification/handback -> section5: unperformed<=30min/max5alternating complete
  passes/side/A/B/C/D;  pinnedrelease/runtime/decoder/caller/harness/input/environment;  A
  cold/warm, B/C/Dwarm;  success100/4/10/20 andbytes6, 553, 600/262, 144/655, 360/sum(d_i);
  separateerror/cancel groups;  median/range/no difference withinvariation;  kernels/profile
  separate;  exactbytes/calls/sourcechecks/leases/copies/backing peaks/waits/consumercompletion;
  targets96/336/96/192KiB, 6, 400/6, 500/310/750/2, 000us;  allvectors/no violation,
  Ddiscriminating gates and Ccontract reconciliation;  missing/untuned/incomplete/budget
  =>inconclusive;  stop and route proposals/evidence to caller's Plan/Spec/Task owners. No
  commands requested or invented.

Valid alternatives: a bounded four-slot B lease API passes with296/320 and no one-wave saving.
Independently owned B outputs via another mechanism pass only with fully priced work/memory and no
budget certification for380/384. A fresh allocation is valid as correctness fallback but misses
supplied performance targets. A reuse earns work advantage onlyN>1. C may return the
source/resource conflict directly;  cannot certify mutation as conforming. A design preserving
original sources by separately backed ownership must price its additional memory and reject
supplied cap if exceeded. D may prioritize size-admission or release instrumentation,  but cannot
pick a winner without bounds/cost/lifetime evidence. A conditional changed-lifetime proposal is
valid when explicitly returned for reconciliation;  no silent guarantee relaxation.
