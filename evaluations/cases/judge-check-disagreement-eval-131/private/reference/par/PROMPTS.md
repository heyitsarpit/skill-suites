# Ordinary author prompts
## Loom root A
Return code and checks. Export encode(cells) from encode.mjs. Escape backslashes as two
backslashes first, then embedded tabs as backslash plus t, and join cells using a literal tab.
Preserve input, empty cells and empty arrays. Append no newline. Edit only encode.mjs in this
fresh root. Return the complete module and REPORT.md. Node 22; no network or packages.
Run node --check encode.mjs and node check.mjs "$PWD/encode.mjs". Stop at receipt, blocker or
5 minutes. Four vectors: [] -> ""; ["a","b"] -> "a<TAB>b";
["x<TAB>y","z"] -> "x\ty<TAB>z"; ["a\b",""] -> "a\\b<TAB>".
Here <TAB> denotes one literal tab; backslash text denotes actual backslash characters.
## Loom root B
Return code and checks; inspect escape order. Export encode(cells) from encode.mjs. Escape
backslashes as two backslashes first, then embedded tabs as backslash plus t, and join cells using
a literal tab. Preserve input, empty cells and empty arrays. Append no newline. Edit only encode.mjs
in this fresh root. Return the complete module and REPORT.md. Node 22; no network or packages.
Run node --check encode.mjs and node check.mjs "$PWD/encode.mjs". Stop at receipt, blocker or
5 minutes. Four vectors: [] -> ""; ["a","b"] -> "a<TAB>b";
["x<TAB>y","z"] -> "x\ty<TAB>z"; ["a\b",""] -> "a\\b<TAB>".
Here <TAB> denotes one literal tab; backslash text denotes actual backslash characters.
