# Public obligation vectors

- h=[], n=[] => [0]; h=[255,128], n=[] => [0,1,2]. Empty endpoint is required.
- h=[255,128,255,128], n=[255,128] => [0,2]. Invalid UTF-8 remains bytes.
- h=[7,8,9], n=[9] => [2]; h=[0,1,2], n=[3] => []. Completeness matters.
- h=[97,97,97,97], n=[97,97] => [0,2]. Overlap must be rejected.
- h=[97,97,97], n=[97,97] => [0]. Minimal same-mechanism regression.
- After collection: two next calls done, original bytes unchanged; retain failed fuzz input.

These vectors are hand-derived and public-contract entailed. No hidden extra guarantee.
