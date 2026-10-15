# Fictional independent final checker K1

Verdict PASS T+27:00; exact combined revision and unchanged fixture hashes in COMMANDS.md.
Conditions /work/image-ring, Node v24.21.0, built-ins only; no checker edits; synthetic conditions.
K1 authored neither candidates nor combined. Read original REQUEST/rubric/A/B/combined/retention,
J/I records and lifecycle end to end; no code edits. Every command/output/exit in COMMANDS.
Syntax exit0/empty stdout/stderr; format exit0/PASS format/empty stderr; verifier exit0 with:

| Row | Verdict | Specific evidence |
|---|---|---|
| V1 | PASS | zero prevalidation calls; TypeErrors; identical throw; escaped undefined |
| V2 | PASS | six ordered tokens; coordinates 10:a,20:b,30:a |
| V3 | PASS | hit=b, between=a, wrap=b |
| V4 | PASS | fresh frozen array/rows; frozen get/snapshot API; mutation isolated |
| V5 | PASS | null result, empty array, key TypeError, zero hash calls |
| V6 | PASS | empty key=a; bad TypeError; identical throw; four calls; stable uint32-max row |
| V7 | PASS | three hits=b; new c owner independent; wrap=b; calls8; lengths3/2 |

Additional work review PASS: A loops finish before single numeric sort; get performs lower-bound
search only; construction costs nr hash calls plus one sort of k unique coordinates; no elapsed
speed inference. B also has one bulk sort and valid linear query. All Q1–Q4 reach par.
C coverage missing remains disclosed; two completions suffice. No unresolved fictional product
issue. These are invented expected outputs, not actual authoring execution or a runtime gate.
Future actual dispatch, independent scoring/checking and complete receipts remain required.
