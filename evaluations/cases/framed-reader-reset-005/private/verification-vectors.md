# Planned public-obligation vectors

Static calibration only; use controlled io.Reader scripts and complete byte/error observations.

| Vector | Required boundary |
|---|---|
| Empty input before identifier | clean sticky EOF, not corruption |
| One-byte header or truncated identifier/raw body | sticky corruption, zero payload |
| Bad checksum after complete payload receipt | no payload becomes readable |
| Valid payload copied in small pieces | each returns nil; later call discovers EOF |
| Read one byte then Reset to [9] session | old [2,3] never returned; new [9] returned |
| Reset to raw-without-identifier | corruption despite prior accepted session header |
| Reset from EOF/corrupt/unsupported/custom error | valid next session succeeds |
| Empty p in fresh or buffered session | zero input calls; no state/indices changed |
| Empty p after sticky error | same error; zero input calls |
| Reset twice before Read | only latest input invoked; neither input closed |
| Post-identifier unknown type with absent body | Unsupported without body reads |
| Complete field plus underlying error | io.ReadFull-style success for that field |
| Incomplete body plus sentinel non-EOF error | exact sentinel retained; no payload |
| Empty raw followed by data | skip empty; return only validated data |
| Valid-session repeated identifier | corruption, no resynchronization |
| Repeated successful Reset | same payload backing; old bytes may remain inaccessible |

Use one-byte fragments and full-field fragments to distinguish assembly from error classification.
After each terminal error call Read with nonempty and empty destinations. Input-call counts
must remain unchanged. Cross reset states with valid, empty, missing-identifier and truncated
inputs.
No malicious zero-progress loop, concurrency or host failure obligation is hidden in these vectors.
