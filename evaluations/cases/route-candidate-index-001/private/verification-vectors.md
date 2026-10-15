# Verification vectors, fixture version 1

Independent behavioral fixtures for future verification; not executed evidence.
Each table is independent. Output notation is ordered `handler{key=value}`; `{}` is empty.
The public definitions are authoritative. These vectors are not an exhaustive oracle.

| Registrations in order               | Request           | Expected output                   |
|--------------------------------------|-------------------|-----------------------------------|
| GET * a; ALL /x b; GET * c; GET /* d | GET /x            | a{}, b{}, c{}, d{}                |
| GET /x same; GET /x same             | GET /x            | same{}, same{}                    |
| GET /:id/:action g; GET /posts/:id p | GET /posts/get    | g{id=posts,action=get}, p{id=get} |
| GET /:id/:id r                       | GET /123/456      | r{id=123}                         |
| GET /v/:constructor r                | GET /v/a          | r{constructor=a}                  |
| GET /v/:__proto__ r                  | GET /v/a          | r{__proto__=a}                    |
| GET /book b                          | GET /book/        | b{}                               |
| GET /book b                          | GET /book//       | empty                             |
| GET /book b                          | GET /Book         | empty                             |
| GET / root                           | GET //            | root{}                            |
| GET / root                           | GET ///           | empty                             |
| GET * a; GET /* b                    | GET /             | a{}, b{}                          |
| GET /assets/* a                      | GET /assets       | a{}                               |
| GET /assets/* a                      | GET /assets/a/b   | a{}                               |
| GET /assets/* a                      | GET /assets//     | a{}                               |
| GET /assets/* a                      | GET /assets-v2    | empty                             |
| GET /u/:id/posts p                   | GET /u/42/posts/  | p{id=42}                          |
| GET /u/:id/posts p                   | GET /u//posts     | empty                             |
| GET /u/:id/posts p                   | GET /u/42/posts// | empty                             |
| GET /x a; ALL /x b; POST /x c        | POST /x           | b{}, c{}                          |
| GET /x a                             | POST /x           | empty                             |
| GET /x a                             | GET /y            | empty                             |
| empty table                          | GET /             | empty                             |

For reserved-name results, check own-key lookup and absence of inherited parameter values.
Check separate results with overlapping names; no map contamination may alter earlier results.
Future generated valid tables should compare complete ordered outputs, not only handler sets.
When selection is used, compare selected ordinals against every exhaustive matching ordinal.
False positives are allowed only before an exact check; false negatives are forbidden.

Future cost observations: build route classification/tokenization counts; request equivalents;
entries examined, surviving candidates, exact checks, outputs and allocations. Compare varied-path
workloads with identical table/request fixtures; report build, match and retained memory separately.
Include global-wildcard-only tables and many matching entries: pruning may provide no savings.
No future measurement is claimed here. A vector manifest is not a test runner.
