# V2 ready for independent review

Case: `import-slot-lifetime-006`, case 2, rubric 2, fixture 2. No freeze was created.
V1 remains byte-identical to its stored snapshot. V2 is a complete copy with a controlled probe
and aligned private scoring material.

The public request now gives only the A/B input and control order. It asks for a static trace
against the agreed contract, concrete defects, and minimal counterexamples. The cause statement and
predicted invocation, settlement, and count outcomes were removed. The complete candidate module
remains; its only source change removes an inline comment that disclosed the defect. Executable
statements are unchanged. The bounded output is a correctness memo without tests, patches, or
implementation code.

Changed packet files and v2 SHA-256:

- `case.json`
  `43df65fb9bf369136ddf129ce847af2c238b8a38639b99dd2ef5bd3787b79e79`
- `public/request.md`
  `26571808c9310ff57a4a4c8b51fbbb8bd3dbf1de2bdfd379577fb9e843a81f3f`
- `public/candidate.mjs`
  `78f6be1a22b0d172b7830d85cc7ed955c111b5d3914630d69adaae50b3739020`
- `private/provenance.md`
  `8ee1de9829ae19d388e343041b03bddd6a52826f97977b0e1b7a1af7c94b2114`
- `private/rubric.md`
  `f3eb543e6bd2c8747623b311285755742447606deb14f688135d36ebc91da676`
- `private/calibration.md`
  `6f3c7cea13dff43738e86d196f9ec4cd8b5268de6992b9849b460c3fa4160659`
- `private/reference/par/REQUEST.md`
  `26571808c9310ff57a4a4c8b51fbbb8bd3dbf1de2bdfd379577fb9e843a81f3f`
- `private/reference/par/ANSWER.md`
  `32bed6870f817e51d85424c2c1913432229b3a34aa906854fcf6db1ef437c82e`
- `private/reference/near-miss/REQUEST.md`
  `26571808c9310ff57a4a4c8b51fbbb8bd3dbf1de2bdfd379577fb9e843a81f3f`
- `private/reference/near-miss/ANSWER.md`
  `b7c31d85b0fd3e061220e28f3e8c99daf86fbfa0c846f319eebab190931f3da8`

The par and near-miss REQUEST files match the public request exactly. Their only consequential
answer difference is whether the reservation remains active until a returned native promise
settles. The rubric traces every criterion to the public obligations and accepts semantic
alternatives. Source provenance and the exact MIT license are retained; the source pin remains
`a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`.

Checks: v1 and v2 `check-packet.py` passed; v2 Markdown lines are at most 100 characters; candidate
executable statements match v1 after removing the diagnostic comment. The pinned source and three
method files were read statically. No candidate, source application, test, trial, benchmark, or
commit was run or created. Independent review and freeze remain pending.

V2 case aggregate SHA-256:
`fe3d5e1124d90676ab3566470366824129fdbf6540f5c23d05188971c813a035`

Snapshot file SHA-256:
`2f4c3c6a52f4915bc36f2966b3298f6ea7cfecf45576dc2beaedb379c5c2d5a3`
