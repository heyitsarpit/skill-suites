# Pinned source context

Hono commit `588ec13fa68ea44fed1b5e1b503341db2bf09d70`, MIT licensed. The adjacent
`node.ts` and `trie-router.ts` are copied from this revision. The target is the match
path in `src/router/trie-router/node.ts`.

`TrieRouter.add` expands optional path segments and inserts each result. `Node.insert`
stores literal children separately from pattern children and assigns each registration
a score. `Node.search` walks the request path, evaluates matching pattern branches,
collects handlers, and sorts multiple results by score. Each candidate result receives
its own parameter object. The `Router` boundary is `add(method, path, handler): void`
and `match(method, path): Result<T>`; the trie router uses the
`[[handler, params][]]` result form.

The pinned tests establish behavior the proposal must retain:

- Overlapping literal, wildcard, and named routes can all match one request. Results
  follow registration order, not route specificity (`node.test.ts`, “Multi match” and
  “Routing order With named parameters”).
- `ALL` routes coexist with method-specific routes in that same order (`node.test.ts`,
  “ALL” and “Blog”).
- The `Multi match` test registers `GET /api/*`, `GET /api/entry`, then `ALL /api/*`;
  `get /api/entry` returns those three registrations in that order.
- Repeated parameter names keep the first captured value; regex parameters can span
  path parts, and a wildcard can follow them (`node.test.ts`, “Duplicate param name”
  and “Pattern spanning multiple parts”).
- New calls to `add` insert into the existing trie; there is no built/frozen state in
  this router's public interface.

Ordinary HTTP method names are lowercase in Hono; the all-method route name is `ALL`.
Existing URL parsing and route-pattern rules stay outside this change.
