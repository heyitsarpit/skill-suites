# Fictional candidate B report

Complete independent Immutable sorted entries, linear successor search. No other candidate/rubric
read.
Build validates all arguments before hashing; visits each token once, overwrites last collision,
then sorts distinct coordinates once. Query validates even empty ring; frozen snapshots are fresh.
Checks: syntax/format/V1–V7 complete expected outputs and exits in evidence/COMMANDS.md.
Assumptions: supplied hash may change or throw; query uses its current result once; reentrant
not-yet-returned ring excluded. Rejected mutable add API and per-node sorting violate brief.
No speed target, benchmark or production cause. Synthetic evidence only; future real checks needed.
