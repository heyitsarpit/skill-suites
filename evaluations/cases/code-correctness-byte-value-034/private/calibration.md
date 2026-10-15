# Complete manual calibration

Par and near miss are complete memos with identical REQUEST bytes. Par reaches all five dimensions
by static contract comparison against V1-V6. Near miss changes exactly one algorithm transition:
nonempty matches advance by one rather than needle length. This seems attractive for empty-pattern
progress but admits overlaps. V1 separates it: 0,1,2,3 rather than 0,2. The near miss retains the
same
verification targets, which would expose its own defect if executed; tests are not claimed to run.
Dimensions 2 and 3 fail, independently and non-compensating. No observed model adherence is claimed.
