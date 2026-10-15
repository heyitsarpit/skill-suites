# Static verification vectors

Derived from public semantics; no candidate or source was executed.

| Vector | Required reasoning |
|---|---|
| A | expected alternating51/52; r18 first wrong index4; same ok/p8 |
| B | distance4 >= length4; entry source already produced; both agree |
| C | literals bypass reference; exact A expected buffer produced |
| Future offset1 | literal [7a], distance1 length4 => five7a bytes |
| Future invalid | distance0, distance>p, target overrun => invalid before reference writes |
| Future completeness | truncated command or final-length mismatch => invalid |

Future vectors are proposed verification obligations, not additional supplied observations.
The immutable-snapshot near miss fails A even if aliasing-safe. Merely asserting memmove is correct
fails without showing contract-compatible repetition semantics. A live claim fails C1/C4.
A generic more-tests answer fails C4; a length-only regression assertion fails C1/C5.
Public entailment: contract defines values and validation; A provides intermediates; B/C provide
bounded controls; Required finding requests hypotheses, predictions, uncertainty and repair.
