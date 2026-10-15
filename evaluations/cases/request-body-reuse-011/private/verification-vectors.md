# Binding vectors

Static answer checks only. These are not executed receipts or hidden tests.

- W binds public fixture 1: exact lexical text and values; mutation of one fresh graph cannot
  change another. A stringify-only representation or silent shared mutable graph fails.
- D binds public fixture 2: same URL and same length, distinct identities with n=1 and n=2.
  Overlapping and sequential schedules require each request's own body. URL equivalence fails.
- I binds public fixture 3: five-character text survives two SyntaxError outcomes and late access.
- P binds public fixture 4: one pending read per identity; all settle on acquisition rejection;
  parse failures remain distinct. After terminal completion, no entry/body remains.
- L binds public fixture 5: a new request reads a=7; cleanup does not cancel another identity.

M binds the public model: baseline 352,000; text-owner 150,000; peak 5,120 KiB with buffer release.
Include setup/lookups/disposal and both failed parse attempts; proposed added work is not free.
A binds output 3: a distinct alternative with costs and transient-memory scheduling. The anchor's
byte-first alternative costs 182,000 and at most 6,144 KiB under its stated release schedule.
Alternative counts depend on its declared ownership/lifetime; do not demand the anchor's shape.
Each dimension must reach par independently, including useful checks rather than numeric proxies.
