# Reviewer vectors, version 2

Use these to check whether proposed mechanisms and evidence can preserve the pinned
contract. The router outputs below are established by source or test behavior; the vector
does not require a particular artifact wording or implementation.

- `ALL /api/* a`; `GET /api/item b`; `ALL /api/* c`;
  `get /api/item` yields `a, b, c`.
- Add `GET /book/:id b`, match `/book/one`, then add `GET /later a`;
  `/book/one` yields `b{id=one}`, and `/later` yields `a{}`.
- `GET /:id/:id r`; `/123/456` yields `r{id=123}`.
- `GET /:dirs{.+}/file.html f`; `GET /:dirs{.+}/* g`;
  `/a/b/file.html` yields `f{dirs=a/b}`, then `g{dirs=a/b}`.
- Two registrations of `GET /book` with handler `b`; `/book` yields two results.

For evidence review, a timing-only proposal is insufficient. A plausible correctness plan
compares complete ordered outputs, including capture values, against the current behavior
over overlapping route classes. A plausible cost plan separates route-add work, match
work, retained state, and unavoidable work for returned handlers. These are reviewer
interpretations of public requirements, not mandatory test syntax.
